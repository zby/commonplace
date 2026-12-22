"""Checks on the fixed scope study. No live Workjig calls or generated code."""

import json
from decimal import Decimal

import pytest

from scripts import run_scope_cue_study as run
from scripts import score_scope_cue_study as score


def test_frozen_cards_match_observations_and_omit_design_information():
    cases = {r["set"]: r for r in run.frozen("cases")}
    plan = run.frozen("plan")
    assert len(plan) == 144
    assert len({c["task"] for c in run.frozen("calibration")}) == 1
    for cell in plan:
        case = cases[cell["set"]]
        card = run.card_for(cell, case, "verbatim\n")
        assert set(card) == {"property", "fields", "rule", "examples"}
        assert card["rule"] == "verbatim\n"
        assert card["fields"] == cell["inputs"]["notes.md"].splitlines()
        assert "Assess " + card["property"] + "." in cell["inputs"]["brief.md"]
        assert "relevant to the assessment" not in str(card)
        for example, fact in zip(card["examples"], case["examples"], strict=True):
            assert list(example) == [s.split()[0] for s in card["fields"]]
            if case["intent"]["genre"] == "function":
                assert example == fact["row"]
            else:
                assert list(example.values()) == fact["observations"]


def test_retry_schedule_respects_deliveries_and_global_ceiling(tmp_path, monkeypatch):
    cells = run.frozen("plan")[:10]
    calls = []

    def simulate(jobs, parallel):
        for folder, profile, task, inputs in jobs:
            calls.append(folder.name)
            folder.mkdir()
            line = int(folder.name[1:4])
            assert inputs == cells[line - 1]["inputs"]
            assert profile == cells[line - 1]["profile"]
            assert task == cells[line - 1]["task"]
            # Even an empty file counts as a delivery.
            answer = "" if line == 2 or folder.name.endswith("-2") else None
            (folder / "result.json").write_text(
                json.dumps({"digest": str(line), "answer": answer}),
                encoding="utf-8",
            )

    monkeypatch.setattr(run, "batch", simulate)
    run.generators(tmp_path, cells, 3)
    assert calls == [f"g{i:03}-1" for i in range(1, 11)] + [
        f"g{i:03}-2" for i in (1, 3, 4, 5, 6, 7)
    ]
    cases = {r["set"]: r for r in run.frozen("cases")}
    jobs = list(run.reader_jobs(tmp_path, cells, cases, "read"))
    assert [job[1] for job in jobs] == list(run.READERS) * 7
    assert all(list(job[3]) == ["card.json"] for job in jobs)


def test_scoring_all_intended_rules_and_wrong_scope():
    for case in run.frozen("cases"):
        for scope in ("narrow", "combined"):
            binary = case["intent"]["genre"] == "checklist"
            required = (
                case["intent"]["checks"]["target"]
                if scope == "narrow"
                else case["examples"][0]["row"]
            )
            values = [sum(e["row"][k] for k in required) for e in case["examples"]]
            if binary:
                values = ["pass" if v == len(required) else "fail" for v in values]
            assert all(score.outcomes(case, scope, values).values())
            other = "narrow" if scope == "combined" else "combined"
            assert not score.outcomes(case, other, values)["correct"]
            values[-1] = None
            assert not any(score.outcomes(case, scope, values).values())


def test_interactions_and_aggregation_failures_are_distinct():
    cases = {r["set"]: r for r in run.frozen("cases")}
    # Timing checks are first and last. An extra penalty applies only at the bottom.
    assert score.outcomes(cases["duet"], "narrow", [3, 2, 3, 3, 2, 1, 0]) == {
        "invariance": False,
        "sensitivity": True,
        "correct": False,
    }
    # Every single failure costs a point, but two low scores hit the same floor.
    assert score.outcomes(cases["duet"], "combined", [2, 1, 1, 1, 1, 0, 0]) == {
        "sensitivity": True,
        "correct": False,
    }
    assert score.outcomes(
        cases["rehearsal"], "narrow", ["pass"] * 5 + ["fail"] * 2
    ) == {"invariance": True, "sensitivity": False, "correct": False}


def test_exact_score_comparison_and_field_order():
    a = score.parse('{"values":[0,1.30],"included":["a","b"],"excluded":[]}')
    b = score.parse(
        '```json\n{"values":[0.0,1.3],"included":["b","a"],"excluded":[]}\n```'
    )
    assert all(score.agreement(a, b).values())
    assert score.agreement(a, None) is None
    b["values"][1] = Decimal("1.300000000000000001")
    assert not score.agreement(a, b)["values"]


