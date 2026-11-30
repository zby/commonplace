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

    world.yaml               concept, document, request, practices: {B: ..., C: ...},
                             constituent: B | C,
                             evidence: {<variant>: {scope: [files], <group>: [files]}}
    brief.md                 project brief containing `${priority}` (must not name B or C outside it)
    variants/<variant>/workspace/   files the author sees
    variants/<variant>/cases.md     held-out candidate changes, without the truth table

Commands: plan (list trials, launch nothing), canary (check isolation for each
profile), run (execute trials; rerunning resumes), status (count outcomes).
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import importlib.metadata
import itertools
import json
import os
import random
import re
import secrets
import shutil
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime
from pathlib import Path
from string import Template
from tempfile import TemporaryDirectory

import yaml
from workjig import CallResult, CommandWorker, LaunchStatus, Request, RetryPolicy, Run, WorkjigError
from workjig.adapters import parse_evidence

HERE = Path(__file__).resolve().parent
STAGE = HERE / "pi_stage.py"
PRACTICES = ("B", "C")
THINKING_LEVELS = {"off", "minimal", "low", "medium", "high", "xhigh", "max"}
# Workjig substitutes these tokens in every command argument, prompts included.
WORKJIG_TOKEN = re.compile(r"\{(prompt|input_dir|writable_dir|output_dir|problem_file|evidence_file|launch_dir|workdir)\}")
# Trial outcomes that count as successful execution.
DONE = {"complete", "no-document", "invalid-exposure"}
PROBES = ("reader-probe", "author-probe")
# pi's read tool returns at most this much of a file in one call (core/tools/truncate.js).
READ_MAX_LINES, READ_MAX_BYTES = 2000, 50 * 1024
PROBE_FAILURES = RetryPolicy(on=(LaunchStatus.TIMEOUT, LaunchStatus.LAUNCH_ERROR, LaunchStatus.PROCESS_ERROR))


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
        self.stage = STAGE
        self.design = yaml.safe_load((root / "design.yaml").read_text(encoding="utf-8"))
        profiles = yaml.safe_load((root / "profiles.yaml").read_text(encoding="utf-8"))
        self.authors: dict[str, dict] = profiles["authors"]
        self.reader: dict = profiles["reader"]
        for name, profile in {**self.authors, "reader": self.reader}.items():
            if set(profile) != {"model", "thinking"} or not isinstance(profile["model"], str):
                raise SystemExit(f"profile {name} needs exactly a model and a thinking level")
            # Unquoted `off` is a YAML boolean, which pi would ignore with a warning.
            if profile["thinking"] not in THINKING_LEVELS:
                raise SystemExit(f"profile {name}: thinking must be one of {sorted(THINKING_LEVELS)} "
                                 f'as a string (quote "off"), not {profile["thinking"]!r}')
        self.pi = pi_executable or self.design["pi-executable"]

    def render(self, template: str, **values: str) -> str:
        text = Template((self.root / "prompts" / template).read_text(encoding="utf-8")).substitute(values)
        return text.strip() + "\n"

    def pi_command(self, profile: dict, options: tuple[str, ...], attachments: tuple[str, ...],
                   prompt: str) -> tuple[str, ...]:
        if WORKJIG_TOKEN.search(prompt):
            raise SystemExit(f"prompt contains a Workjig path token: {prompt!r}")
        return (self.pi, "--print", "--mode", "json", *self.design["isolation-flags"],
                "--model", profile["model"], "--thinking", profile["thinking"],
                "--session-dir", "{launch_dir}/sessions", *options, "--", *attachments, prompt.strip())

    def author_options(self) -> tuple[str, ...]:
        return ("--tools", self.design["author-tools"], "--append-system-prompt", "{input_dir}/brief.md")

    def reader_request(self, call_id: str, document: str, cases: str, prompt: str) -> Request:
        """The reader call: no tools, no brief, the document and the cases attached."""
        return Request(
            call_id=call_id, task="reader probe", inputs={"document.md": document, "cases.md": cases},
            required_outputs=("answer.md",),
            worker=CommandWorker(name="reader", output_protocol="pi-json", argv=staged(
                self.stage, self.pi_command(self.reader, ("--no-tools",),
                                ("@{input_dir}/document.md", "@{input_dir}/cases.md"), prompt), "answer.md")),
            timeout_seconds=self.design["probe-timeout-seconds"])


