"""The role report's inbound contexts, collected from files without a model."""
from __future__ import annotations

from pathlib import Path

import pytest

from commonplace.lib.review_workflows import inbound

NOTE = "kb/theory/alpha.md"


def write(root: Path, rel: str, body: str, description: str = "A linking note") -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\ndescription: {description}\n---\n\n{body}", encoding="utf-8")


@pytest.fixture
def root(tmp_path):
    write(tmp_path, NOTE, "# Alpha\n\nSee [itself](./alpha.md).\n")
    return tmp_path


def test_finds_each_passage_that_links_to_the_note(root):
    write(root, "kb/theory/beta.md", (
        "# Beta\n\nA paragraph before.\n\nIt rests on [alpha](./alpha.md#claim)\nand continues here.\n\n"
        "- [Alpha](./alpha.md) — grounds: the term\n  wraps onto a second line.\n- An unrelated item.\n\n"
        "| Note | Use |\n|---|---|\n| [alpha](alpha.md) | the pair |\n| other | none |\n\n"
        "## About [alpha](./alpha.md)\n\n```\n[in code](./alpha.md)\n```\n"))
    write(root, "kb/tags/theory-README.md", "# Theory\n\n- [Alpha](../theory/alpha.md) — a tag entry\n")
    [tag, beta] = inbound.linking(root, NOTE)
    assert (beta.path, beta.title, beta.description) == ("kb/theory/beta.md", "Beta", "A linking note")
    assert beta.passages == ("It rests on [alpha](./alpha.md#claim)\nand continues here.",
                             "- [Alpha](./alpha.md) — grounds: the term\n  wraps onto a second line.",
                             "| [alpha](alpha.md) | the pair |",
                             "## About [alpha](./alpha.md)")
    assert tag.path == "kb/tags/theory-README.md"
    text = inbound.collect(root, NOTE)
    assert "2 file(s) link to this note" in text and "An unrelated item" not in text and "in code" not in text
    assert "> - [Alpha](./alpha.md) — grounds: the term\n>   wraps onto a second line." in text


def test_caps_cut_files_passages_and_long_passages_and_say_so(root, monkeypatch):
    monkeypatch.setattr(inbound, "MAX_LINKING_FILES", 2)
    monkeypatch.setattr(inbound, "MAX_PASSAGES_PER_FILE", 1)
    monkeypatch.setattr(inbound, "MAX_PASSAGE_CHARS", 40)
    for name in ("a", "b", "c"):
        write(root, f"kb/theory/{name}.md", f"# {name}\n\n[Alpha](./alpha.md) {'word ' * 20}\n\n"
                                            "Second [link](./alpha.md).\n")
    text = inbound.collect(root, NOTE)
    assert "3 file(s) link to this note" in text and "1 more were cut" in text
    assert "kb/theory/b.md" in text and "kb/theory/c.md" not in text
    assert text.count("[cut at 40 characters]") == 2 and "Second" not in text
    assert text.count("Only the first 1 passages are shown; 1 more were cut.") == 2


def test_prioritizes_live_dependents_and_labels_source_and_historical_records(root, monkeypatch):
    write(root, "kb/agent-memory-systems/legacy.md", "# Legacy\n\nOld link to [alpha](../theory/alpha.md).\n")
    write(root, "kb/reference/adr/superseded/012-old.md",
          "# 012 Old\n\nSuperseded link to [alpha](../../../theory/alpha.md).\n")
    write(root, "kb/reference/proposals/archive/retired.md",
          "# Retired\n\nArchived link to [alpha](../../../theory/alpha.md).\n")
    write(root, "kb/sources/paper.ingest.md", "# Paper\n\nRecommends updating [alpha](../theory/alpha.md).\n")
    write(root, "kb/theory/beta.md", "# Beta\n\nRests on [alpha](./alpha.md).\n")

    found = inbound.linking(root, NOTE)
    assert [(item.path, item.kind) for item in found] == [
        ("kb/theory/beta.md", "live"),
        ("kb/sources/paper.ingest.md", "source"),
        ("kb/agent-memory-systems/legacy.md", "historical"),
        ("kb/reference/adr/superseded/012-old.md", "historical"),
        ("kb/reference/proposals/archive/retired.md", "historical"),
    ]

    full = inbound.collect(root, NOTE)
    assert "live dependent" in full
    assert "dated source record" in full
    assert "historical/archived record (frozen; not a live dependent)" in full

    monkeypatch.setattr(inbound, "MAX_LINKING_FILES", 2)
    capped = inbound.collect(root, NOTE)
    assert "kb/theory/beta.md" in capped and "kb/sources/paper.ingest.md" in capped
    assert "kb/agent-memory-systems/legacy.md" not in capped
    assert "kb/reference/adr/superseded/012-old.md" not in capped
    assert "kb/reference/proposals/archive/retired.md" not in capped
    assert "3 more were cut" in capped
