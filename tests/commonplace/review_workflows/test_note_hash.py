"""The shipped connect-report digest command and its review hash contract."""

import hashlib
import subprocess
from pathlib import Path

import pytest

from commonplace.lib.review_workflows.results import note_sha256

NOTE = "---\ndescription: A short résumé.\ntags: [first]\n---\n\n# A note\n\nA paragraph.\n"
CRITERION = "---\nwatches: [title, description, body]\n---\n"


def _hash(path: Path) -> str:
    result = subprocess.run(
        ["commonplace-note-hash", path.name], cwd=path.parent, capture_output=True, text=True, check=True,
    )
    assert result.stderr == ""
    return result.stdout


def test_note_hash_uses_the_retained_review_encoding_and_ignores_unwatched_metadata(tmp_path: Path) -> None:
    note = tmp_path / "a note.md"
    note.write_text(NOTE, encoding="utf-8")
    encoded = ('commonplace-review-watched-parts/1\n'
               '[["body", "A paragraph."], ["description", "A short résumé."], ["title", "A note"]]')
    baseline = hashlib.sha256(encoded.encode("utf-8")).hexdigest()
    assert note_sha256(NOTE, CRITERION) == baseline
    assert _hash(note) == baseline + "\n"

    metadata_edit = NOTE.replace("tags: [first]", 'tags: [second]\nuser-verified: true\nconnected: "2026-12-02"')
    note.write_text(metadata_edit, encoding="utf-8")
    assert _hash(note) == baseline + "\n"

    for old, new in [("# A note", "# New title"), ("A short résumé.", "A new description."),
                     ("A paragraph.", "A new paragraph.")]:
        note.write_text(metadata_edit.replace(old, new), encoding="utf-8")
        assert _hash(note) != baseline + "\n"


@pytest.mark.parametrize("frontmatter", ["", "---\r\ndescription: [invalid\r\n---\r\n"])
def test_note_hash_falls_back_to_whole_text_with_normalized_line_endings(tmp_path: Path, frontmatter: str) -> None:
    note = tmp_path / "plain.md"
    text = frontmatter + "# Plain text\r\n\rParagraph with trailing spaces.  \r\n"
    note.write_bytes(text.encode("utf-8"))
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    assert _hash(note) == hashlib.sha256(normalized.encode("utf-8")).hexdigest() + "\n"


def test_note_hash_does_not_print_a_digest_when_the_file_is_missing(tmp_path: Path) -> None:
    result = subprocess.run(
        ["commonplace-note-hash", "missing.md"], cwd=tmp_path, capture_output=True, text=True, check=False,
    )
    assert result.returncode != 0
    assert result.stdout == ""
    assert "missing.md" in result.stderr
