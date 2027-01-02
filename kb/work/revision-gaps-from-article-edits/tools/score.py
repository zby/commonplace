#!/usr/bin/env python3
"""Mask replies and build scorer briefs, or tabulate finished scores. Launches nothing.

mask   Shuffle each case's replies under opaque names. Writes RUN/mask-map.json,
       RUN/masked/ and RUN/scoring/briefs/. Then launch the scorers with
       `launch.py RUN/scoring --profile opus`.
table  Read RUN/scoring/state.json, unmask and print Markdown tables.
"""
import argparse
import json
import random
import re
from collections import defaultdict
from pathlib import Path

from common import TEMPLATES, answered, key_rows, state, unfenced

MARK = {"hit": "H", "partial": "p", "miss": "-"}


def mask(a):
    if (a.run / "mask-map.json").exists():
        raise SystemExit("already masked; use a new run directory rather than reshuffle")
    replies = {c: v[-1]["answer"] for c, v in state(a.run).items() if answered(v[-1])}
    missing = [c for c, v in state(a.run).items() if not answered(v[-1])]
    if missing:
        raise SystemExit(f"not answered, finish these first: {' '.join(missing)}")
    key, rng, names = key_rows(a.key), random.Random(a.seed), {}
    absent = {c.split("-")[0] for c in replies} - set(key)
    if absent:
        raise SystemExit(f"no key row for {' '.join(sorted(absent))}")
    (a.run / "scoring/briefs").mkdir(parents=True, exist_ok=True)
    for case, row in key.items():
        cells = sorted(c for c in replies if c.startswith(case + "-"))
        if not cells:
            continue
        for other in key:
            if other != case and re.search(rf"\b{other}\b", row):
                print(f"warning: key row {case} mentions case {other}; the scorer sees only its own row")
        rng.shuffle(cells)
        names[case] = {f"r{i:02d}": c for i, c in enumerate(cells, 1)}
        (a.run / "masked" / case).mkdir(parents=True, exist_ok=True)
        blocks = []
        for r, c in names[case].items():
            (a.run / "masked" / case / f"{r}.md").write_text(replies[c])
            blocks.append(f'<reply id="{r}">\n{replies[c].strip()}\n</reply>')
        target = re.sub(r"^(Core|Context|Earlier|Preference): ", "", row)
        if row.startswith("Control:"):
            target = "This version has no target. Score target as “miss” for every reply."
        article = unfenced(a.cases / case / "after.md")
        (a.run / "scoring/briefs" / f"{case}-score.md").write_text("\n\n".join(
            [a.instruction.read_text().strip(), f"<target>\n{target}\n</target>",
             f"<article>\n{article}\n</article>", *blocks]) + "\n")
    (a.run / "mask-map.json").write_text(json.dumps(names, indent=1) + "\n")
    print(f"{len(names)} scorer briefs in {a.run / 'scoring/briefs'}")


def load(run):
    """Return {scorer profile: {cell: score}}."""
    names, out = json.loads((run / "mask-map.json").read_text()), defaultdict(dict)
    for cell, attempts in state(run / "scoring").items():
        if not answered(attempts[-1]):
            print(f"no score from {cell}")
            continue
        case, text = cell.split("-")[0], attempts[-1]["answer"]
        rows = json.loads(text[text.index("["):text.rindex("]") + 1])
        if {x["reply"] for x in rows} != set(names[case]):
            raise SystemExit(f"{cell}: replies scored do not match the replies sent")
        for x in rows:
            if x["valid"] + x["spurious"] + (x["target"] != "miss") != x["findings"]:
                print(f"counts do not add up: {cell} {x['reply']}")
            out[attempts[-1]["profile"]][names[case][x["reply"]]] = x
    return out


def table(a):
    scores = load(a.run)
    if not scores:
        raise SystemExit("no scores")
    for scorer, cells in scores.items():
        groups, arms = defaultdict(list), defaultdict(list)
        for cell in sorted(cells):
            case, arm, rest = cell.split("-", 2)
            groups[case, arm, rest.rsplit("-", 1)[0]].append(cells[cell])
            arms[arm, rest.rsplit("-", 1)[0]].append(cells[cell])
        print(f"\n## Scored by {scorer}\n\nH hit, p partial, - miss, one mark per run. "
              "Ignore the marks of control arms and control cases.\n")
        cols = sorted(arms)
        print("| Case | " + " | ".join(" ".join(c) for c in cols) + " |\n|---|" + "---|" * len(cols))
        for case in dict.fromkeys(k[0] for k in groups):
            print(f"| {case} | " + " | ".join(
                "".join(MARK[x["target"]] for x in groups.get((case, *c), [])) for c in cols) + " |")
        print("\n| Arm | Replies | Hits | Partials | Findings per reply | Valid | Spurious |\n|---|---:|---:|---:|---:|---:|---:|")
        for c in cols:
            v = arms[c]
            print(f"| {' '.join(c)} | {len(v)} | {sum(x['target'] == 'hit' for x in v)} "
                  f"| {sum(x['target'] == 'partial' for x in v)} | {sum(x['findings'] for x in v) / len(v):.1f} "
                  f"| {sum(x['valid'] for x in v)} | {sum(x['spurious'] for x in v)} |")
    if len(scores) == 2:
        x, y = scores.values()
        both = [c for c in x if c in y and c.split("-")[1] not in ("CP", "CS")]
        print(f"\nScorers agree on the target for {sum(x[c]['target'] == y[c]['target'] for c in both)} "
              f"of {len(both)} replies scored twice, control arms excluded.")
    print("\n## Every score\n\n| Scorer | Reply | Target | Rank | Findings | Valid | Spurious | Note |\n|---|---|---|---|---:|---:|---:|---|")
    for scorer, cells in scores.items():
        for c in sorted(cells):
            s = cells[c]
            print(f"| {scorer} | {c} | {s['target']} | {s['rank'] or '–'} | {s['findings']} | {s['valid']} "
                  f"| {s['spurious']} | {s['note'].replace('|', '/')} |")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(required=True)
m = sub.add_parser("mask")
m.add_argument("run", type=Path)
m.add_argument("cases", type=Path)
m.add_argument("key", type=Path, help="key table, outside the repository")
m.add_argument("--seed", type=int, default=0)
m.add_argument("--instruction", type=Path, default=TEMPLATES / "scorer.txt")
m.set_defaults(go=mask)
t = sub.add_parser("table")
t.add_argument("run", type=Path)
t.set_defaults(go=table)
if __name__ == "__main__":
    args = ap.parse_args()
    args.go(args)