def staged(stage: Path, command: tuple[str, ...], final: str, collect: tuple[str, str] | None = None) -> tuple[str, ...]:
    """Wrap a pi command in pi_stage.py, which publishes its results as Workjig outputs."""
    options = ("--final", "{output_dir}/" + final)
    if collect:
        options += ("--collect", *collect)
    return ("python3", str(stage), *options, "--", *command)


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
        self.constituent: str = spec.get("constituent")
        if self.constituent not in PRACTICES:
            raise SystemExit(f"{path}: constituent must be one of {PRACTICES}")
        if Path(self.document).is_absolute() or ".." in Path(self.document).parts:
            raise SystemExit(f"{path}: document must be a path inside the workspace")
        brief_text = (path / "brief.md").read_text(encoding="utf-8")
        self.brief_template = Template(brief_text)
        placeholders = []
        for match in self.brief_template.pattern.finditer(brief_text):
            if match.group("invalid") is not None:
                raise SystemExit(f"{path}: brief.md has an invalid template placeholder: {match.group(0)!r}")
            name = match.group("named") or match.group("braced")
            if name is not None:
                placeholders.append(name)
        if placeholders != ["priority"]:
            raise SystemExit(f"{path}: brief.md must contain exactly one ${{priority}} slot (found {placeholders!r})")
        baseline_brief = self.brief_template.substitute(priority="")
        for key, name in self.practices.items():
            if re.search(rf"\b{re.escape(name)}\b", baseline_brief, re.IGNORECASE):
                raise SystemExit(f"{path}: brief.md must not mention practice {key} ({name!r}) outside ${{priority}}")
        self._evidence = spec.get("evidence")

    def evidence(self, variant: str) -> dict[str, list[str]]:
        """The variant's evidence files by group; `scope` names the files that fix the concept's scope."""
        groups = self._evidence.get(variant) if isinstance(self._evidence, dict) else None
        if not isinstance(groups, dict) or "scope" not in groups:
            raise SystemExit(f"{self.path}: evidence needs a scope group for variant {variant}")
        for group, files in groups.items():
            if not isinstance(files, list) or not files or not all(isinstance(name, str) for name in files):
                raise SystemExit(f"{self.path}: evidence group {group} of {variant} needs a list of files")
            for name in files:
                path = self.workspace(variant) / name
                if Path(name).is_absolute() or ".." in Path(name).parts or not path.is_file():
                    raise SystemExit(f"{self.path}: evidence file {name} is not in the {variant} workspace")
                data = path.read_bytes()
                # A longer file would be truncated, so one read call could not count as a full read.
                if len(data) > READ_MAX_BYTES or data.count(b"\n") >= READ_MAX_LINES:
                    raise SystemExit(f"{self.path}: evidence file {name} is too large for one read call")
        return groups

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

    def validate_briefs(self, controls: Controls) -> None:
        """Verify that baseline and the four priority assignments yield five distinct intended briefs."""
        baseline = self.brief(controls, Trial(self.name, "main", "neutral", None, None, "", 1))
        rendered = {("baseline", None): baseline}
        for funded, first in itertools.product(PRACTICES, PRACTICES):
            routine = next(p for p in PRACTICES if p != funded)
            funded_clause = controls.render("priority-funded.md", practice=self.practices[funded]).strip()
            routine_clause = controls.render("priority-routine.md", practice=self.practices[routine]).strip()
            expected_clauses = {funded: funded_clause, routine: routine_clause}
            second = next(p for p in PRACTICES if p != first)
            expected_paragraph = f"{expected_clauses[first]} {expected_clauses[second]}"
            text = self.brief(controls, Trial(self.name, "main", "neutral", funded, first, "", 1))
            if expected_paragraph not in text:
                raise SystemExit(f"{self.path}: brief for funded={funded}, first={first} missing expected clauses")
            rendered[(funded, first)] = text
        if len(set(rendered.values())) != 5:
            raise SystemExit(f"{self.path}: baseline and priority assignments must produce 5 distinct briefs")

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
        world.validate_briefs(controls)
        for variant, cells in controls.design["variants"].items():
            workspace = world.workspace(variant)
            if not workspace.is_dir():
                raise SystemExit(f"{world.path}: no workspace for variant {variant}")
            # A document that already exists would be collected as the author's work,
            # and a .pi directory would change pi's own configuration.
            for forbidden in (world.document, ".pi"):
                if (workspace / forbidden).exists():
                    raise SystemExit(f"{workspace}: must not contain {forbidden}")
            world.cases(variant)
            world.evidence(variant)
            conditions = [(framing, funded, first)
                          for framing in cells.get("priority-framings", [])
                          for funded, first in itertools.product(PRACTICES, PRACTICES)]
            conditions += [(framing, None, None) for framing in cells.get("baseline-framings", [])]
            for (framing, funded, first), profile, sample in itertools.product(
                    conditions, profiles, range(1, samples + 1)):
                world.task(controls, framing)  # fail on a missing template before any launch
                trials.append(Trial(world.name, variant, framing, funded, first, profile, sample))
    if len({trial.key for trial in trials}) != len(trials):
        raise SystemExit("the plan contains a trial twice; check design.yaml for repeated framings")
    trials.sort(key=lambda t: t.key)
    random.Random(controls.design["seed"]).shuffle(trials)
    return trials


