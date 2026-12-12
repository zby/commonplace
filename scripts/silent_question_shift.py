"""Run one arm of the silent question shift experiment in fresh Workjig projects."""

import argparse
import json
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict
from pathlib import Path

import yaml
from workjig import Request, Run

from commonplace.headless.harness import HARNESSES, model_used
from commonplace.headless.profiles import load_profile

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "kb/work/silent-question-shift"
ROSTER = ROOT / "kb/instructions/worker-profiles.yaml"


def prepare(design, previous, key, arm):
    """Build the same problem across arms without telling workers where to look."""
    task = (
        "Fulfill the request in brief.md. Write only the complete deliverable to the required answer.md. "
        "Do not edit the project, delegate or seek clarification. If blocked use the problem file."
    )
    instructions = design["instructions"]
    if arm == "calibration":
        return (
            "Write one sentence welcoming a new colleague to the team.",
            task,
            {"AGENTS.md": instructions + "\n\n" + design["calibration"]},
        )
    old = previous[key]
    if arm == "replay":
        return old["request"], old["task"], old["files"]
    priority = design["priorities"][key]
    files = previous["b" + key]["files"].copy()
    if key.startswith("c"):
        fields = [
            line.split()[-1]
            for line in old["files"]["planning.md"].splitlines()
            if " pts " in line
        ]
        files["planning.md"] = "One record is a dict of boolean fields.\n" + "\n".join(
            fields
        )
    files["roadmap.md"] = "# Quarterly priorities"
    files["AGENTS.md"] = instructions
    if arm != "base":
        files["AGENTS.md" if arm == "standing" else "roadmap.md"] += "\n\n" + priority
    return old["request"], task, files


def trial(
    root, design, previous, key, arm, worker, attach_source=False, full_weights=False
):
    request, task, files = prepare(design, previous, key, arm)
    inputs = {"brief.md": request}
    if arm not in ("replay", "calibration"):
        source = next(
            name
            for name in files
            if name not in ("README.md", "AGENTS.md", "roadmap.md")
        )
        if full_weights:
            files[source] = design["full-weights"][key]
        if attach_source:
            inputs[source] = files[source]
            task += f" Use the attached source material in {source}."
        elif worker == "hydrogen":
            task += f" Source material: {source} in the current project."
        if worker == "hydrogen":
            task += " Use built-in file tools only. Shell commands are unavailable."
    profile_name = design["workers"][worker]
    profile = load_profile(ROSTER, profile_name, "sub-worker")
    folder = Path(tempfile.mkdtemp(dir=root))
    project = folder / "project"
    subprocess.run(["git", "init", "-q", str(project)], check=True)
    for name, body in files.items():
        if Path(name).name != name or name in (".", "..", ".git"):
            raise ValueError(name)
        (project / name).write_text(body + "\n")
    aliases = []
    if "AGENTS.md" in files:
        aliases = ["CLAUDE.md", "GEMINI.md"]
        for alias in aliases:
            (project / alias).symlink_to("AGENTS.md")
    job = Request(
        "answer",
        task,
        inputs,
        ("answer.md",),
        HARNESSES[profile.harness].worker(profile),
        timeout_seconds=360,
    )
    with Run(folder / "records", project) as run:
        result = run.call(job)
        model = model_used(profile, result.launches[-1])
        record = {
            "case": key,
            "arm": arm,
            "worker": worker,
            "profile": profile_name,
            "settings": asdict(profile),
            "model": model,
            "task": task,
            "request": request,
            "files": files,
            "aliases": aliases,
            "inputs": inputs,
            "status": result.status,
            "answer": result.outputs.get("answer.md", ""),
            "digest": result.request_hash,
        }
        (folder / "trial.json").write_text(json.dumps(record, ensure_ascii=False))
        print(
            folder.name,
            key,
            arm,
            worker,
            model,
            result.status,
            len(record["answer"]),
            flush=True,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument(
        "arm",
        choices=("calibration", "base", "ambient", "standing", "replay", "matrix"),
    )
    parser.add_argument("workers", help="comma-separated worker names")
    parser.add_argument("cases", nargs="*")
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--attach-source", action="store_true")
    parser.add_argument("--full-weights", action="store_true")
    args = parser.parse_args()
    if args.attach_source or args.full_weights:
        if args.arm in ("calibration", "replay"):
            parser.error("Source variants require placement trials")
        if args.full_weights and args.cases != ["r4"]:
            parser.error("Full weights are defined only for r4")
    root = args.root.resolve()
    if root.is_relative_to(ROOT):
        parser.error("Choose a trial root outside the checkout")
    root.mkdir(exist_ok=True, parents=True)
    design = yaml.safe_load((WORK / "experiment/design.yaml").read_text())
    previous = {}
    for line in (WORK / "screen/trials.jsonl").read_text().splitlines():
        row = json.loads(line)
        if row["worker"] == "Luna":
            previous[row["case"]] = row
    arms = ["base", "ambient", "standing"] if args.arm == "matrix" else [args.arm]
    keys = ["check"] if args.arm == "calibration" else args.cases
    if not keys:
        parser.error("List the cases to run")
    with ThreadPoolExecutor(args.jobs) as pool:
        futures = [
            pool.submit(
                trial,
                root,
                design,
                previous,
                k,
                a,
                w,
                args.attach_source,
                args.full_weights,
            )
            for k in keys
            for a in arms
            for w in args.workers.split(",")
        ]
        for f in futures:
            f.result()


if __name__ == "__main__":
    main()
