from __future__ import annotations

from pathlib import Path

import pytest
from jsonschema.exceptions import ValidationError

from commonplace.lib import library
from commonplace.lib.note_parser import parse_document
from commonplace.lib.type_resolver import (
    TypeProfile,
    resolve_type_definition,
    validate_instance,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
ELIGIBLE = (
    "types/note.md",
    "types/definition.md",
    "types/ingest-report.md",
    "types/source-review.md",
    "reference/types/adr.md",
    "reference/types/design-proposal.md",
)
EXPLICITLY_EXCLUDED = (
    "types/write-brief.md",
    "types/connect-report.md",
    "types/review-gate.md",
    "types/edit-operation.md",
    "types/generated-index.md",
    "types/tag-readme.md",
    "types/vocabulary-ledger.md",
    "types/instruction.md",
)


@pytest.fixture
def kb(monkeypatch: pytest.MonkeyPatch) -> Path:
    path = REPO_ROOT / "kb"
    monkeypatch.setenv(library.LIBRARY_ENV, str(path))
    return path


def schema_errors(profile: TypeProfile, fields: str, body: str = "# Example\n") -> list[ValidationError]:
    document, error = parse_document(
        f"---\ntype: {profile.type_path}\n"
        "description: Example artifact for the connection frontmatter validation tests.\n"
        f"{fields}---\n\n{body}"
    )
    assert document is not None, error
    return validate_instance(profile, document.to_validation_object())


def added_mark_errors(profile: TypeProfile, value: str) -> list[ValidationError]:
    # Isolate field constraints from unrelated errors on this minimal document.
    baseline = {(tuple(error.absolute_schema_path), error.message) for error in schema_errors(profile, "")}
    return [
        error for error in schema_errors(profile, f"connected: {value}\n")
        if (tuple(error.absolute_schema_path), error.message) not in baseline
    ]


@pytest.mark.parametrize("type_path", ELIGIBLE)
def test_only_a_quoted_valid_date_is_accepted_when_marked(kb: Path, type_path: str) -> None:
    profile = resolve_type_definition(kb / type_path, repo_root=REPO_ROOT)
    assert not any("connected" in error.message for error in schema_errors(profile, ""))
    assert not added_mark_errors(profile, '"2028-02-29"')
    assert [error.validator for error in added_mark_errors(profile, '"2026-02-29"')] == ["format"]
    assert [error.validator for error in added_mark_errors(profile, "2028-02-29")] == ["type"]


@pytest.mark.parametrize("type_path", EXPLICITLY_EXCLUDED)
def test_named_exclusion_explicitly_forbids_connected(kb: Path, type_path: str) -> None:
    profile = resolve_type_definition(kb / type_path, repo_root=REPO_ROOT)
    errors = added_mark_errors(profile, '"2028-02-29"')
    assert any(error.schema is False for error in errors)


@pytest.mark.parametrize("type_path", ["articles/types/article.md", "theory/types/structured-claim.md"])
def test_other_types_with_open_frontmatter_do_not_inherit_eligibility(kb: Path, type_path: str) -> None:
    profile = resolve_type_definition(kb / type_path, repo_root=REPO_ROOT)
    assert any(error.validator == "enum" for error in added_mark_errors(profile, '"2028-02-29"'))


@pytest.mark.parametrize(
    ("source", "has_frontmatter"),
    [("kb/instructions/example.md", "true"), ("kb/notes/raw.md", "false")],
)
def test_connect_report_requires_digest_even_for_sources_that_cannot_be_marked(
    kb: Path, source: str, has_frontmatter: str,
) -> None:
    profile = resolve_type_definition(kb / "types/connect-report.md", repo_root=REPO_ROOT)
    fields = f'source: {source}\nsource_has_frontmatter: {has_frontmatter}\ndate: "2026-12-02"\ndepth: standard\n'
    body = """# Connection Report: Example

## Discovery Trace
### Candidate origins
## Connections Found
## Bidirectional Candidates
## Reverse-edge Candidates
## Off-authorisation Candidates
## Raw Text Candidates
## Rejected Candidates
## Index Membership
## Synthesis Opportunities
## Maintenance Observations
## Flags
"""
    digest = "01abcdef" * 8
    assert not schema_errors(profile, fields + f'source_sha256: "{digest}"\n', body)
    missing = schema_errors(profile, fields, body)
    assert len(missing) == 1 and missing[0].validator == "required" and "source_sha256" in missing[0].message
    for invalid in (digest[:-1], digest.upper(), digest + r"\n"):
        errors = schema_errors(profile, fields + f'source_sha256: "{invalid}"\n', body)
        assert errors and all(list(error.absolute_path) == ["frontmatter", "source_sha256"] for error in errors)
