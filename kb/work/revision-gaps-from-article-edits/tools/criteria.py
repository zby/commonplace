#!/usr/bin/env python3
"""Run draft criteria on notes with commonplace-review. PAID unless --dry-run.

One launch per note, criterion and profile. Writes OUT/*.json and prints a
Markdown table. Answered cells are skipped on a rerun. Run outside the sandbox.
"""
import argparse
import json
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from common import ROOT

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("out", type=Path)
ap.add_argument("--notes", nargs="+", required=True, help="repository paths")
ap.add_argument("--criterion-files", nargs="+", required=True, help="repository paths of draft gates")
ap.add_argument("--profiles", nargs="+", default=["opus"])
ap.add_argument("--jobs", type=int, default=4)
ap.add_argument("--timeout", type=int, default=1500)
ap.add_argument("--dry-run", action="store_true")
a = ap.parse_args()
for p in a.notes + a.criterion_files:
    if not (ROOT / p).is_file():
        ap.error(f"not a file in the repository: {p}")
if len({Path(g).stem for g in a.criterion_files}) < len(a.criterion_files):
    ap.error("criterion files need different names")

cells = [(i, n, g, p) for p in a.profiles for g in a.criterion_files for i, n in enumerate(a.notes, 1)]
lock, last = threading.Lock(), [0.0]


def path(cell):
    i, note, gate, profile = cell
    return a.out / f"{i}_{Path(note).stem[:40]}_{Path(gate).stem}_{profile}.json"


def pair(cell):
    try:
        d = json.loads(path(cell).read_text())
        return d["pairs"][0] | {"run-dir": d["run-dir"]}
    except (OSError, ValueError, KeyError, IndexError):
        return {}


def one(cell):
    _, note, gate, profile = cell
    with lock:  # space out the starts
        time.sleep(max(0, last[0] + 3 - time.time()))
        last[0] = time.time()
    with path(cell).open("w") as o, path(cell).with_suffix(".err").open("w") as e:
        subprocess.run(["commonplace-review", note, "--criterion-file", gate, "--profile", profile,
                        "--force", "--timeout", str(a.timeout)], cwd=ROOT, stdout=o, stderr=e, check=False)
    print(path(cell).name, pair(cell).get("state", "FAILED"), flush=True)


todo = [c for c in cells if pair(c).get("state") != "reviewed"]
print(f"{len(todo)} launches")
if a.dry_run:
    print("\n".join(path(c).name for c in todo))
    raise SystemExit
a.out.mkdir(parents=True, exist_ok=True)
with ThreadPoolExecutor(a.jobs) as ex:
    list(ex.map(one, todo))
print("\n| Note | Criterion | Profile | State | Outcome | Run directory |\n|---|---|---|---|---|---|")
for c in cells:
    p = pair(c)
    print(f"| `{c[1]}` | {Path(c[2]).stem} | {c[3]} | {p.get('state', 'FAILED')} | {p.get('outcome')} | `{p.get('run-dir')}` |")
