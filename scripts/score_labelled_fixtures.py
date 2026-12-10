"""Score review runs against the labelled fixtures in tests/review-gates/labels/.

    uv run python scripts/score_labelled_fixtures.py RUN_DIR [RUN_DIR ...]

A labelled fixture is a frozen note plus the defects a human marked in it; each
defect names the gates expected to flag it. For every review in a run this
prints, per defect assigned to the reviewed gate, whether some finding quoted
it, and lists findings that match no label. It launches nothing and judges
nothing: an unlabelled finding is either a real catch or a false alarm, and a
person decides which. See tests/review-gates/README.md.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LABELS = ROOT / "tests" / "review-gates" / "labels"
MIN_SHARED = 15  # shortest normalized quote that may match by containment


def normalize(text: str) -> str:
    """Lowercase, drop markdown emphasis and code marks, unify quotes and dashes, collapse whitespace."""
    text = unicodedata.normalize("NFKC", text).lower()
    text = text.translate(str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-"}))
    text = re.sub(r"[*_`]", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # a link keeps its text only
    return re.sub(r"\s+", " ", text).strip()


def overlaps(label: str, quote: str) -> bool:
    """One normalized quote contains the other, and the contained one is long enough to be specific."""
    a, b = normalize(label), normalize(quote)
    short, long = sorted((a, b), key=len)
    return len(short) >= MIN_SHARED and short in long


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    return yaml.safe_load(text[4:text.index("\n---", 4)]) or {}


def load_labels() -> dict[str, dict]:
    """Label files keyed by every path that holds the labelled snapshot."""
    by_note: dict[str, dict] = {}
    for path in sorted(LABELS.glob("*.yaml")):
        labels = yaml.safe_load(path.read_text(encoding="utf-8"))
        for note in [labels["note"], *labels.get("aliases", [])]:
            by_note[note] = labels
    return by_note


def gate_of(criterion: str) -> str:
    """The gate id a review ran: a catalog id as given, or the `gate_id` a draft criterion file declares."""
    path = ROOT / criterion
    if path.suffix == ".md" and path.is_file():
        return frontmatter(path).get("gate_id", criterion)
    return criterion.removeprefix("kb/instructions/review-gates/").removesuffix(".md")


def score(review: dict, labels: dict, gate: str) -> dict:
    findings = [f for f in review.get("findings") or [] if f.get("level") in {"warn", "fail"}]
    quotes = [(i, q) for i, f in enumerate(findings) for q in f.get("quotes") or []]
    matched: set[int] = set()

    def hit(label_quotes: list[str]) -> bool:
        found = {i for i, q in quotes if any(overlaps(label, q) for label in label_quotes)}
        matched.update(found)
        return bool(found)

    expected, other, false_alarms = {}, [], []
    for defect in labels.get("defects", []):
        flagged = hit(defect["quotes"])
        if gate in defect.get("gates", []):
            expected[defect["id"]] = flagged
        elif flagged:
            other.append(defect["id"])
    false_alarms.extend(clean["id"] for clean in labels.get("clean", [])
                        if gate in clean.get("gates", [gate]) and hit(clean["quotes"]))
    unlabelled = [f for i, f in enumerate(findings) if i not in matched]
    return {"outcome": review.get("outcome"), "expected": expected, "other": other,
            "false-alarms": false_alarms, "unlabelled": unlabelled}


def main() -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("runs", nargs="+", type=Path, help="review run directories")
    parser.add_argument("--gate", help="score against this gate id instead of the one each review ran")
    parser.add_argument("--quiet", action="store_true", help="omit the text of unlabelled findings")
    arguments = parser.parse_args()
    by_note = load_labels()
    status = 0
    for run in arguments.runs:
        reviews = sorted(run.glob("artifact/reviews/*/results/*/review.md"))
        if not reviews:
            print(f"{run}: no review results", file=sys.stderr)
            status = 1
        for path in reviews:
            review = frontmatter(path)
            labels = by_note.get(review.get("note", ""))
            if labels is None:
                print(f"{run.name}  {review.get('note')}: no labels")
                continue
            gate = arguments.gate or gate_of(review["criterion"])
            result = score(review, labels, gate)
            profile = review.get("profile") or {}
            hits = sum(result["expected"].values())
            print(f"{run.name}  {Path(review['note']).stem}  gate={gate}  criterion={review['criterion']}  "
                  f"model={profile.get('launch-model')}  outcome={result['outcome']}")
            print(f"  labelled defects flagged: {hits}/{len(result['expected'])}  "
                  + " ".join(f"{name}{'+' if ok else '-'}" for name, ok in result["expected"].items()))
            if result["other"]:
                print(f"  flagged defects assigned elsewhere or to no gate: {' '.join(result['other'])}")
            if result["false-alarms"]:
                print(f"  FALSE ALARMS on clean passages: {' '.join(result['false-alarms'])}")
            print(f"  unlabelled findings (adjudicate): {len(result['unlabelled'])}")
            if not arguments.quiet:
                for finding in result["unlabelled"]:
                    quote = " | ".join(finding.get("quotes") or [])
                    print(f"    - {quote[:160]!r}: {str(finding.get('reason', ''))[:160]}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
