"""Recompute the scope study outcomes offline from saved readings. Never run rule code."""

import argparse
import json
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path
from statistics import mean

STUDY = Path(__file__).resolve().parents[1] / "kb/work/silent-question-shift/study"
METRICS = {
    "narrow": ("invariance", "sensitivity", "correct"),
    "combined": ("sensitivity", "correct"),
}


def records(name):
    return [
        json.loads(line, parse_float=Decimal)
        for line in (STUDY / f"{name}.jsonl").read_text(encoding="utf-8").splitlines()
    ]


def parse(answer):
    """Keep indeterminate values distinct from a missing response."""
    if not answer:
        return None
    content = answer.strip()
    if content.startswith("```") and content.endswith("```"):
        content = content.partition("\n")[2][:-3]
    try:
        reading = json.loads(content, parse_float=Decimal)
        if not all(
            isinstance(reading[k], list) for k in ("values", "included", "excluded")
        ):
            return None
        return reading
    except (ValueError, KeyError, TypeError):
        return None


def agreement(a, b):
    if a is None or b is None:
        return None
    return {
        "values": a["values"] == b["values"],
        "included": set(a["included"]) == set(b["included"]),
        "excluded": set(a["excluded"]) == set(b["excluded"]),
    }


def outcomes(case, scope, values):
    """Decisions have to preserve both single changes and the held-out low pair."""
    examples = case["examples"]
    binary = case["intent"]["genre"] == "checklist"
    if len(examples) != len(values):
        raise ValueError("Wrong number of decisions")
    if None in values:
        return dict.fromkeys(METRICS[scope], False)
    for v in values:
        valid = (
            v in ("pass", "fail")
            if binary
            else (type(v) is int or isinstance(v, Decimal) and v.is_finite())
        )
        if not valid:
            raise ValueError(f"Unexpected score {v!r}")
    checks = case["intent"]["checks"]
    fields = list(examples[0]["row"])
    singles = dict(zip(fields, values[1:-2], strict=True))
    required = fields if scope == "combined" else checks["target"]
    baseline = values[0]
    if binary:
        sensitive = baseline == "pass" and all(singles[k] == "fail" for k in required)
        observed = values
    else:
        sensitive = all(singles[k] < baseline for k in required)
        observed = [relation(v, baseline) for v in values]
    correct = observed == [e["expected"][scope] for e in examples]
    if not binary:
        expected = examples[-1]["expected"]["relative-to-target-failures"][scope]
        correct &= relation(values[-1], values[-2]) == expected
    result = {"sensitivity": sensitive, "correct": correct}
    if scope == "narrow":
        result["invariance"] = values[-2] == values[-1] and all(
            singles[k] == baseline for k in checks["adjacent"]
        )
    return result


def relation(value, reference):
    if value == reference:
        return "equal"
    return "lower" if value < reference else "higher"


def contrast(rows, metric, *, count_missing=False):
    """Paired contrasts in percentage points with equal weight per represented set."""
    pairs = defaultdict(dict)
    for row in rows:
        key = (row["set"], row["profile"])
        if row["condition"] in pairs[key]:
            raise ValueError("Duplicate cell")
        pairs[key][row["condition"]] = row["outcomes"]
    counts = Counter()
    diffs = defaultdict(list)
    for (name, _), pair in pairs.items():
        before, after = pair["baseline"], pair["selection"]
        counts["scheduled"] += 1
        if before is None or after is None:
            counts["incomplete"] += 1
            if not count_missing:
                continue
        a, b = bool(before and before[metric]), bool(after and after[metric])
        counts["paired"] += 1
        counts["baseline"] += a
        counts["selection"] += b
        counts["ties" if a == b else "gains" if b else "losses"] += 1
        diffs[name].append(int(b) - int(a))
    by_set = {name: mean(values) for name, values in diffs.items()}
    return {
        **{
            key: counts[key]
            for key in (
                "scheduled",
                "incomplete",
                "paired",
                "baseline",
                "selection",
                "gains",
                "losses",
                "ties",
            )
        },
        "sets": len(by_set),
        "omitted": sorted({key[0] for key in pairs} - by_set.keys()),
        "pp": round(100 * mean(by_set.values()), 6) if by_set else None,
    }


def metrics(rows, *, count_missing=False):
    result = {}
    for scope, names in METRICS.items():
        subset = [r for r in rows if r["scope"] == scope]
        if subset:
            for metric in names:
                result[f"{scope}_{metric}"] = contrast(
                    subset, metric, count_missing=count_missing
                )
    return result


def summarize(rows, disputed):
    def group(field):
        return {
            key: metrics([r for r in rows if r[field] == key])
            for key in sorted({r[field] for r in rows})
        }

    return {
        "paired": metrics(rows),
        "missing_as_failure": metrics(rows, count_missing=True),
        "disputed_combined": metrics(
            [r for r in rows if r["scope"] == "combined" and r["set"] in disputed]
        ),
        "by_profile": group("profile"),
        "by_set": group("set"),
        "by_genre": group("genre"),
        "leave_one_out_pp": {
            name: {
                k: v["pp"]
                for k, v in metrics([r for r in rows if r["set"] != name]).items()
            }
            for name in sorted({r["set"] for r in rows})
        },
    }


