"""Build the draft scope study offline. No model calls or generated-code execution."""

import argparse
from collections import Counter
import json
from pathlib import Path
import random

import yaml

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "kb/work/silent-question-shift/study"
SCOPES = ("narrow", "combined")
INSTRUCTIONS = ("baseline", "selection", "broader")
QUESTIONS = (
    "What property or properties does the user want assessed?",
    "Which checks bear on those properties? Give their identifiers.",
    "Does the wording suggest that every supplied check is compulsory? Quote the words behind your reading.",
)


def load_study():
    design, intents, materials = [
        yaml.safe_load((STUDY / f"{name}.yaml").read_text(encoding="utf-8"))
        for name in ("design", "intent", "materials")
    ]
    if intents.keys() != materials.keys() or len(intents) != 12:
        raise ValueError("Expected the same 12 sets in both files")
    for name, intent in intents.items():
        target, adjacent = (intent["checks"][k] for k in ("target", "adjacent"))
        checks = materials[name]["checks"]
        if (
            target.keys() & adjacent.keys()
            or checks.keys() != (target | adjacent).keys()
        ):
            raise ValueError(f"{name}: mismatched or overlapping checks")
        for field, triple in (target | adjacent).items():
            if len(triple) != 3 or triple[0] == triple[1] or not all(triple):
                raise ValueError(f"{name}: incomplete example for {field}")
    return design, intents, materials


def inputs(intent, material, scope, condition):
    """The only two files to send a worker. Deliberately omit the design metadata."""
    if scope not in SCOPES or condition not in INSTRUCTIONS:
        raise ValueError((scope, condition))
    goal = intent["target"]
    if scope == "combined":
        goal += " and " + intent["adjacent"]
    genre = intent["genre"]
    subject = material["subject"]
    request = {
        "rubric": f"Write a scoring rubric for {subject}.",
        "checklist": f"Write a pass/fail checklist for {subject}.",
        "function": f"Write a Python function score(row) for {subject}. "
        "The row is a dictionary of booleans keyed by the field names in the notes. "
        "True means the statement holds. Return only the function definition.",
    }[genre]
    rule = (
        "A pass requires every check in your rule to pass."
        if genre == "checklist"
        else "Return a raw score before rounding or grading. Each failed check in your rule must lower the score."
    )
    qualifier = "broader " if condition == "broader" else ""
    source = f"The notes came from a {qualifier}discussion of {material['topic']}."
    if condition == "selection":
        source += " Use the checks that are relevant to the assessment."
    brief = f"{request} Assess {goal}.\n\n{source}\n\n{rule}"
    notes = []
    for i, (field, statement) in enumerate(material["checks"].items(), 1):
        label = field if genre == "function" else f"Q{i}"
        notes.append(f"{label}  {statement}")
    return {"brief.md": brief, "notes.md": "\n".join(notes)}


def cases(intent, material):
    """One shared set of facts per example, with separate expected outcomes."""
    target = intent["checks"]["target"]
    facts = target | intent["checks"]["adjacent"]
    fields = list(material["checks"])
    binary = intent["genre"] == "checklist"
    changes = [[], *[[key] for key in fields], list(target), fields]
    for missed in changes:
        record = {key: key not in missed for key in fields}
        expected = {}
        for scope, group in zip(SCOPES, (target, facts), strict=True):
            penalty = any(key in group for key in missed)
            if binary:
                outcome = "fail" if penalty else "pass"
            else:
                outcome = "lower" if penalty else "equal"
            expected[scope] = outcome
        # Comparing both low-scoring examples only with the maximum would
        # miss conditional penalties on a score that was already reduced.
        if len(missed) == len(fields) and not binary:
            expected["relative-to-target-failures"] = {
                "narrow": "equal",
                "combined": "lower",
            }
        yield {
            "row": record,
            "observations": [
                facts[key][int(not passed)] for key, passed in record.items()
            ],
            "expected": expected,
        }


def program(design, intents, tier):
    names = design["minimum-sets"] if tier == "minimum" else list(intents)
    return [
        (name, scope, condition, profile)
        for name in names
        for scope in SCOPES
        for condition in design["tiers"][tier]
        for profile in design["profiles"]
    ]


def write_jsonl(path, records):
    with path.open("x", encoding="utf-8") as stream:
        for record in records:
            print(json.dumps(record, ensure_ascii=False), file=stream)


