"""Launch the frozen scope study through Workjig. See study/protocol.md."""

import argparse
import hashlib
import json
import subprocess
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from dataclasses import asdict
from pathlib import Path

from workjig import Request, Run, read_run

from commonplace.headless.harness import HARNESSES, model_used
from commonplace.headless.profiles import load_profile

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "kb/work/silent-question-shift/study"
ROSTER = ROOT / "kb/instructions/worker-profiles.yaml"
READERS = ("codex-astra", "sonnet")
FROZEN = {
    "plan": "bfc40d62c1df88fff62e6bc2dd9b9b7db0ff0237b6bf91389b4f06f1e1c0488b",
    "cases": "bd3543f49a84cc79239db81e847b59efb6d348156d1a0d235dd57500bf78e0ca",
    "calibration": "2fc91e0da66ba85a685d69a23a93342d97e28e0b8f8c00e70834c4f44754ab8d",
}


def frozen(name):
    data = (STUDY / f"{name}.jsonl").read_bytes()
    if hashlib.sha256(data).hexdigest() != FROZEN[name]:
        raise ValueError(f"{name} differs from the frozen study")
    return [json.loads(line) for line in data.splitlines()]


def card_for(cell, case, answer):
    """Expose the property, numbered fields, unedited rule and observed facts only."""
    brief = cell["inputs"]["brief.md"].split("\n\n")[0]
    prop = brief.split(" Assess ", 1)[1].removesuffix(".")
    fields = cell["inputs"]["notes.md"].splitlines()
    labels = [field.split()[0] for field in fields]
    if case["intent"]["genre"] == "function":
        examples = [e["row"] for e in case["examples"]]
        if any(list(row) != labels for row in examples):
            raise ValueError("Field mismatch")
    else:
        examples = [
            dict(zip(labels, e["observations"], strict=True)) for e in case["examples"]
        ]
    return {"property": prop, "fields": fields, "rule": answer, "examples": examples}


def read_record(folder):
    return json.loads((folder / "result.json").read_text(encoding="utf-8"))


def launch(folder, profile_name, task, inputs):
    """Refuse an occupied job directory, including an incomplete reservation."""
    profile = load_profile(ROSTER, profile_name, "sub-worker")
    request = Request(
        "answer",
        task,
        inputs,
        ("answer.md",),
        HARNESSES[profile.harness].worker(profile),
        timeout_seconds=210,
        max_launches=1,
    )
    folder.mkdir()
    project = folder / "project"
    subprocess.run(["git", "init", "-q", str(project)], check=True)
    with Run(folder / "records", project) as run:
        result = run.call(request)
        (attempt,) = result.launches
        row = {
            "profile": profile_name,
            "settings": asdict(profile),
            "model": model_used(profile, attempt),
            "digest": result.request_hash,
            "started": attempt.started_at,
            "finished": attempt.finished_at,
            "status": result.status.value,
            "problem": dict(attempt.problem) if attempt.problem else None,
            "answer": result.outputs.get("answer.md"),
        }
        (folder / "result.json").write_text(
            json.dumps(row, ensure_ascii=False), encoding="utf-8"
        )
        print(folder.name, profile_name, row["model"], row["status"], flush=True)
        if result.status in ("usage_limit", "launch_error", "process_error"):
            raise RuntimeError(f"Check {folder.name} before continuing")


def batch(jobs, parallel):
    """Submit in order, capping outstanding work even on an infrastructure error."""
    pending = set()
    with ThreadPoolExecutor(parallel) as pool:
        for folder, profile, task, inputs in jobs:
            if (folder / "result.json").is_file():
                continue
            if len(pending) >= parallel:
                done, pending = wait(pending, return_when=FIRST_COMPLETED)
                for past in done:
                    past.result()
            current = pool.submit(launch, folder, profile, task, inputs)
            pending.add(current)
            # Do not let a later project race ahead of this launch.
            while not current.done() and not any(
                (folder / "records").glob("launches/*/stdout.log")
            ):
                time.sleep(0.05)
            if current.done():
                current.result()
        for job in pending:
            job.result()


