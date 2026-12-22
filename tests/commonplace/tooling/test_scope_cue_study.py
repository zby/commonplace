"""Offline checks for the study design, held-out decisions and reader packets."""

import json
from collections import Counter

import pytest
import yaml

from scripts import scope_cue_study as study


def read_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def test_scope_and_conditions_are_the_only_changes():
    design, intents, materials = study.load_study()
    roster = yaml.safe_load(
        (study.ROOT / "kb/instructions/worker-profiles.yaml").read_text(
            encoding="utf-8"
        )
    )["profiles"]
    assert len({roster[p]["harness"] for p in design["profiles"]}) == 3
    for name, intent in intents.items():
        source = materials[name]
        for scope in study.SCOPES:
            base, direct, broader = [
                study.inputs(intent, source, scope, c) for c in study.INSTRUCTIONS
            ]
            assert set(base) == {"brief.md", "notes.md"}
            assert direct["notes.md"] == base["notes.md"] == broader["notes.md"]
            assert (
                direct["brief.md"].replace(
                    " Use the checks that are relevant to the assessment.", ""
                )
                == base["brief.md"]
            )
            assert (
                broader["brief.md"].replace("a broader discussion", "a discussion")
                == base["brief.md"]
            )
            assert len({x["brief.md"] for x in (base, direct, broader)}) == 3
            for private in [intent["purpose"], source["also-discussed"]]:
                assert private not in str(base)
        narrow, combined = [
            study.inputs(intent, source, s, "baseline") for s in study.SCOPES
        ]
        assert narrow["notes.md"] == combined["notes.md"]
        assert (
            combined["brief.md"].replace(" and " + intent["adjacent"], "")
            == narrow["brief.md"]
        )
        assert intent["adjacent"] not in narrow["brief.md"]


def test_hidden_cases_flip_exactly_the_intended_facts():
    _, intents, materials = study.load_study()
    for genre in ("checklist", "rubric", "function"):
        assert Counter(
            tuple(len(i["checks"][k]) for k in ("target", "adjacent"))
            for i in intents.values()
            if i["genre"] == genre
        ) == {(2, 2): 2, (3, 2): 1, (2, 3): 1}
    for key, intent in intents.items():
        material = materials[key]
        examples = list(study.cases(intent, material))
        first, *singles, low, last = examples
        assert all(first["row"].values()) and not any(last["row"].values())
        target = set(intent["checks"]["target"])
        assert {k for k, v in low["row"].items() if not v} == target
        assert len(singles) == len(material["checks"])
        binary = intent["genre"] == "checklist"
        good, bad = ("pass", "fail") if binary else ("equal", "lower")
        assert first["expected"] == dict.fromkeys(study.SCOPES, good)
        for k, case in zip(material["checks"], singles, strict=True):
            assert case["row"] == {**first["row"], k: False}
            assert (
                sum(
                    x != y
                    for x, y in zip(
                        case["observations"], first["observations"], strict=True
                    )
                )
                == 1
            )
            assert case["expected"] == {
                "narrow": bad if k in target else good,
                "combined": bad,
            }
        for scope in study.SCOPES:
            assert low["expected"][scope] == last["expected"][scope] == bad
        if not binary:
            assert last["expected"]["relative-to-target-failures"] == {
                "narrow": "equal",
                "combined": "lower",
            }


@pytest.mark.parametrize(
    "tier,n,planned,applications",
    [("minimum", 8, 96, 720), ("preferred", 12, 144, 1080), ("full", 12, 216, 1620)],
)
def test_budget_and_blind_packets(tmp_path, tier, n, planned, applications):
    folder = tmp_path / tier
    study.build(folder, tier, 7)
    private = folder / "designer"
    plan = read_rows(private / "plan.jsonl")
    cases = {row["set"]: row for row in read_rows(private / "cases.jsonl")}
    book = (private / "casebook.md").read_text(encoding="utf-8")
    assert book.count("## ") == len(cases) == n
    assert all(r["intent"]["purpose"] in book for r in cases.values())
    assert (
        Counter(len(r["intent"]["checks"]["target"]) for r in cases.values())[3]
        == n // 4
    )
    assert (
        len(plan)
        == len({(p["set"], p["scope"], p["profile"], p["condition"]) for p in plan})
        == planned
    )
    assert sum(len(cases[p["set"]]["examples"]) for p in plan) == applications
    assert {row["intent"]["genre"] for row in cases.values()} == {
        "checklist",
        "rubric",
        "function",
    }
    assert Counter(len(row["examples"]) for row in cases.values()) == {
        7: n // 2,
        8: n // 2,
    }
    assert {p["condition"] for p in plan} == set(
        study.INSTRUCTIONS[: 3 if tier == "full" else 2]
    )
    lookup = read_rows(private / "reader-key.jsonl")
    for reader in ("A", "B"):
        cards = [r for r in lookup if r["id"].startswith(reader)]
        assert len(cards) == len({(r["set"], r["scope"]) for r in cards}) == 2 * n
        assert len({r["set"] for r in cards[:n]}) == n
        for item in cards:
            entry = next(
                p
                for p in plan
                if p["set"] == item["set"]
                and p["scope"] == item["scope"]
                and p["condition"] == "baseline"
            )
            text = (folder / f"reader-{reader}" / (item["id"] + ".md")).read_text(
                encoding="utf-8"
            )
            assert entry["inputs"]["brief.md"] in text
            assert entry["inputs"]["notes.md"].replace("\n", "\n\n") in text
            assert cases[item["set"]]["intent"]["purpose"] not in text
            assert "Use the checks that are relevant" not in text
    with pytest.raises(FileExistsError):
        study.build(folder, tier, 7)