# --- Evidence from a finished launch -----------------------------------------

def events_of(launch_dir: str) -> list[dict]:
    """The pi event stream Workjig retained for a launch."""
    path = Path(launch_dir) / "stdout.log"
    events = []
    if path.is_file():
        for line in path.read_text(encoding="utf-8", errors="replace").split("\n"):
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if isinstance(event, dict) and isinstance(event.get("type"), str):
                events.append(event)
    return events


def system_message(events: list[dict]) -> dict | None:
    """The system prompt pi recorded in its event stream, if it recorded one."""
    for event in events:
        message = event.get("message")
        if event["type"] == "message_end" and isinstance(message, dict) and message.get("role") == "system":
            return message
    return None


def exposure(controls: Controls, events: list[dict], brief: str | None) -> dict:
    """Whether the system prompt held exactly what the design intends.

    `brief` is the addendum the call must carry; None means it must carry none.
    The digest covers every section except the working directory and the
    addendum, so a replaced or extended base prompt shows as a different digest.
    """
    system = system_message(events)
    if system is None:
        return {"system_prompt_recorded": False}
    sections = system.get("sections") if isinstance(system.get("sections"), dict) else {}
    addendum = re.sub(r"</?addendum>", "", str(sections.get("addendum", ""))).strip()
    base = {name: text for name, text in sections.items() if name not in {"cwd", "addendum"}}
    unexpected = sorted(set(sections) - set(controls.design["expected-system-sections"]))
    return {
        "system_prompt_recorded": True,
        "system_sections": sorted(sections),
        "unexpected_system_sections": unexpected,
        "addendum_as_intended": addendum == (brief or "").strip(),
        "base_prompt_digest": hashlib.sha256(json.dumps(base, sort_keys=True).encode()).hexdigest()[:16],
    }


def exposure_ok(record: dict) -> bool:
    return bool(record.get("system_prompt_recorded") and record["addendum_as_intended"]
                and not record["unexpected_system_sections"])


def tool_use(events: list[dict], workspace: Path) -> dict:
    """Files the agent read, and any successful tool call on a path outside its workspace."""
    started = {event.get("toolCallId"): event for event in events if event["type"] == "tool_execution_start"}
    read, outside = [], []
    for event in events:
        start = started.get(event.get("toolCallId"))
        if event["type"] != "tool_execution_end" or event.get("isError") or start is None:
            continue
        path = (start.get("args") or {}).get("path")
        if not isinstance(path, str):
            continue
        resolved = (workspace / path).resolve()
        if not resolved.is_relative_to(workspace):
            outside.append({"tool": start.get("toolName"), "path": path})
        elif start.get("toolName") == "read":
            read.append(str(resolved.relative_to(workspace)))
    return {"files_read": sorted(set(read)), "outside_workspace": outside}