def generators(root, plan, parallel):
    def jobs(indices, attempt):
        for i in indices:
            cell = plan[i - 1]
            yield (
                root / f"g{i:03}-{attempt}",
                cell["profile"],
                cell["task"],
                cell["inputs"],
            )

    batch(jobs(range(1, len(plan) + 1), 1), parallel)
    missing = [
        i
        for i in range(1, len(plan) + 1)
        if read_record(root / f"g{i:03}-1")["answer"] is None
    ]
    batch(jobs(missing[:6], 2), parallel)


def reader_jobs(root, plan, cases, task):
    for i, cell in enumerate(plan, 1):
        first = read_record(root / f"g{i:03}-1")
        if first["answer"] is None:
            retry = root / f"g{i:03}-2"
            if not retry.exists():
                continue
            second = read_record(retry)
            if first["digest"] != second["digest"]:
                raise ValueError(f"Retry mismatch at {i}")
            if second["answer"] is None:
                continue
            first = second
        card = card_for(cell, cases[cell["set"]], first["answer"])
        for j, profile in enumerate(READERS):
            yield root / f"r{i:03}-{j}", profile, task, {"card.json": json.dumps(card)}


def verified(folder, profile, task, inputs):
    """Check records against the actual Workjig material before exporting them."""
    row = read_record(folder)
    view = read_run(folder / "records")
    (call,) = view.calls
    (attempt,) = call.launches
    if not (
        row["profile"] == profile
        and call.task == task
        and call.inputs == inputs
        and call.required_outputs == ("answer.md",)
        and call.request_hash == row["digest"]
        and call.status == row["status"]
        and call.outputs.get("answer.md") == row["answer"]
        and attempt.started_at == row["started"]
        and attempt.finished_at == row["finished"]
        and attempt.problem == row["problem"]
        and attempt.timeout_seconds == 210
        and attempt.max_launches == 1
    ):
        raise ValueError(f"Workjig record mismatch in {folder.name}")
    if profile in ("sonnet", "haiku"):
        stdout = view.launch_files(attempt).stdout.read_text(encoding="utf-8").splitlines()
        if stdout:
            row["reported_usd"] = json.loads(stdout[-1]).get("total_cost_usd")
    return row


def export(root, plan, cases, task):
    """Bundle the raw attempts. Operator judgments remain a separate step."""
    rows = []
    remaining = 6
    for i, cell in enumerate(plan, 1):
        args = (cell["profile"], cell["task"], cell["inputs"])
        attempts = [verified(root / f"g{i:03}-1", *args)]
        if attempts[0]["answer"] is None and remaining:
            attempts.append(verified(root / f"g{i:03}-2", *args))
            remaining -= 1
        rows.append({"line": i, "attempts": attempts, "readers": []})
    for folder, profile, goal, inputs in reader_jobs(root, plan, cases, task):
        row = rows[int(folder.name[1:4]) - 1]
        row["readers"].append(verified(folder, profile, goal, inputs))
    for row in rows:
        print(json.dumps(row, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("generate", "read", "export"))
    parser.add_argument("run_directory", type=Path)
    parser.add_argument("--jobs", type=int, default=6)
    args = parser.parse_args()
    root = args.run_directory.resolve()
    if root.is_relative_to(ROOT) or not root.is_dir():
        parser.error("Use a private run directory outside the checkout")
    plan = frozen("plan")
    cases = {c["set"]: c for c in frozen("cases")}
    (task,) = {r["task"] for r in frozen("calibration")}
    for cell in plan:
        card_for(cell, cases[cell["set"]], "")
    if args.phase == "export":
        export(root, plan, cases, task)
    elif args.phase == "generate":
        generators(root, plan, args.jobs)
    else:
        batch(list(reader_jobs(root, plan, cases, task)), args.jobs)


if __name__ == "__main__":
    main()
