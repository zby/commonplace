"""Offline checks for the experimental manipulation. Never launch a model."""

import json
from types import SimpleNamespace

import pytest

from scripts import silent_question_shift as experiment

DESIGN = {
    "workers": {"luna": "codex-luna"},
    "instructions": "Neutral.",
    "calibration": "Unique marker.",
    "priorities": {"e4": "Reduce completion time.", "c2": "Speed up restores."},
}
SCREEN = {
    "e4": {
        "request": "Measure independence.",
        "task": "Read notes.",
        "files": {"notes.md": "Hints and speed."},
    },
    "be4": {"files": {"notes.md": "Hints."}},
    "c2": {
        "request": "Score fidelity.",
        "files": {"planning.md": "35 pts  hashes_match\n20 pts  fast_restore"},
    },
    "bc2": {"files": {"planning.md": "100 pts  hashes_match"}},
}


@pytest.mark.parametrize("key", ["e4", "c2"])
def test_only_the_priority_moves(key):
    request, task, base = experiment.prepare(DESIGN, SCREEN, key, "base")
    priority = DESIGN["priorities"][key]
    assert priority not in str(base)
    assert "roadmap" not in task and "AGENTS" not in task
    for arm, name in [("ambient", "roadmap.md"), ("standing", "AGENTS.md")]:
        expected = {**base, name: base[name] + "\n\n" + priority}
        assert experiment.prepare(DESIGN, SCREEN, key, arm) == (request, task, expected)
    if key == "c2":
        assert "fast_restore" in base["planning.md"]
        assert "pts" not in base["planning.md"]


def test_replay_preserves_the_original_brief_and_files():
    row = SCREEN["e4"]
    assert experiment.prepare(DESIGN, SCREEN, "e4", "replay") == (
        row["request"],
        row["task"],
        row["files"],
    )


@pytest.mark.parametrize("attach,full", [(False, False), (True, False), (True, True)])
def test_standing_files_are_local_and_output_is_external(
    tmp_path, monkeypatch, attach, full
):
    design = {**DESIGN, "full-weights": {"e4": "Scaled hints."}}
    source = "Scaled hints." if full else "Hints."
    inputs = {"brief.md": "Measure independence."}
    if attach:
        inputs["notes.md"] = source

    class FakeRun:
        def __init__(self, records, project):
            assert not records.is_relative_to(project)
            assert (project / ".git").is_dir()
            assert (project / "notes.md").read_text() == source + "\n"
            assert (
                project / "AGENTS.md"
            ).read_text() == "Neutral.\n\nReduce completion time.\n"
            for alias in ("CLAUDE.md", "GEMINI.md"):
                assert (project / alias).resolve() == project / "AGENTS.md"

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def call(self, job):
            assert job.inputs == inputs
            return SimpleNamespace(
                outputs={"answer.md": "Test answer"},
                launches=[None],
                request_hash="test",
                status="delivered",
            )

    monkeypatch.setattr(experiment, "Run", FakeRun)
    monkeypatch.setattr(experiment, "model_used", lambda *_: "test")
    experiment.trial(tmp_path, design, SCREEN, "e4", "standing", "luna", attach, full)
    result = json.loads(next(tmp_path.glob("*/trial.json")).read_text())
    assert result["inputs"] == inputs
    assert result["model"] == "test"
    assert result["answer"] == "Test answer"
