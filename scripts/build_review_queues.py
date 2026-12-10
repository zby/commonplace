"""Sort fresh collection and claim-strength findings into repair queues.

Reads stored results via `commonplace-review status` (no workers) and
writes one TSV per nonempty queue under
`kb/workflow-state/data/current/review-queues/<collection>/<date>-<sha>/`.

A queue groups findings that one repair brief can handle. Each warn or fail
finding goes to exactly one queue. Claim-strength findings are identified by
the gate; collection findings use the original prose-based triage. The heavy
threshold counts both criteria; relocation findings keep their own queue.

Usage: python3 scripts/build_review_queues.py [--collection theory] [--heavy 5]
"""

from __future__ import annotations

import argparse
import csv
import datetime
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "kb" / "workflow-state" / "data" / "current"

# Order matters: the first match wins.
RULES: list[tuple[str, str]] = [
    ("relocate", r"placement test fails"),
    ("source-grounding", (
        r"source.grounding|footer-only|only in the footer|cited in the body|tracked ingest|unquoted|`## Quotes`"
        r"|## Sources|raw (external |GitHub )?URL")),
    ("local-material", (
        r"formulation constraint|scope the choices|named (system )?choice|composab|second cluster|closed"
        r"|objection")),
    ("claim-level", r"claim.modality|modality|qualifiers? in the title|explanatory.reach"),
    ("link-relations", (
        r"corroborat|abstracted-from|derived-from|operationalized|lineage|\blabel|context phrase|reader need"
        r"|`?(grounds|extends|exemplifies|contrasts|see-also|enables|evidenced?-by|defines|refutes)`?\b"
        r"|outbound|inline links?|connective|linked note")),
    ("frontmatter", r"title-as-claim|\btrait|\bdescription\b|\btitle\b|frontmatter"),
    ("local-material", (
        r"belongs (in|under)|kb/reference|kb/instructions|kb/work|Commonplace|procedure|to-?do"
        r"|maintenance instruction|vocabulary")),
    ("claim-level", (
        r"explanatory.reach|mechanism|theory.independen|boundar|modalit|statistical|universal|existential"
        r"|qualifier|hypothes|conjectur|refut")),
]


def queue_for(level: str, reason: str) -> str:
    if level == "fail":
        return "relocate"
    for queue, pattern in RULES:
        if re.search(pattern, reason, re.IGNORECASE):
            return queue
    return "unsorted"


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--collection", default="theory")
    parser.add_argument("--heavy", type=int, default=5, help="warn or fail findings that make a note heavy")
    args = parser.parse_args()

    collection = Path("kb") / args.collection
    claim_gate = "frontmatter/claim-strength"
    criteria = {(collection / "COLLECTION.md").as_posix(): "collection",
                f"kb/instructions/review-gates/{claim_gate}.md": "claim-strength"}
    status = subprocess.run(["commonplace-review", "status", "--fresh", "--json"], cwd=ROOT,
                            stdout=subprocess.PIPE, text=True, check=True)
    findings: dict[str, list[tuple[int, str, str, str, str]]] = defaultdict(list)
    outcomes: dict[str, Counter[str]] = {name: Counter() for name in criteria.values()}
    for pair in json.loads(status.stdout)["pairs"]:
        source = criteria.get(pair["criterion"])
        if source is None or not Path(pair["note"]).is_relative_to(collection):
            continue
        path = ROOT / pair["result"]
        front = yaml.safe_load(path.read_text().split("---", 2)[1])
        outcomes[source][front["outcome"]] += 1
        for index, finding in enumerate(front.get("findings") or []):
            if finding["level"] == "info":
                continue
            reason = " ".join(finding["reason"].split())
            kind = "claim-strength" if source == "claim-strength" else queue_for(finding["level"], reason)
            findings[front["note"]].append((index, finding["level"], kind, pair["result"], reason))

    sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                         check=True).stdout.strip()
    today = datetime.datetime.now(datetime.UTC).date().isoformat()
    out = STATE / "review-queues" / args.collection / f"{today}-{sha}"
    out.mkdir(parents=True, exist_ok=True)

    rows: dict[str, list[list[str]]] = defaultdict(list)
    for note, items in sorted(findings.items()):
        heavy = len(items) >= args.heavy
        for index, level, queue, result, reason in items:
            target = "heavy" if heavy and queue != "relocate" else queue
            rows[target].append([note, str(len(items)), str(index), level, queue, result, reason])
    for queue, lines in rows.items():
        if queue == "heavy":
            lines.sort(key=lambda line: (-int(line[1]), line[0], int(line[2])))
        with (out / f"{queue}.tsv").open("w", newline="") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerow(["note", "note-findings", "finding-index", "level", "kind", "result", "reason"])
            writer.writerows(lines)

    # The date and HEAD can stay fixed while stored results change.
    for name in {name for name, _ in RULES} | {"heavy", "unsorted", "claim-strength"}:
        if name not in rows:
            (out / f"{name}.tsv").unlink(missing_ok=True)

    summary = [
        (f"Review queues for kb/{args.collection}, built {today} at {sha} by "
         "scripts/build_review_queues.py."),
        "",
        "Input: fresh stored results only. Missing, stale and orphaned results are not repairs or passes.",
        *(f"{source}: {sum(counts.values())} fresh ({', '.join(f'{n} {k}' for k, n in sorted(counts.items()))})."
          for source, counts in outcomes.items()),
        "One row per warn or fail finding; `finding-index` is its position in the result's `findings` list.",
        "Claim-strength findings use kind claim-strength; collection kinds use approximate prose matching.",
        (f"At {args.heavy} warn or fail findings across both criteria, a note goes to heavy.tsv, "
         "except findings of kind relocate, which stay in relocate.tsv."),
        "A queue goes stale when its notes or the contract change; rebuild instead of editing these files.",
        "",
        "queue\tnotes\tfindings",
    ]
    summary += [f"{queue}\t{len({line[0] for line in lines})}\t{len(lines)}"
                for queue, lines in sorted(rows.items(), key=lambda item: -len(item[1]))]
    (out / "README.md").write_text("\n".join(summary) + "\n")
    print("\n".join(summary))
    print(out.relative_to(ROOT))


if __name__ == "__main__":
    main()