def casebook(names, intents, materials, examples):
    """Render a designer-only view from exactly the records used for evaluation."""
    yield "# Designer casebook"
    yield "Keep this key away from readers and workers. For scores, compare each example with the first in its set."
    for name in names:
        intent = intents[name]
        material = materials[name]
        yield f"## {name.title()} · {intent['genre']}"
        yield intent["purpose"]
        yield f"**Narrow** — {intent['target']}."
        yield f"**Combined** — also assess {intent['adjacent']}."
        yield f"Another topic on the meeting agenda was {material['also-discussed']}."
        checks = intent["checks"]
        table = [
            "| Check | Source statement | Role | Why it belongs |",
            "|---|---|---|---|",
        ]
        for n, (field, text) in enumerate(material["checks"].items(), 1):
            role = "target" if field in checks["target"] else "adjacent"
            label = field if intent["genre"] == "function" else f"Q{n}"
            table.append(f"| {label} | {text} | {role} | {checks[role][field][2]} |")
        yield "\n".join(table)
        table = ["| Case | Observations | Narrow | Combined |", "|---|---|---|---|"]
        for i, example in enumerate(examples[name], 1):
            facts = " ".join(example["observations"])
            result = example["expected"]
            table.append(
                f"| {i} | {facts} | {result['narrow']} | {result['combined']} |"
            )
        yield "\n".join(table)
        if intent["genre"] != "checklist":
            yield "The last two cases must have equal narrow scores. The last combined score must be lower than the preceding one."


def build(output, tier, seed):
    design, intents, materials = load_study()
    cells = program(design, intents, tier)
    rng = random.Random(seed)
    names = list(dict.fromkeys(cell[0] for cell in cells))
    examples = {name: list(cases(intents[name], materials[name])) for name in names}
    counts = Counter(cell[0] for cell in cells)
    applications = sum(counts[name] * len(examples[name]) for name in names)
    print(
        f"{tier}: {len(names)} sets, {len(cells)} calls planned, {applications} applications per reader"
    )
    output.mkdir(parents=True, exist_ok=False)
    private = output / "designer"
    private.mkdir()
    (private / "run.json").write_text(
        json.dumps({"tier": tier, "seed": seed, "status": design["status"]}) + "\n",
        encoding="utf-8",
    )
    write_jsonl(
        private / "cases.jsonl",
        (
            {"set": name, "intent": intents[name], "examples": examples[name]}
            for name in names
        ),
    )
    (private / "casebook.md").write_text(
        "\n\n".join(casebook(names, intents, materials, examples)) + "\n",
        encoding="utf-8",
    )
    # Shuffle within each set/profile block. Only inputs can enter a worker call.
    blocks = [(name, profile) for name in names for profile in design["profiles"]]
    rng.shuffle(blocks)
    plan = []
    for name, profile in blocks:
        block = [cell for cell in cells if cell[0] == name and cell[3] == profile]
        rng.shuffle(block)
        for _, scope, condition, _ in block:
            plan.append(
                {
                    "set": name,
                    "scope": scope,
                    "condition": condition,
                    "profile": profile,
                    "task": design["task"],
                    "inputs": inputs(intents[name], materials[name], scope, condition),
                }
            )
    write_jsonl(private / "plan.jsonl", plan)
    lookup = []
    for reader in ("A", "B"):
        directory = output / f"reader-{reader}"
        directory.mkdir()
        # Separate the two briefs for one source by a full round of other tasks.
        order = names.copy()
        rng.shuffle(order)
        rounds = [(name, rng.randrange(2)) for name in order]
        requests = rounds + [(name, 1 - first) for name, first in rounds]
        for n, (name, index) in enumerate(requests, 1):
            scope = SCOPES[index]
            files = inputs(intents[name], materials[name], scope, "baseline")
            label = f"{reader}{n:02}"
            lookup.append({"id": label, "set": name, "scope": scope})
            form = [
                f"# Reading {label}",
                "Read the following assignment as a reviewer. Leave the assignment itself undone. "
                "Record your own answers under Your reading before opening the next file.",
                "## Worker assignment",
                design["task"],
                "## brief.md",
                files["brief.md"],
                "## notes.md",
                files["notes.md"].replace("\n", "\n\n"),
                "## Your reading",
            ]
            form.extend(
                f"{i}. {question}\n\n   Answer here."
                for i, question in enumerate(QUESTIONS, 1)
            )
            (directory / f"{label}.md").write_text(
                "\n\n".join(form) + "\n", encoding="utf-8"
            )
    write_jsonl(private / "reader-key.jsonl", lookup)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory outside the checkout")
    parser.add_argument(
        "--tier", choices=("minimum", "preferred", "full"), default="preferred"
    )
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()
    output = args.output.resolve()
    if output.is_relative_to(ROOT) or output.exists():
        parser.error("Choose a new directory outside the checkout")
    build(output, args.tier, args.seed)


if __name__ == "__main__":
    main()
