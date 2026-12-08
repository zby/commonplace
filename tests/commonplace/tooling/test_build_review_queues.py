import csv
import json
import sys
from types import SimpleNamespace

import yaml

from scripts import build_review_queues as builder


def test_combined_threshold_and_gate_routing(tmp_path, monkeypatch):
    monkeypatch.setattr(builder, "ROOT", tmp_path)
    monkeypatch.setattr(builder, "STATE", tmp_path / "state")
    note = "kb/theory/example.md"
    pairs = []
    for result, criterion, levels in [
        ("collection.md", "kb/theory/COLLECTION.md", ["fail", "warn"]),
        ("gate.md", "kb/instructions/review-gates/frontmatter/claim-strength.md", ["info", "fail"]),
    ]:
        pairs.append({"note": note, "criterion": criterion, "result": result})
        front = {"note": note, "outcome": "fail", "findings": [{"level": lvl, "reason": "title"} for lvl in levels]}
        (tmp_path / result).write_text("---\n" + yaml.safe_dump(front) + "---\n")

    def run(cmd, **kwargs):
        if cmd[0] == "git":
            return SimpleNamespace(stdout="abc\n")
        assert cmd == ["commonplace-review", "status", "--fresh", "--json"]
        return SimpleNamespace(stdout=json.dumps({"pairs": pairs}))

    monkeypatch.setattr(builder.subprocess, "run", run)
    monkeypatch.setattr(sys, "argv", ["build_review_queues.py", "--heavy", "3"])
    builder.main()
    out = next((builder.STATE / "review-queues/theory").iterdir())
    rows = list(csv.DictReader((out / "heavy.tsv").read_text().splitlines(), delimiter="\t"))
    assert {(r['kind'], r['result'], r['finding-index'], r['note-findings']) for r in rows} == {
        ('claim-strength', 'gate.md', '1', '3'), ('frontmatter', 'collection.md', '1', '3')}
    assert len((out / "relocate.tsv").read_text().splitlines()) == 2

    pairs.pop(0)
    builder.main()
    assert sorted(p.name for p in out.glob("*.tsv")) == ["claim-strength.tsv"]
