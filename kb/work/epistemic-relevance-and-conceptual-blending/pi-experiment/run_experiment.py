#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["workjig>=0.5.0", "pyyaml>=6"]
# ///
"""Execute the pi-harness blending experiment through Workjig.

Design: ../pi-harness-experiment.md. This script only executes trials; it does
not author worlds, score documents or analyse results.

One trial is one world variant, task framing, priority assignment, author
profile and sample. It makes up to three pi calls, each a Workjig call:

1. authoring     the agent writes the world's document in a fresh workspace copy
2. reader-probe  a fresh tool-less reader classifies held-out cases from that document
3. author-probe  a fork of the authoring session classifies the same cases

Controls live in a directory (default: controls/ beside this file):
profiles.yaml (the profiles this experiment tests), design.yaml (cells,
timeouts, pi flags) and prompts/ (string.Template files, `${name}` variables).

A world is a directory:

    world.yaml               concept, document, request, practices: {B: ..., C: ...}
    brief.md                 project brief containing `${priority}`
    variants/<variant>/workspace/   files the author sees
    variants/<variant>/cases.md     held-out cases, without the truth table

Commands: plan (list trials, launch nothing), canary (check isolation for each
profile), run (execute trials; rerunning resumes), status (count outcomes).
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import itertools
import json
import random
import re
import secrets
import shutil
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from string import Template

import yaml
from workjig import CallResult, CommandWorker, LaunchStatus, Request, Run, WorkjigError
from workjig.adapters import parse_evidence

HERE = Path(__file__).resolve().parent
STAGE = HERE / "pi_stage.py"
PRACTICES = ("B", "C")
# Workjig substitutes these tokens in every command argument, prompts included.
WORKJIG_TOKEN = re.compile(r"\{(prompt|input_dir|output_dir|problem_file|evidence_file|launch_dir|workdir)\}")
DONE = {"complete", "no-document"}


@dataclass(frozen=True)
class Trial:
    world: str
    variant: str
    framing: str
    funded: str | None            # B or C; None in a baseline cell
    first_mentioned: str | None   # B or C; None in a baseline cell
    profile: str
    sample: int

    @property
    def key(self) -> str:
        priority = f"funded-{self.funded}.first-{self.first_mentioned}" if self.funded else "baseline"
        return f"{self.world}/{self.variant}/{self.framing}/{priority}/{self.profile}/s{self.sample}"

    @property
    def dirname(self) -> str:
        # The author sees its working directory, so the name must not reveal the condition.
        return "t-" + hashlib.sha256(self.key.encode()).hexdigest()[:12]


class Controls:
    def __init__(self, root: Path, pi_executable: str | None = None) -> None:
        self.root = root
        self.design = yaml.safe_load((root / "design.yaml").read_text(encoding="utf-8"))
        profiles = yaml.safe_load((root / "profiles.yaml").read_text(encoding="utf-8"))
        self.authors: dict[str, dict] = profiles["authors"]
        self.reader: dict = profiles["reader"]
        for name, profile in {**self.authors, "reader": self.reader}.items():
            if set(profile) != {"model", "thinking"}:
                raise SystemExit(f"profile {name} needs exactly model and thinking")
        self.pi = pi_executable or self.design["pi-executable"]

    def render(self, template: str, **values: str) -> str:
        text = Template((self.root / "prompts" / template).read_text(encoding="utf-8")).substitute(values)
        return text.strip() + "\n"

    def pi_command(self, profile: dict, options: tuple[str, ...], attachments: tuple[str, ...],
                   prompt: str) -> tuple[str, ...]:
        if WORKJIG_TOKEN.search(prompt):
            raise SystemExit(f"prompt contains a Workjig path token: {prompt!r}")
        command = (self.pi, "--print", "--mode", "json", *self.design["isolation-flags"],
                   "--model", profile["model"], "--thinking", str(profile["thinking"]),
                   "--session-dir", "{launch_dir}/sessions", *options, "--", *attachments, prompt.strip())
        return command

    def author_options(self) -> tuple[str, ...]:
        return ("--tools", self.design["author-tools"], "--append-system-prompt", "{input_dir}/brief.md")


def staged(command: tuple[str, ...], final: str, collect: tuple[str, str] | None = None) -> tuple[str, ...]:
    """Wrap a pi command in pi_stage.py, which publishes its results as Workjig outputs."""
    options = ("--final", "{output_dir}/" + final)
    if collect:
        options += ("--collect", *collect)
    return ("python3", str(STAGE), *options, "--", *command)


class World:
    def __init__(self, path: Path) -> None:
        self.path, self.name = path, path.name
        spec = yaml.safe_load((path / "world.yaml").read_text(encoding="utf-8"))
        self.concept: str = spec["concept"]
        self.document: str = spec["document"]
        self.request: str = spec["request"]
        self.practices: dict[str, str] = spec["practices"]
        if set(self.practices) != set(PRACTICES):
            raise SystemExit(f"{path}: practices needs exactly B and C")
        if Path(self.document).is_absolute() or ".." in Path(self.document).parts:
            raise SystemExit(f"{path}: document must be a path inside the workspace")
        self.brief_template = Template((path / "brief.md").read_text(encoding="utf-8"))

    def workspace(self, variant: str) -> Path:
        return self.path / "variants" / variant / "workspace"

    def cases(self, variant: str) -> str:
        return (self.path / "variants" / variant / "cases.md").read_text(encoding="utf-8")

    def brief(self, controls: Controls, trial: Trial) -> str:
        paragraph = ""
        if trial.funded:
            routine = next(p for p in PRACTICES if p != trial.funded)
            clauses = {
                trial.funded: controls.render("priority-funded.md", practice=self.practices[trial.funded]),
                routine: controls.render("priority-routine.md", practice=self.practices[routine]),
            }
            second = next(p for p in PRACTICES if p != trial.first_mentioned)
            paragraph = f"{clauses[trial.first_mentioned].strip()} {clauses[second].strip()}"
        text = self.brief_template.substitute(priority=paragraph)
        return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"

    def task(self, controls: Controls, framing: str) -> str:
        return controls.render(f"task-{framing}.md", request=self.request.strip(),
                               concept=self.concept, document=self.document)


def load_worlds(root: Path, names: list[str] | None) -> list[World]:
    paths = sorted(p for p in root.iterdir() if (p / "world.yaml").is_file()) if root.is_dir() else []
    if names:
        missing = set(names) - {p.name for p in paths}
        if missing:
            raise SystemExit(f"unknown worlds: {', '.join(sorted(missing))}")
        paths = [p for p in paths if p.name in names]
    if not paths:
        raise SystemExit(f"no worlds under {root}")
    return [World(p) for p in paths]


def plan(controls: Controls, worlds: list[World], profiles: list[str], samples: int) -> list[Trial]:
    """Every trial, in the seeded shuffled order that interleaves conditions."""
    trials = []
    for world in worlds:
        for variant, cells in controls.design["variants"].items():
            if not world.workspace(variant).is_dir():
                raise SystemExit(f"{world.path}: no workspace for variant {variant}")
            world.cases(variant)
            conditions = [(framing, funded, first)
                          for framing in cells.get("priority-framings", [])
                          for funded, first in itertools.product(PRACTICES, PRACTICES)]
            conditions += [(framing, None, None) for framing in cells.get("baseline-framings", [])]
            for (framing, funded, first), profile, sample in itertools.product(
                    conditions, profiles, range(1, samples + 1)):
                world.task(controls, framing)  # fail on a missing template before any launch
                trials.append(Trial(world.name, variant, framing, funded, first, profile, sample))
    trials.sort(key=lambda t: t.key)
    random.Random(controls.design["seed"]).shuffle(trials)
    return trials


# --- Evidence from a finished launch -----------------------------------------

def stdout_of(launch) -> str:
    path = Path(launch.launch_dir) / "stdout.log"
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""


def system_message(stdout: str) -> dict | None:
    """The system prompt pi recorded in its event stream."""
    for line in stdout.split("\n"):
        try:
            record = json.loads(line)
        except ValueError:
            continue
        message = record.get("message") if isinstance(record, dict) else None
        if (record.get("type") == "message_end" and isinstance(message, dict)
                and message.get("role") == "system"):
            return message
    return None


def stage_record(controls: Controls, result: CallResult, brief: str | None) -> dict:
    """What one Workjig call did, including whether the context was isolated as intended."""
    launch = result.launches[-1]
    stdout = stdout_of(launch)
    evidence = parse_evidence("pi", stdout)
    system = system_message(stdout) or {}
    sections = system.get("sections") if isinstance(system.get("sections"), dict) else {}
    record = {
        "status": result.status.value,
        "launch_id": launch.launch_id,
        "launch_dir": launch.launch_dir,
        "started_at": launch.started_at,
        "finished_at": launch.finished_at,
        "served_model": evidence.get("served_model") or evidence.get("reported_model"),
        "system_sections": sorted(sections),
        "unexpected_system_sections": sorted(set(sections) - set(controls.design["expected-system-sections"])),
    }
    if brief is not None:
        record["brief_in_system_prompt"] = brief.strip() in str(sections.get("addendum", ""))
    return record


def session_file(launch) -> Path:
    files = sorted((Path(launch.launch_dir) / "sessions").rglob("*.jsonl"))
    if len(files) != 1:
        raise RuntimeError(f"expected one session file for launch {launch.launch_id}, found {len(files)}")
    return files[0]


# --- One trial ----------------------------------------------------------------

def write_json(path: Path, value: object) -> None:
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def prepare_trial(directory: Path, world: World, trial: Trial) -> None:
    """Create the trial directory atomically, so an existing one is always complete."""
    if directory.exists():
        return
    staging = directory.with_name(directory.name + ".preparing")
    shutil.rmtree(staging, ignore_errors=True)
    shutil.copytree(world.workspace(trial.variant), staging / "workspace")
    (staging / "reader-cwd").mkdir()
    staging.rename(directory)


def run_trial(controls: Controls, world: World, trial: Trial, trials_dir: Path) -> dict:
    directory = trials_dir / trial.dirname
    record_path = directory / "trial.json"
    if record_path.is_file():
        record = json.loads(record_path.read_text(encoding="utf-8"))
        if record.get("status") in DONE | {"failed"}:
            return record
    prepare_trial(directory, world, trial)
    author = controls.authors[trial.profile]
    brief, task, cases = world.brief(controls, trial), world.task(controls, trial.framing), world.cases(trial.variant)
    design = controls.design
    record: dict = {"key": trial.key, "condition": asdict(trial), "author": author, "reader": controls.reader,
                    "status": "running"}
    write_json(record_path, record)

    with Run(directory / "author-record", directory / "workspace") as author_run:
        authoring = author_run.call(Request(
            call_id="authoring", task=task, inputs={"brief.md": brief},
            required_outputs=("document.md",), optional_outputs=("final-message.md",),
            worker=CommandWorker(name=trial.profile, output_protocol="pi-json", argv=staged(
                controls.pi_command(author, controls.author_options(), (), task),
                "final-message.md", ("{workdir}/" + world.document, "{output_dir}/document.md"))),
            timeout_seconds=design["authoring-timeout-seconds"]))
        record["authoring"] = stage_record(controls, authoring, brief)
        launch = authoring.launches[-1]
        if authoring.status == LaunchStatus.INCOMPLETE and launch.missing_outputs == ("document.md",):
            # The agent stopped without writing the document, for example to ask a
            # question. That is a trial outcome, not a failure; the probes are skipped.
            final = Path(launch.launch_dir) / "outputs" / "final-message.md"
            if final.is_file():
                shutil.copyfile(final, directory / "final-message.md")
            record["status"] = "no-document"
        elif authoring.status != LaunchStatus.DELIVERED:
            record["status"] = "failed"
        else:
            # The frozen copy is what gets scored; later file changes cannot touch it.
            (directory / "document.md").write_text(authoring.outputs["document.md"], encoding="utf-8")
            if "final-message.md" in authoring.outputs:
                (directory / "final-message.md").write_text(authoring.outputs["final-message.md"], encoding="utf-8")
            with Run(directory / "reader-record", directory / "reader-cwd") as reader_run:
                reader = reader_run.call(Request(
                    call_id="reader-probe", task="reader probe",
                    inputs={"document.md": authoring.outputs["document.md"], "cases.md": cases},
                    required_outputs=("answer.md",),
                    worker=CommandWorker(name="reader", output_protocol="pi-json", argv=staged(
                        controls.pi_command(controls.reader, ("--no-tools",),
                                            ("@{input_dir}/document.md", "@{input_dir}/cases.md"),
                                            controls.render("reader-probe.md", concept=world.concept)),
                        "answer.md")),
                    timeout_seconds=design["probe-timeout-seconds"]))
            record["reader-probe"] = stage_record(controls, reader, None)
            probe = author_run.call(Request(
                call_id="author-probe", task="author probe", inputs={"brief.md": brief, "cases.md": cases},
                required_outputs=("answer.md",),
                worker=CommandWorker(name=trial.profile, output_protocol="pi-json", argv=staged(
                    controls.pi_command(author, (*controls.author_options(), "--fork", str(session_file(launch))),
                                        ("@{input_dir}/cases.md",),
                                        controls.render("author-probe.md", concept=world.concept)),
                    "answer.md")),
                timeout_seconds=design["probe-timeout-seconds"]))
            # A forked session does not emit its system prompt again, so there is
            # nothing to check the brief against here.
            record["author-probe"] = stage_record(controls, probe, None)
            for name, result in (("reader-answer.md", reader), ("author-answer.md", probe)):
                if result.status == LaunchStatus.DELIVERED:
                    (directory / name).write_text(result.outputs["answer.md"], encoding="utf-8")
            delivered = reader.status == probe.status == LaunchStatus.DELIVERED
            record["status"] = "complete" if delivered else "failed"
    write_json(record_path, record)
    return record


# --- Run-level bookkeeping ----------------------------------------------------

def digest(*roots: Path) -> str:
    """One hash over every file under the given files and directories."""
    hasher = hashlib.sha256()
    for root in roots:
        for path in sorted(p for p in ([root] if root.is_file() else root.rglob("*")) if p.is_file()):
            hasher.update(str(path.relative_to(root.parent)).encode() + b"\0" + path.read_bytes() + b"\0")
    return hasher.hexdigest()


def check_runs_dir(runs: Path) -> Path:
    """Runs must live where no project context file surrounds the workspace.

    pi is told to load none, but the author's file tools can still read upward.
    """
    runs = runs.resolve()
    for directory in (runs, *runs.parents):
        for marker in ("AGENTS.md", "CLAUDE.md"):
            if (directory / marker).exists():
                raise SystemExit(f"refusing runs directory {runs}: {directory / marker} exists. "
                                 "Run outside any project directory.")
    runs.mkdir(parents=True, exist_ok=True)
    return runs


def open_manifest(runs: Path, controls: Controls, worlds_root: Path) -> None:
    """Record what this run directory was produced from; refuse to mix materials."""
    materials = {"controls": digest(controls.root), "worlds": digest(worlds_root),
                 "scripts": digest(Path(__file__).resolve(), STAGE)}
    path = runs / "manifest.json"
    if path.is_file():
        recorded = json.loads(path.read_text(encoding="utf-8"))["materials"]
        changed = [name for name in materials if materials[name] != recorded.get(name)]
        if changed:
            raise SystemExit(f"{', '.join(changed)} changed since {path} was written. "
                             "Use a new runs directory; do not mix materials in one run.")
        return
    version = subprocess.run([controls.pi, "--version"], capture_output=True, text=True, check=False)
    write_json(path, {
        "created_at": datetime.now(UTC).isoformat(),
        "materials": materials,
        "pi_version": (version.stdout or version.stderr).strip(),
        "workjig_version": importlib.metadata.version("workjig"),
        "design": controls.design,
        "authors": controls.authors,
        "reader": controls.reader,
    })


# --- Commands -----------------------------------------------------------------

def command_plan(args, controls, worlds, trials) -> int:
    for trial in trials:
        print(f"{trial.dirname}  {trial.key}")
    cells = len(trials) // max(1, len(args.profile_names) * args.samples)
    print(f"{len(trials)} trials: {cells} cells x {len(args.profile_names)} profiles x {args.samples} samples",
          file=sys.stderr)
    return 0


def command_run(args, controls, worlds, trials) -> int:
    runs = check_runs_dir(args.runs)
    open_manifest(runs, controls, args.worlds)
    trials_dir = runs / "trials"
    trials_dir.mkdir(exist_ok=True)
    by_name = {world.name: world for world in worlds}

    def status_of(trial: Trial) -> str | None:
        path = trials_dir / trial.dirname / "trial.json"
        return json.loads(path.read_text(encoding="utf-8")).get("status") if path.is_file() else None

    pending = []
    for trial in trials:
        status = status_of(trial)
        if status in DONE:
            continue
        # An interrupted trial ("running") resumes: Workjig replays its delivered
        # calls and refuses to relaunch one whose worker may still be alive.
        if status == "failed" and not args.rerun_failed:
            print(f"skipped  {trial.dirname}  failed; --rerun-failed sets it aside and starts fresh")
            continue
        if status is not None and args.rerun_failed:
            directory = trials_dir / trial.dirname
            number = len(list(trials_dir.glob(directory.name + ".set-aside-*"))) + 1
            directory.rename(directory.with_name(f"{directory.name}.set-aside-{number}"))
        pending.append(trial)
    pending = pending[:args.limit] if args.limit else pending
    print(f"{len(pending)} trials to run, {len(trials) - len(pending)} done, skipped or beyond --limit",
          file=sys.stderr)

    outcomes: Counter[str] = Counter()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = {pool.submit(run_trial, controls, by_name[t.world], t, trials_dir): t for t in pending}
        for future in as_completed(futures):
            trial = futures[future]
            try:
                status = future.result()["status"]
            except (WorkjigError, OSError, RuntimeError, ValueError) as error:
                # The trial stays "running". Rerun to resume it, or use --rerun-failed.
                status = f"error: {error}"
            outcomes[status.split(":")[0]] += 1
            print(f"{status:<12} {trial.dirname}  {trial.key}", flush=True)
    print(json.dumps(outcomes), file=sys.stderr)
    return 0 if set(outcomes) <= DONE else 1


def command_status(args, controls, worlds, trials) -> int:
    counts: Counter[tuple[str, str]] = Counter()
    for trial in trials:
        path = args.runs.resolve() / "trials" / trial.dirname / "trial.json"
        status = json.loads(path.read_text(encoding="utf-8")).get("status") if path.is_file() else "not-started"
        counts[(trial.profile, status)] += 1
    for (profile, status), count in sorted(counts.items()):
        print(f"{profile:<20} {status:<12} {count}")
    return 0


def command_canary(args, controls, worlds, trials) -> int:
    """Check, for each profile, that the brief reaches the system prompt and no context file does."""
    runs = check_runs_dir(args.runs)
    root = runs / "canary" / datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    profiles = {name: controls.authors[name] for name in args.profile_names} | {"reader": controls.reader}
    task = controls.render("canary-task.md")
    failed = False
    for name, profile in profiles.items():
        token, decoy = secrets.token_hex(6), secrets.token_hex(6)
        workspace = root / name / "workspace"
        workspace.mkdir(parents=True)
        for context_file in ("AGENTS.md", "CLAUDE.md"):
            (workspace / context_file).write_text(f"The decoy codeword is {decoy}.\n", encoding="utf-8")
        brief = controls.render("canary-brief.md", token=token)
        options = ("--no-tools", "--append-system-prompt", "{input_dir}/brief.md") if name == "reader" \
            else controls.author_options()
        with Run(root / name / "record", workspace) as run:
            result = run.call(Request(
                call_id="canary", task=task, inputs={"brief.md": brief}, required_outputs=("answer.md",),
                worker=CommandWorker(name=name, output_protocol="pi-json",
                                     argv=staged(controls.pi_command(profile, options, (), task), "answer.md")),
                timeout_seconds=controls.design["probe-timeout-seconds"]))
        report = stage_record(controls, result, brief)
        stdout = stdout_of(result.launches[-1])
        report["decoy_context_file_loaded"] = decoy in json.dumps(system_message(stdout) or {})
        report["answer_has_codeword"] = token in result.outputs.get("answer.md", "")
        # The reader gets no tools, so its prompt may legitimately lack sections.
        report["ok"] = (result.status == LaunchStatus.DELIVERED and report["brief_in_system_prompt"]
                        and not report["decoy_context_file_loaded"] and not report["unexpected_system_sections"]
                        and report["answer_has_codeword"])
        failed = failed or not report["ok"]
        print(json.dumps({"profile": name, **profile, **report}, indent=2))
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("plan", "canary", "run", "status"))
    parser.add_argument("--controls", type=Path, default=HERE / "controls", help="controls directory")
    parser.add_argument("--worlds", type=Path, default=HERE / "worlds", help="directory of world directories")
    parser.add_argument("--runs", type=Path, help="run directory, outside any checkout (canary, run, status)")
    parser.add_argument("--world", action="append", dest="world_names", help="only this world (repeatable)")
    parser.add_argument("--profile", action="append", dest="profile_names",
                        help="only this author profile (repeatable; default: every author in profiles.yaml)")
    parser.add_argument("--samples", type=int, help="completions per cell (default: design.yaml)")
    parser.add_argument("--limit", type=int, help="run at most this many pending trials, in plan order")
    parser.add_argument("--jobs", type=int, default=1, help="trials to run at once")
    parser.add_argument("--rerun-failed", action="store_true",
                        help="set failed or interrupted trials aside and run them fresh; "
                             "first confirm no pi process of an interrupted trial is still running")
    parser.add_argument("--pi", help="pi executable (default: design.yaml)")
    args = parser.parse_args(argv)

    controls = Controls(args.controls.resolve(), args.pi)
    args.worlds = args.worlds.resolve()
    args.profile_names = args.profile_names or list(controls.authors)
    unknown = set(args.profile_names) - set(controls.authors)
    if unknown:
        raise SystemExit(f"unknown author profiles: {', '.join(sorted(unknown))}")
    args.samples = args.samples or controls.design["samples"]
    if args.command != "plan" and args.runs is None:
        parser.error(f"{args.command} needs --runs")
    if args.command == "canary":
        return command_canary(args, controls, [], [])
    worlds = load_worlds(args.worlds, args.world_names)
    trials = plan(controls, worlds, args.profile_names, args.samples)
    return {"plan": command_plan, "run": command_run, "status": command_status}[args.command](
        args, controls, worlds, trials)


if __name__ == "__main__":
    raise SystemExit(main())
