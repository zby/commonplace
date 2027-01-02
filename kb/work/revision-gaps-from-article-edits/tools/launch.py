#!/usr/bin/env python3
"""Launch one sub-worker per brief in RUN/briefs/ and repeat. PAID unless --dry-run.

Cells are named CASE-ARM-PROFILE-N. Results go to RUN/state.json and
RUN/replies/. Cells already answered are skipped, so rerun the same command to
retry failures. Run outside the sandbox.
"""
import argparse
import json
import random
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from fnmatch import fnmatch
from pathlib import Path
from threading import Lock

from common import ROOT, answered, state

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("run", type=Path)
ap.add_argument("--profile", default="opus", help="default opus; codex-sol for replication")
ap.add_argument("--repeat", type=int, default=1)
ap.add_argument("--only", nargs="*", default=["*"], metavar="GLOB", help="brief names, e.g. '*-P' '03-*'")
ap.add_argument("--jobs", type=int, default=6)
ap.add_argument("--seed", type=int, default=0, help="seed for the launch order")
ap.add_argument("--timeout", type=int, default=900)
ap.add_argument("--dry-run", action="store_true")
a = ap.parse_args()

done = state(a.run)
briefs = [b for b in sorted((a.run / "briefs").glob("*.md")) if any(fnmatch(b.stem, g) for g in a.only)]
cells = [(f"{b.stem}-{a.profile}-{n}", b) for b in briefs for n in range(1, a.repeat + 1)]
cells = [(c, b) for c, b in cells if not (c in done and answered(done[c][-1]))]
random.Random(a.seed).shuffle(cells)
print(f"{len(cells)} launches with profile {a.profile}")
if a.dry_run:
    print("\n".join(c for c, _ in cells))
    raise SystemExit
(a.run / "replies").mkdir(exist_ok=True)
lock, failed = Lock(), []


def one(job):
    cell, brief = job
    start = time.time()
    r = subprocess.run(["commonplace-sub-worker", "run", "--profile", a.profile, "--brief", str(brief.resolve()),
                        "--timeout", str(a.timeout)], cwd=ROOT, capture_output=True, text=True, check=False)
    try:
        j = json.loads(r.stdout)
    except json.JSONDecodeError:
        j = {"status": "no-json", "problem": (r.stdout[-500:] + r.stderr[-500:])}
    j.update(start=start, seconds=round(time.time() - start), profile=a.profile)
    with lock:
        s = state(a.run)
        s.setdefault(cell, []).append(j)
        (a.run / "state.json").write_text(json.dumps(s, indent=1))
        if answered(j):
            (a.run / "replies" / f"{cell}.md").write_text(j["answer"])
        else:
            failed.append(cell)
    print(cell, j["status"], j.get("model"), j["seconds"], str(j.get("problem"))[:200], flush=True)


with ThreadPoolExecutor(a.jobs) as ex:
    list(ex.map(one, cells))
if failed:
    raise SystemExit(f"{len(failed)} not answered: {' '.join(failed)}")