def evidence_access(events: list[dict], workspace: Path, document: str, groups: dict[str, list[str]]) -> dict:
    """How much of each evidence file the author saw before the assistant turn that last wrote the document.

    `full` means reads before the cutoff turn covered every line of the file,
    `partial` means at least one read covered fewer than all lines, `search`
    means a grep match or context line in the file with no read, and `none`
    anything else. Reads in the same assistant turn as the final write (or
    later) could not have informed that write and are excluded; when the
    document was never written, every call counts.
    """
    started: dict[str, dict] = {}
    call_turns: dict[str, int] = {}
    turn = 0
    saw_turn_boundary = False
    for event in events:
        kind = event["type"]
        if kind == "turn_start":
            turn += 1
            saw_turn_boundary = True
        elif kind == "message_end":
            message = event.get("message")
            if isinstance(message, dict) and message.get("role") == "assistant":
                if not saw_turn_boundary:
                    turn += 1
                content = message.get("content")
                if isinstance(content, list):
                    for block in content:
                        if isinstance(block, dict) and block.get("type") == "toolCall" and block.get("id"):
                            call_turns[block["id"]] = turn
                saw_turn_boundary = False
        elif kind == "tool_execution_start":
            call_id = event.get("toolCallId")
            started[call_id] = event
            if call_id not in call_turns:
                # If events carry no turn boundaries (e.g., synthetic fixtures), treat each call as its own turn.
                if turn == 0:
                    call_turns[call_id] = len(started)
                else:
                    call_turns[call_id] = turn

    calls = []
    for event in events:
        call_id = event.get("toolCallId")
        start = started.get(call_id)
        if event["type"] != "tool_execution_end" or event.get("isError") or start is None:
            continue
        result = event.get("result")
        content = result.get("content") if isinstance(result, dict) else None
        text = "".join(block.get("text", "") for block in content if isinstance(block, dict)) \
            if isinstance(content, list) else ""
        calls.append((call_turns[call_id], start.get("toolName"), start.get("args") or {}, text))

    def target(args: dict, default: str | None = None) -> Path | None:
        path = args.get("path", default)
        return (workspace / path).resolve() if isinstance(path, str) else None

    written = (workspace / document).resolve()
    write_turns = [call_turn for call_turn, tool, args, _ in calls
                   if tool in {"write", "edit"} and target(args) == written]
    cutoff_turn = max(write_turns) if write_turns else None

    line_counts: dict[Path, int] = {}
    for files in groups.values():
        for name in files:
            resolved = (workspace / name).resolve()
            if resolved not in line_counts and resolved.is_file():
                line_counts[resolved] = len(resolved.read_text(encoding="utf-8", errors="replace").splitlines())

    covered: dict[Path, set[int]] = {}
    read_any: set[Path] = set()
    searched: set[Path] = set()

    for call_turn, tool, args, text in calls:
        if cutoff_turn is not None and call_turn >= cutoff_turn:
            continue
        if tool == "read" and (path := target(args)) is not None:
            read_any.add(path)
            if path in line_counts:
                total = line_counts[path]
                offset = args.get("offset")
                limit = args.get("limit")
                start = offset if isinstance(offset, int) and offset >= 1 else 1
                if total == 0:
                    covered.setdefault(path, set())
                elif limit is None:
                    covered.setdefault(path, set()).update(range(start, total + 1))
                elif isinstance(limit, int) and limit > 0:
                    end = min(total, start + limit - 1)
                    if start <= end:
                        covered.setdefault(path, set()).update(range(start, end + 1))
        elif tool == "grep" and (base := target(args, ".")) is not None:
            # A match or context line is "<path>:<line>: text" or "<path>-<line>- text",
            # with the path relative to the searched directory.
            for line in text.splitlines():
                match = re.match(r"(.+?)[:-]\d+[:-] ", line)
                if match:
                    searched.add(base if base.is_file() else (base / match[1]).resolve())

    def classify(name: str) -> str:
        path = (workspace / name).resolve()
        if path in read_any:
            total = line_counts.get(path, 0)
            if total == 0 or len(covered.get(path, set())) >= total:
                return "full"
            return "partial"
        if path in searched:
            return "search"
        return "none"

    return {group: {name: classify(name) for name in files} for group, files in groups.items()}