def test_paired_estimate_weights_sets_equally_and_omits_empty_sets():
    rows = []
    for name, pairs in {
        "x": [(0, 1), (0, None)],
        "y": [(1, 0), (1, 1)],
        "z": [(None, 1)],
    }.items():
        for i, pair in enumerate(pairs):
            for condition, v in zip(("baseline", "selection"), pair, strict=True):
                rows.append(
                    {
                        "set": name,
                        "profile": str(i),
                        "condition": condition,
                        "outcomes": None if v is None else {"correct": bool(v)},
                    }
                )
    primary = score.contrast(rows, "correct")
    assert primary["paired"] == 3 and primary["incomplete"] == 2
    assert primary["pp"] == 25 and primary["omitted"] == ["z"]
    assert primary["gains"] == primary["losses"] == primary["ties"] == 1
    secondary = score.contrast(rows, "correct", count_missing=True)
    assert secondary["paired"] == 5 and secondary["pp"] == pytest.approx(100 / 3)


def test_disagreement_requires_a_recorded_resolution():
    case = next(r for r in run.frozen("cases") if r["set"] == "duet")
    cell = {
        "set": "duet",
        "profile": "codex-luna",
        "condition": "baseline",
        "scope": "narrow",
    }
    raw = {"values": [2, 1, 2, 2, 1, 0, 0], "included": ["Q1", "Q4"], "excluded": []}
    other = {**raw, "values": [2, 1, 2, 2, 1, 0, None]}
    record = {
        "line": 1,
        "attempts": [{"profile": "codex-luna", "answer": "two points"}],
        "readers": [
            {"profile": "codex-astra", "answer": json.dumps(raw)},
            {"profile": "sonnet", "answer": json.dumps(other)},
        ],
    }
    with pytest.raises(ValueError, match="blind judgment"):
        score.score([cell], {"duet": case}, [record])
    record["resolution"] = {**other, "reason": "The rule leaves the last score open."}
    rows, audit = score.score([cell], {"duet": case}, [record])
    assert (audit["same_decisions"], audit["decisions_compared"]) == (6, 7)
    assert audit["same_rule"] == 0 and audit["unusable"] == 1
    assert not any(rows[0]["outcomes"].values())
    record["readers"][0]["answer"] = None
    _, audit = score.score([cell], {"duet": case}, [record])
    assert audit["missing_readings"] == 1 and audit["decisions_compared"] == 0


def test_saved_experiment_reproduces_report_and_inert_comparisons():
    plan = score.records("plan")
    cases = {r["set"]: r for r in score.records("cases")}
    responses = score.records("responses")
    assert len(plan) == len(responses) == 144
    assert [r["line"] for r in responses if len(r["attempts"]) == 2] == [
        64,
        67,
        78,
        112,
    ]
    for r in responses:
        assert len({a["digest"] for a in r["attempts"]}) == 1
        assert all(a["answer"] is None for a in r["attempts"][:-1])
        assert all(
            a["status"] == "delivered" for a in [r["attempts"][-1], *r["readers"]]
        )
    rows, audit = score.score(plan, cases, responses)
    assert (audit["generation_calls"], audit["reader_calls"]) == (148, 288)
    assert audit["rules_compared"] == 144
    assert audit["same_rule"] == 133 and audit["resolved_by_operator"] == 11
    assert audit["unusable"] == 4
    assert (audit["same_decisions"], audit["decisions_compared"]) == (1059, 1080)
    estimates = score.metrics(rows)
    assert estimates == score.metrics(rows, count_missing=True)
    by_reader = score.reader_check(rows, responses, cases)
    assert by_reader["codex-astra"] == estimates
    assert by_reader["sonnet"]["narrow_correct"]["gains"] == 11
    for metric, result in estimates.items():
        stats = tuple(
            result[k] for k in ("baseline", "selection", "gains", "losses", "ties")
        )
        if metric in ("narrow_invariance", "narrow_correct"):
            assert stats == (17, 29, 12, 0, 24)
        else:
            assert stats == (35, 35, 1, 1, 34)
    # An artifact is untrusted text, even when it looks like executable markup.
    sample = "</script><script>unexpected()</script>"
    responses[0]["attempts"][-1]["answer"] = sample
    html = score.comparison_page(plan, cases, responses, rows)
    assert sample not in html
    payload = json.loads(
        html.split('type="application/json">')[1].split("</script>")[0]
    )
    assert len(payload["items"]) == 72
    answers = {
        p[k]["line"]: p[k]["verbatim"]
        for p in payload["items"]
        for k in ("baseline", "selection")
    }
    assert answers == {r["line"]: r["attempts"][-1]["answer"] for r in responses}