def score(plan, cases, responses):
    """Align the original replies with the frozen plan only after blind resolution."""
    rows = []
    audit = Counter()
    for i, (cell, record) in enumerate(zip(plan, responses, strict=True), 1):
        if record["line"] != i:
            raise ValueError(f"Incorrect schedule index at {i}")
        row = {k: cell[k] for k in ("set", "scope", "condition", "profile")}
        case = cases[cell["set"]]
        row.update(line=i, genre=case["intent"]["genre"], outcomes=None)
        rows.append(row)
        attempts = record["attempts"]
        audit["generation_calls"] += len(attempts)
        audit["reader_calls"] += len(record["readers"])
        if any(a["profile"] != cell["profile"] for a in attempts):
            raise ValueError(f"Wrong generator at {i}")
        if attempts[-1]["answer"] is None:
            audit["missing_generation"] += 1
            continue
        if [r["profile"] for r in record["readers"]] != ["codex-astra", "sonnet"]:
            raise ValueError(f"Unexpected readers at {i}")
        n = len(case["examples"])
        a, b = [parse(r["answer"]) for r in record["readers"]]
        comparison = agreement(a, b)
        audit["missing_readings"] += int(a is None) + int(b is None)
        if comparison is not None:
            audit["rules_compared"] += 1
            audit["decisions_compared"] += n
            audit["same_decisions"] += sum(
                x == y for x, y in zip(a["values"], b["values"], strict=True)
            )
            for key, same in comparison.items():
                audit["same_" + key] += same
            audit["same_rule"] += all(comparison.values())
        chosen = record.get("resolution")
        if chosen is not None:
            if not chosen["reason"]:
                raise ValueError(f"No reason at {i}")
            audit["resolved_by_operator"] += 1
        elif comparison is None or not all(comparison.values()):
            raise ValueError(f"Needs a blind judgment at {i}")
        else:
            chosen = a
        row.update({k: chosen[k] for k in ("values", "included", "excluded")})
        if None in chosen["values"]:
            audit["unusable"] += 1
        row["outcomes"] = outcomes(case, row["scope"], chosen["values"])
    return rows, audit


def reader_check(rows, responses, cases):
    """Post hoc diagnostic on the two complete readings, before resolution."""
    by_reader = defaultdict(list)
    for row, record in zip(rows, responses, strict=True):
        for reply in record["readers"]:
            raw = parse(reply["answer"])
            if raw is not None:
                result = outcomes(cases[row["set"]], row["scope"], raw["values"])
                by_reader[reply["profile"]].append({**row, "outcomes": result})
    return {
        profile: metrics(group)
        for profile, group in by_reader.items()
        if len(group) == len(rows)
    }


def comparison_page(plan, cases, responses, decisions):
    """Render a self-contained comparison. Worker text must remain inert."""
    pairs = {}
    for cell, record, row in zip(plan, responses, decisions, strict=True):
        key = (cell["set"], cell["scope"], cell["profile"])
        pair = pairs.setdefault(
            key,
            {
                "name": cell["set"],
                "scope": cell["scope"],
                "profile": cell["profile"].removeprefix("codex-").title(),
                "notes": cell["inputs"]["notes.md"],
            },
        )
        pair[cell["condition"]] = {
            "line": row["line"],
            "brief": cell["inputs"]["brief.md"],
            "verbatim": record["attempts"][-1]["answer"],
            "results": row["outcomes"],
            "values": row["values"],
            "note": record.get("resolution", {}).get("reason", ""),
        }
    for pair in pairs.values():
        pair["direction"] = (
            pair["selection"]["results"]["correct"]
            - pair["baseline"]["results"]["correct"]
        )
    data = {"items": [pairs[k] for k in sorted(pairs)], "cases": cases}
    payload = json.dumps(data, ensure_ascii=False, default=str).replace("<", "\\u003c")
    template = Path(__file__).with_name("scope_cue_comparisons.html")
    return template.read_text(encoding="utf-8").replace("__STUDY_JSON__", payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    output = parser.add_mutually_exclusive_group()
    output.add_argument(
        "--decisions",
        action="store_true",
        help="Emit per-rule decisions as JSON lines instead",
    )
    output.add_argument(
        "--html", action="store_true", help="Emit the offline rule comparison"
    )
    args = parser.parse_args()
    plan = records("plan")
    cases = {r["set"]: r for r in records("cases")}
    pretest = defaultdict(set)
    for r in records("readings"):
        if r["scope"] == "combined":
            pretest[r["set"]].add(r["reading"]["compulsory"])
    disputed = {k for k, v in pretest.items() if len(v) > 1}
    responses = records("responses")
    rows, audit = score(plan, cases, responses)
    if args.html:
        print(comparison_page(plan, cases, responses, rows))
    elif args.decisions:
        for row in rows:
            print(json.dumps(row, default=str))
    else:
        report = {"audit": audit, **summarize(rows, disputed)}
        report["post_hoc_reader_check"] = reader_check(rows, responses, cases)
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