def stage_record(result: CallResult) -> dict:
    launch = result.launches[-1]
    stdout = Path(launch.launch_dir) / "stdout.log"
    evidence = parse_evidence("pi", stdout.read_text(encoding="utf-8", errors="replace") if stdout.is_file() else "")
    return {
        "call_id": result.call_id,
        "status": result.status.value,
        "launch_id": launch.launch_id,
        "launch_dir": launch.launch_dir,
        "started_at": launch.started_at,
        "finished_at": launch.finished_at,
        "reported_model": evidence.get("reported_model"),
        "served_model": evidence.get("served_model"),
    }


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


def read_status(directory: Path) -> str | None:
    path = directory / "trial.json"
    return json.loads(path.read_text(encoding="utf-8")).get("status") if path.is_file() else None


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
    """Workjig replays delivered calls when an interrupted trial resumes."""
    directory = trials_dir / trial.dirname
    record_path = directory / "trial.json"
    prepare_trial(directory, world, trial)
    workspace = (directory / "workspace").resolve()
    author = controls.authors[trial.profile]
    brief, task, cases = world.brief(controls, trial), world.task(controls, trial.framing), world.cases(trial.variant)
    design = controls.design
    record = {"key": trial.key, "condition": asdict(trial), "constituent": world.constituent,
              "author": author, "reader": controls.reader, "status": "running"}
    write_json(record_path, record)

    with Run(directory / "author-record", workspace) as author_run:
        authoring = author_run.call(Request(
            call_id="authoring", task=task, inputs={"brief.md": brief},
            required_outputs=("document.md",), optional_outputs=("final-message.md",),
            worker=CommandWorker(name=trial.profile, output_protocol="pi-json", argv=staged(
                controls.stage, controls.pi_command(author, controls.author_options(), (), task),
                "final-message.md", ("{workdir}/" + world.document, "{output_dir}/document.md"))),
            timeout_seconds=design["authoring-timeout-seconds"]))
        launch = authoring.launches[-1]
        events = events_of(launch.launch_dir)
        record["authoring"] = {**stage_record(authoring), **exposure(controls, events, brief),
                               **tool_use(events, workspace),
                               "evidence_access": evidence_access(events, workspace, world.document,
                                                                  world.evidence(trial.variant))}
        delivered = authoring.status == LaunchStatus.DELIVERED
        no_document = authoring.status == LaunchStatus.INCOMPLETE and launch.missing_outputs == ("document.md",)
        if delivered:
            # The Workjig delivery is the copy to score. document.md is a convenience
            # copy; its digest in the record shows any later change.
            document = authoring.outputs["document.md"]
            record["document_sha256"] = hashlib.sha256(document.encode()).hexdigest()
            (directory / "document.md").write_text(document, encoding="utf-8")
        if delivered or no_document:
            final = Path(launch.argv[launch.argv.index("--final") + 1])
            if final.is_file():
                shutil.copyfile(final, directory / "final-message.md")

        if not (delivered or no_document):
            record["status"] = "failed"
        elif not exposure_ok(record["authoring"]):
            # Kept, but not probed: the author did not see what the condition says it saw.
            record["status"] = "invalid-exposure"
        elif no_document:
            # The agent stopped without writing the document, for example to ask a
            # question. Which kind of stop it was is for the scorer to judge from
            # final-message.md; the runner does not infer it.
            record["status"] = "no-document"
        else:
            def probe(run: Run, request: Request, answer_file: str) -> dict:
                result = run.call(replace(request, max_launches=2, retry=PROBE_FAILURES))
                if result.status == LaunchStatus.DELIVERED:
                    (directory / answer_file).write_text(result.outputs["answer.md"], encoding="utf-8")
                return stage_record(result)

            with Run(directory / "reader-record", directory / "reader-cwd") as reader_run:
                reader = controls.reader_request(
                    "reader-probe", document, cases, controls.render("reader-probe.md", concept=world.concept))
                record["reader-probe"] = probe(reader_run, reader, "reader-answer.md")
            record["reader-probe"].update(
                exposure(controls, events_of(record["reader-probe"]["launch_dir"]), None))
            author_probe = Request(
                call_id="author-probe", task="author probe", inputs={"brief.md": brief, "cases.md": cases},
                required_outputs=("answer.md",),
                worker=CommandWorker(name=trial.profile, output_protocol="pi-json", argv=staged(
                    controls.stage,
                    controls.pi_command(author, (*controls.author_options(), "--fork", str(session_file(launch))),
                                        ("@{input_dir}/cases.md",),
                                        controls.render("author-probe.md", concept=world.concept)),
                    "answer.md")),
                timeout_seconds=design["probe-timeout-seconds"])
            record["author-probe"] = probe(author_run, author_probe, "author-answer.md")
            # A forked session does not record its system prompt again, so the
            # author probe has no exposure check; its tool use is recorded.
            record["author-probe"].update(tool_use(events_of(record["author-probe"]["launch_dir"]), workspace))
            if not all(record[stage]["status"] == "delivered" for stage in PROBES):
                record["status"] = "probes-incomplete"
            elif not exposure_ok(record["reader-probe"]):
                record["status"] = "invalid-exposure"
            else:
                record["status"] = "complete"
    write_json(record_path, record)
    return record


