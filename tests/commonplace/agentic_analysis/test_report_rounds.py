"""Report corrections on a scripted boundary, without launching workers or publishing."""

import sys
from collections import Counter

import pytest

from commonplace.headless.harness import Harness
from commonplace.headless.jobs import Answer, digest
from commonplace.lib.agentic_analysis import workflow
from commonplace.lib.agentic_analysis.checks import Judgment
from commonplace.lib.agentic_analysis.worktree import start_analysis
from tests.commonplace.agentic_analysis.execution_fixtures import IDENTITY
from tests.commonplace.agentic_analysis.execution_fixtures import (
    prepared as prepared,  # noqa: PLC0414 - isolated method checkout
)


@pytest.fixture
def records(prepared, monkeypatch):
    monkeypatch.setenv("COMMONPLACE_LIBRARY_ROOT", str(prepared.repo / "kb"))
    directory = start_analysis(prepared.repo, system="Example", source_identity=IDENTITY,
                               source="Local fixture", worker_profile="pi-luna")
    harness = Harness(sys.executable, {}, lambda profile: {})
    analysis = workflow.Analysis(directory, timeout=None, max_workers=1, harnesses={"pi": harness})
    with analysis.run:
        analysis.members["boundary"] = b"---\nsource: {}\n---\n"
        yield analysis


def script_reports(monkeypatch, run, refusals):
    """Supply one answer per job. Keep real input reuse, verdict routing and attempt accounting."""
    calls = Counter()
    checks = []

    def verdict(candidate):
        refused = next(refusals)
        if refused:
            return [], [Judgment(role, "refused", "Please revise.") for role in refused]
        return [], [Judgment(role, "accepted") for role in run.layout.roles[candidate.role].verifies]

    def produce(_run, role, prompt, check, outputs, *, inputs, **kwargs):
        calls[role] += 1
        text = f"{role} revision {calls[role]}"
        answer = Answer(role, {outputs[0]: text}, None, {"inputs": {k: digest(v) for k, v in inputs.items()}})
        assert not check(answer)
        return answer

    def findings(role, data, members=None):
        checks.append((role, data, dict(run.members if members is None else members)))
        return []

    monkeypatch.setattr(workflow, "produce", produce)
    monkeypatch.setattr(workflow, "apply_verdict", verdict)
    monkeypatch.setattr(workflow, "artifact_check", lambda *args, **kwargs: b"clean")
    monkeypatch.setattr(run, "findings", findings)
    return calls, checks


@pytest.mark.parametrize("reverse", [False, True])
def test_corrections_use_pre_round_partners_then_recheck_together(records, monkeypatch, reverse):
    # Execute the actual callbacks in either order without relying on sleep or thread timing.
    def gather(*jobs):
        for job in reversed(jobs) if reverse else jobs:
            job()

    monkeypatch.setattr(workflow, "gather", gather)
    calls, checks = script_reports(monkeypatch, records, iter([("memory", "epistemic"), ()]))
    records.reports()
    assert calls["memory"] == calls["epistemic"] == calls["report-verification"] == 2
    assert calls["workflow"] == calls["runtime"] == 1
    for role, partner in [("memory", "epistemic"), ("epistemic", "memory")]:
        final = records.members[role]
        correction, recheck = [snapshot for checked, data, snapshot in checks if checked == role and data == final]
        assert correction[partner] == f"{partner} revision 1".encode()
        assert final == f"{role} revision 2".encode()
        assert recheck[partner] == records.members[partner]
        assert recheck[role] == final
    assert list(records.ordered_members()) == [r for r in records.layout.roles if r in records.members]


def test_last_verdict_stops_before_another_correction(records, monkeypatch):
    calls, _ = script_reports(monkeypatch, records, iter([("runtime",)] * 4))
    with pytest.raises(workflow.Stopped, match="report-verification.*last attempt"):
        records.reports()
    assert calls["runtime"] == calls["reconciliation"] == calls["report-verification"] == 4
    assert records.budget["report-verification"] == 0