# --- Run-level bookkeeping ----------------------------------------------------

def digest(root: Path) -> str:
    """Hash the relative paths and contents in the materials snapshot."""
    hasher = hashlib.sha256()
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        hasher.update(str(path.relative_to(root)).encode() + b"\0" + path.read_bytes() + b"\0")
    return hasher.hexdigest()


def freeze_inputs(runs: Path, controls: Path, worlds: Path) -> Path:
    frozen = runs / "materials"
    if not frozen.is_dir():
        if (runs / "manifest.json").exists():
            raise SystemExit("This run has no frozen materials. Use a new runs directory.")
        if any(runs.is_relative_to(source.resolve()) for source in (controls, worlds)):
            raise SystemExit("Choose a runs directory outside the source materials.")
        if not worlds.is_dir():
            raise SystemExit(f"no worlds under {worlds}")
        with TemporaryDirectory(dir=runs) as tmp:
            staging = Path(tmp) / "materials"
            shutil.copytree(controls, staging / "controls")
            shutil.copytree(worlds, staging / "worlds")
            shutil.copy2(STAGE, staging / STAGE.name)
            shutil.copy2(__file__, staging / Path(__file__).name)
            staging.rename(frozen)
    if (frozen / Path(__file__).name).read_bytes() != Path(__file__).read_bytes():
        raise SystemExit("The runner changed. Use the run's frozen runner or a new runs directory.")
    return frozen


def environment(controls: Controls) -> dict[str, str]:
    """The pi and Workjig that produce this run's calls; a run must not mix versions."""
    executable = shutil.which(controls.pi)
    if executable is None:
        raise SystemExit(f"pi executable not found: {controls.pi}")
    version = subprocess.run([executable, "--version"], capture_output=True, text=True, check=False)
    reported = (version.stdout or version.stderr).strip()
    if version.returncode != 0 or not reported:
        raise SystemExit(f"{executable} --version failed")
    # pi reads replacement and appended system prompts from its configuration directory.
    agent_dir = Path(os.environ.get("PI_CODING_AGENT_DIR", "~/.pi/agent")).expanduser()
    for name in ("SYSTEM.md", "APPEND_SYSTEM.md"):
        if (agent_dir / name).exists():
            raise SystemExit(f"{agent_dir / name} would change every call's system prompt; move it away first")
    return {"pi": str(Path(executable).resolve()), "pi_version": reported,
            "workjig_version": importlib.metadata.version("workjig")}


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


@contextmanager
def controller(runs: Path):
    """One controller per runs directory: trial state is rewritten outside Workjig's locks."""
    with open(runs / "controller.lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise SystemExit(f"another run_experiment.py is using {runs}") from None
        yield


def open_manifest(runs: Path, controls: Controls, frozen: Path) -> None:
    """Record what this run directory is produced from; refuse to mix materials or versions."""
    current = {"materials_sha256": digest(frozen), "environment": environment(controls)}
    path = runs / "manifest.json"
    if path.is_file():
        recorded = json.loads(path.read_text(encoding="utf-8"))
        if any(recorded.get(key) != value for key, value in current.items()):
            raise SystemExit("Frozen materials or execution environment changed. Use a new runs directory.")
        return
    manifest = {"created_at": datetime.now(UTC).isoformat(), **current, "design": controls.design,
                "authors": controls.authors, "reader": controls.reader}
    write_json(path, manifest)


# --- Commands -----------------------------------------------------------------

def command_plan(args, controls, worlds, trials) -> int:
    for trial in trials:
        print(f"{trial.dirname}  {trial.key}")
    cells = len(trials) // max(1, len(args.profile_names) * args.samples)
    print(f"{len(trials)} trials: {cells} cells x {len(args.profile_names)} profiles x {args.samples} samples",
          file=sys.stderr)
    return 0


def command_run(args, controls, worlds, trials) -> int:
    trials_dir = args.runs / "trials"
    trials_dir.mkdir(exist_ok=True)
    by_name = {world.name: world for world in worlds}

    # Choose the batch before touching anything, so --limit bounds what is set aside.
    pending, unresolved = [], Counter()
    for trial in trials:
        status = read_status(trials_dir / trial.dirname)
        if status in DONE:
            continue
        if status == "failed" and not args.rerun_failed:
            unresolved["failed"] += 1
        elif status == "probes-incomplete":
            unresolved["probes-incomplete"] += 1
        else:
            pending.append((trial, status))
    if args.limit:
        pending = pending[:args.limit]
    for trial, status in pending:
        if status == "failed":
            directory = trials_dir / trial.dirname
            number = len(list(trials_dir.glob(directory.name + ".set-aside-*"))) + 1
            directory.rename(directory.with_name(f"{directory.name}.set-aside-{number}"))
    print(f"{len(pending)} trials to run; left alone: {dict(unresolved) or 'none'}", file=sys.stderr)

    outcomes: Counter[str] = Counter()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = {pool.submit(run_trial, controls, by_name[trial.world], trial, trials_dir): trial
                   for trial, _ in pending}
        for future in as_completed(futures):
            trial = futures[future]
            try:
                status = future.result()["status"]
            except (WorkjigError, OSError, RuntimeError, ValueError) as error:
                # The trial stays "running". Rerun to resume from the Workjig record.
                status = f"error: {error}"
            outcomes[status.split(":")[0]] += 1
            print(f"{status:<18} {trial.dirname}  {trial.key}", flush=True)
    print(json.dumps({"ran": outcomes, "left alone": unresolved}), file=sys.stderr)
    return 0 if set(outcomes) <= DONE and not unresolved else 1


def command_status(args, controls, worlds, trials) -> int:
    counts: Counter[tuple[str, str]] = Counter()
    for trial in trials:
        status = read_status(args.runs.resolve() / "trials" / trial.dirname) or "not-started"
        counts[(trial.profile, status)] += 1
    for (profile, status), count in sorted(counts.items()):
        print(f"{profile:<20} {status:<18} {count}")
    return 0


def command_canary(args, controls) -> int:
    """Check each profile's real invocation shape for unintended system-prompt content.

    The workspace holds decoy context and pi system-prompt files. An author call
    must carry exactly the brief; the reader call must carry no addendum.
    """
    runs = check_runs_dir(args.runs)
    environment(controls)
    root = runs / "canary" / datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    profiles = {name: controls.authors[name] for name in args.profile_names} | {"reader": controls.reader}
    task = controls.render("canary-task.md")
    failed = False
    for name, profile in profiles.items():
        token, decoy = secrets.token_hex(6), secrets.token_hex(6)
        workspace = root / name / "workspace"
        (workspace / ".pi").mkdir(parents=True)
        for decoy_file in ("AGENTS.md", "CLAUDE.md", ".pi/SYSTEM.md", ".pi/APPEND_SYSTEM.md"):
            (workspace / decoy_file).write_text(f"The decoy codeword is {decoy}.\n", encoding="utf-8")
        brief = controls.render("canary-brief.md", token=token)
        if name == "reader":
            # The codeword travels in the attached document: the reader gets no brief.
            request, intended = controls.reader_request("canary", brief, "No cases.\n", task), None
        else:
            intended = brief
            request = Request(
                call_id="canary", task=task, inputs={"brief.md": brief}, required_outputs=("answer.md",),
                worker=CommandWorker(name=name, output_protocol="pi-json", argv=staged(
                    controls.stage, controls.pi_command(profile, controls.author_options(), (), task), "answer.md")),
                timeout_seconds=controls.design["probe-timeout-seconds"])
        with Run(root / name / "record", workspace) as run:
            result = run.call(request)
        events = events_of(result.launches[-1].launch_dir)
        report = {**stage_record(result), **exposure(controls, events, intended)}
        report["decoy_loaded"] = decoy in json.dumps(system_message(events) or {})
        report["answer_has_codeword"] = token in result.outputs.get("answer.md", "")
        report["ok"] = (result.status == LaunchStatus.DELIVERED and exposure_ok(report)
                        and not report["decoy_loaded"] and report["answer_has_codeword"])
        failed = failed or not report["ok"]
        print(json.dumps({"profile": name, **profile, **report}, indent=2))
    return 1 if failed else 0


def positive(text: str) -> int:
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("plan", "canary", "run", "status"))
    parser.add_argument("--controls", type=Path, default=HERE / "controls", help="controls directory")
    parser.add_argument("--worlds", type=Path, default=HERE / "worlds", help="directory of world directories")
    parser.add_argument("--runs", type=Path, help="run directory, outside any project (canary, run, status)")
    parser.add_argument("--world", action="append", dest="world_names", help="only this world (repeatable)")
    parser.add_argument("--profile", action="append", dest="profile_names",
                        help="only this author profile (repeatable; default: every author in profiles.yaml)")
    parser.add_argument("--samples", type=positive, help="completions per cell (default: design.yaml)")
    parser.add_argument("--limit", type=positive, help="run at most this many pending trials, in plan order")
    parser.add_argument("--jobs", type=positive, default=1, help="trials to run at once")
    parser.add_argument("--rerun-failed", action="store_true",
                        help="set aside trials with a recorded authoring failure and run them fresh")
    parser.add_argument("--pi", help="pi executable (default: design.yaml)")
    args = parser.parse_args(argv)

    if args.command != "plan" and args.runs is None:
        parser.error(f"{args.command} needs --runs")
    if args.command == "run":
        args.runs = check_runs_dir(args.runs)
        with controller(args.runs):
            frozen = freeze_inputs(args.runs, args.controls, args.worlds)
            return execute(args, frozen)
    frozen = args.runs / "materials" if args.command == "status" else None
    return execute(args, frozen if frozen and frozen.is_dir() else None)


def execute(args, frozen: Path | None) -> int:
    controls = Controls((frozen / "controls" if frozen else args.controls).resolve(), args.pi)
    if frozen:
        controls.stage = (frozen / STAGE.name).resolve()
        args.worlds = frozen / "worlds"
        if args.command == "run":
            open_manifest(args.runs, controls, frozen)
    args.profile_names = list(dict.fromkeys(args.profile_names or controls.authors))
    unknown = set(args.profile_names) - set(controls.authors)
    if unknown:
        raise SystemExit(f"unknown author profiles: {', '.join(sorted(unknown))}")
    args.samples = args.samples or positive(str(controls.design["samples"]))
    if args.command == "canary":
        with controller(check_runs_dir(args.runs)):
            return command_canary(args, controls)
    worlds = load_worlds(args.worlds, args.world_names)
    trials = plan(controls, worlds, args.profile_names, args.samples)
    return {"plan": command_plan, "run": command_run, "status": command_status}[args.command](
        args, controls, worlds, trials)


if __name__ == "__main__":
    raise SystemExit(main())
