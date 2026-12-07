"""Footer link permissions: the `outbound-links` contract field and its check.

Stage 1 cases assert diagnostics at the contract through the public
`commonplace-validate` entry point. The numbered acceptance cases follow
kb/work/formal-link-permission-check-plan.md (stage 3).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from commonplace.cli import validate_notes
from commonplace.lib.validation import validate_note
from tests.commonplace.validation_helpers import NOTE_TYPE_SPECS, copy_repo_files, write

pytestmark = pytest.mark.usefixtures("tmp_library")

THEORY_FIELD = """outbound-links:
  - label: grounds
    destinations: [theory]
    reader-need: wants to verify the premise
  - label: defined-in
    destinations: [theory/definitions, reference/definitions]
    reader-need: reader may not know the term
  - label: evidenced-by
    destinations: [theory, reports/retained, sources, external]
    reader-need: the evidence bounds the assertion
  - label: local-echo
    destinations: [theory]
    reader-need: a label only this contract declares
  - label: anywhere
    destinations: [any]
    reader-need: any destination
"""


def contract(root: Path, collection: str, field: str | None, body: str = "") -> Path:
    return write(
        root / "kb" / collection / "COLLECTION.md",
        f"---\ntype: types/collection-contract.md\n{field or ''}---\n\n# {collection}\n\n{body}",
    )


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    copy_repo_files(
        tmp_path,
        *NOTE_TYPE_SPECS,
        "kb/types/collection-contract.md",
        "kb/types/collection-contract.schema.yaml",
    )
    contract(tmp_path, "theory", THEORY_FIELD)
    contract(tmp_path, "notes", None, "## Outbound links\n\n| label | destinations |\n|---|---|\n| `grounds` | notes |\n")
    contract(tmp_path, "reference", None)
    contract(tmp_path, "reports", None)
    contract(tmp_path, "sources", None)
    for path in (
        "theory/premise.md",
        "theory/definitions/term.md",
        "theory/definitions-old/term.md",
        "reference/definitions/term.md",
        "reference/other/page.md",
        "reports/retained/finding.md",
        "reports/retained-draft/finding.md",
        "notes/neighbour.md",
    ):
        write(tmp_path / "kb" / path, "---\ndescription: \"a link target for the link permission tests\"\n"
              "type: types/note.md\n---\n\n# Target\n\nBody.\n")
    write(tmp_path / "kb" / "sources" / "paper.ingest.md", "# Paper\n")
    write(tmp_path / "kb" / "sources" / ".snapshots" / "paper.md", "# Paper capture\n")
    write(tmp_path / "INSTALL.md", "# Install\n")
    return tmp_path


def note(root: Path, footer: str, *, collection: str = "theory", body: str = "Body text.",
         name: str = "subject.md", frontmatter: bool = True) -> Path:
    head = ("---\ndescription: \"a subject note for the link permission tests\"\n"
            "type: types/note.md\n---\n\n") if frontmatter else ""
    return write(root / "kb" / collection / name, f"{head}# Subject\n\n{body}\n\n{footer}")


def footer(*entries: str, heading: str = "Relevant Notes:") -> str:
    return f"---\n\n{heading}\n\n" + "".join(f"{entry}\n" for entry in entries)


def findings(path: Path, root: Path) -> tuple[list[str], list[str], list[str]]:
    results = validate_note(path, repo_root=root)
    warns = [warn for warn in results.warns if "footer entry" in warn or "link label" in warn]
    passes = [line for line in results.passes if "link permissions" in line]
    return warns, results.unchecked, passes


# --- Stage 1: the declaration, checked at the contract ----------------------


def validate_json(root: Path, target: str, monkeypatch: pytest.MonkeyPatch, capsys) -> dict:
    monkeypatch.chdir(root)
    validate_notes.main(["--json", target])
    return json.loads(capsys.readouterr().out)


@pytest.mark.parametrize(
    ("field", "expected"),
    [
        ("outbound-links:\n  - label: grounds\n    destination: [theory]\n    reader-need: premise\n", "destination"),
        ("outbound-links:\n  - label: grounds\n    destinations: [theory]\n", "reader-need"),
        ("outbound-links:\n  - label: grounds\n    destinations: []\n    reader-need: premise\n", "destinations"),
        (("outbound-links:\n  - label: grounds\n    destinations: [theory]\n    reader-need: premise\n"
         "  - label: grounds\n    destinations: [reference]\n    reader-need: other\n"), "more than once"),
    ],
    ids=["misspelled-key", "missing-reader-need", "empty-destinations", "repeated-label"],
)
def test_contract_reports_an_unreadable_declaration(
    repo: Path, field: str, expected: str, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    contract(repo, "theory", field)

    report = validate_json(repo, "kb/theory/COLLECTION.md", monkeypatch, capsys)

    fails = [item for item in report["diagnostics"] if item["severity"] == "failure"]
    assert report["status"] == "failed"
    assert any(expected in item["reason"] and item["subject"] == "kb/theory/COLLECTION.md" for item in fails), fails


@pytest.mark.parametrize(
    ("field", "body"),
    [
        (None, ""),
        ("outbound-links: []\n", ""),
        (None, "## Outbound links\n\n| label | destinations |\n|---|---|\n| `grounds` | notes |\n"),
    ],
    ids=["omitted", "explicit-empty", "body-table-only"],
)
def test_contract_accepts_omitted_empty_and_body_table_forms(
    repo: Path, field: str | None, body: str, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    contract(repo, "theory", field, body)

    report = validate_json(repo, "kb/theory/COLLECTION.md", monkeypatch, capsys)

    assert report["status"] == "success", report["diagnostics"]


# --- Stage 3 acceptance cases -----------------------------------------------


def test_case_01_permitted_label_at_permitted_destination_passes(repo: Path) -> None:
    path = note(repo, footer("- [Premise](./premise.md) — grounds: the premise"))

    warns, unchecked, passes = findings(path, repo)

    assert warns == [] and unchecked == []
    assert passes == ["[collection] link permissions: 1 footer entries permitted by kb/theory/COLLECTION.md"]


def test_case_02_same_label_at_forbidden_destination_warns(repo: Path) -> None:
    path = note(repo, footer("- [Neighbour](../notes/neighbour.md) — grounds: the premise"))

    warns, _, _ = findings(path, repo)

    assert warns == [
        ("[collection] link label not permitted: `grounds` to ../notes/neighbour.md (destination notes); "
        "kb/theory/COLLECTION.md permits it for theory")
    ]


def test_case_03_undeclared_label_warns(repo: Path) -> None:
    path = note(repo, footer("- [Premise](./premise.md) — foundation: the premise"))

    warns, _, _ = findings(path, repo)

    assert warns == [
        ("[collection] undeclared link label: `foundation` to ./premise.md (destination theory) "
        "is not declared in kb/theory/COLLECTION.md outbound-links")
    ]


def test_case_04_local_label_declared_only_here_passes(repo: Path) -> None:
    path = note(repo, footer("- [Premise](./premise.md) — local-echo: declared by this contract alone"))

    assert findings(path, repo)[0] == []


@pytest.mark.parametrize(
    ("target", "destination"),
    [
        ("https://example.com/paper", "external"),
        ("../../INSTALL.md", "external"),
        ("../reference/other/page.md", "reference/other"),
    ],
    ids=["url", "outside-kb-file", "internal"],
)
def test_case_05_destinations_are_classified(repo: Path, target: str, destination: str) -> None:
    path = note(repo, footer(f"- [Target]({target}) — grounds: the premise"))

    warns, _, _ = findings(path, repo)

    assert len(warns) == 1 and f"(destination {destination})" in warns[0]
    evidenced = note(repo, footer(f"- [Target]({target}) — evidenced-by: bounds it"), name="evidenced.md")
    assert (findings(evidenced, repo)[0] == []) == (destination == "external")


def test_case_06_subdirectories_snapshots_and_fragments(repo: Path) -> None:
    path = note(repo, footer(
        "- [Term](./definitions/term.md) — defined-in: the term",
        "- [Old term](./definitions-old/term.md) — defined-in: the old term",
        "- [Reference term](../reference/definitions/term.md#meaning) — defined-in: the term",
        "- [Paper](../sources/paper.ingest.md) — evidenced-by: the ingest",
        "- [Capture](../sources/.snapshots/paper.md) — evidenced-by: the local capture",
        "- [Draft finding](../reports/retained-draft/finding.md) — evidenced-by: not retained",
    ))

    warns, unchecked, _ = findings(path, repo)

    assert unchecked == []
    assert len(warns) == 3, warns
    assert "./definitions-old/term.md (destination theory/definitions-old)" in warns[0]
    assert "(destination sources/.snapshots (not a tracked ingest))" in warns[1]
    assert "(destination reports/retained-draft)" in warns[2]


def test_case_07_missing_target_cannot_be_checked_even_under_any(repo: Path) -> None:
    path = note(repo, footer(
        "- [Gone](./gone.md) — anywhere: permitted everywhere",
        "- [Gone](./gone.md) — foundation: undeclared",
    ))

    warns, unchecked, passes = findings(path, repo)

    assert warns == [] and passes == []
    assert unchecked == [
        "[collection] link permissions not checked: unresolved target ./gone.md (label `anywhere`)",
        "[collection] link permissions not checked: unresolved target ./gone.md (label `foundation`)",
    ]


def test_case_08_unlabelled_entry_and_late_link_warn(repo: Path) -> None:
    path = note(repo, footer(
        "- [Premise](./premise.md) — the premise this rests on",
        "- See [premise](./premise.md) — grounds: the premise",
        "- [Premise](./premise.md)",
    ))

    warns, _, _ = findings(path, repo)

    assert len(warns) == 3, warns
    assert all("malformed footer entry" in warn for warn in warns)
    assert "does not start with a link" in warns[1]
    assert "has no label to ./premise.md (destination theory)" in warns[0]


def test_nested_items_and_url_context_are_not_read_as_entries_or_labels(repo: Path) -> None:
    path = note(repo, footer(
        "- [Premise](./premise.md) — grounds: the premise",
        "  - a nested remark on that entry",
        "- [Premise](./premise.md) — https://example.com/page is where it was argued",
    ))

    warns, _, _ = findings(path, repo)

    # The nested item belongs to its entry; a URL after the separator is context, not a label.
    assert len(warns) == 1, warns
    assert "has no label to ./premise.md" in warns[0]


def test_case_09_both_headings_and_the_footer_end(repo: Path) -> None:
    for heading in ("Relevant Notes:", "## Relevant Notes"):
        path = note(repo, footer(
            "- [Premise](./premise.md) — foundation: undeclared",
            "",
            "Source:",
            "",
            "- [Premise](./premise.md) — not-a-label-here: a source line",
            heading=heading,
        ))
        warns, _, _ = findings(path, repo)
        assert len(warns) == 1 and "`foundation`" in warns[0], (heading, warns)


def test_case_10_lineage_footer_is_an_unsupported_surface(repo: Path) -> None:
    # Operator decision 1: operationalized-from is not a footer label here.
    both = note(repo, footer(
        "- [Premise](./premise.md) — operationalized-from: the procedure",
        "",
        "Operationalized into:",
        "",
        "- [Premise](./premise.md) — operationalized-from: the procedure",
    ))
    warns, unchecked, _ = findings(both, repo)
    assert len(warns) == 1 and "undeclared link label: `operationalized-from`" in warns[0]
    assert unchecked == ["[collection] link permissions not checked: unsupported surface `Operationalized into:`"]

    lineage_only = note(repo, "---\n\nOperationalized into:\n\n- [Premise](./premise.md)\n", name="lineage.md")
    warns, unchecked, passes = findings(lineage_only, repo)
    assert warns == [] and passes[0].endswith("no Relevant Notes footer entries (kb/theory/COLLECTION.md)")
    assert unchecked == ["[collection] link permissions not checked: unsupported surface `Operationalized into:`"]


def test_case_11_labels_outside_the_footer_do_not_warn(repo: Path) -> None:
    body = (
        "A prose mention: [premise](./premise.md) — foundation: in prose.\n\n"
        "> Relevant Notes:\n>\n> - [Premise](./premise.md) — foundation: quoted example\n\n"
        "```markdown\nRelevant Notes:\n\n- [Premise](./premise.md) — foundation: fenced example\n```\n"
    )
    path = note(repo, footer("- [Premise](./premise.md) — grounds: the premise"), body=body)

    assert findings(path, repo)[0] == []


def test_case_12_no_field_empty_list_and_unreadable_field(
    repo: Path, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    bare = note(repo, "", collection="notes", name="no-footer.md")
    assert findings(bare, repo) == ([], [], [])

    monkeypatch.chdir(repo)
    validate_notes.main(["kb/notes/no-footer.md"])
    assert "NOT CHECKED" not in capsys.readouterr().out
    assert validate_json(repo, "kb/notes", monkeypatch, capsys)["unchecked"] == []

    contract(repo, "theory", "outbound-links: []\n")
    path = note(repo, footer(
        "- [Premise](./premise.md) — grounds: the premise",
        "- [Term](./definitions/term.md) — defined-in: the term",
    ))
    warns, _, _ = findings(path, repo)
    assert len(warns) == 2 and all("undeclared link label" in warn for warn in warns)

    contract(repo, "theory", "outbound-links: grounds\n")
    warns, unchecked, _ = findings(path, repo)
    assert warns == []
    assert unchecked == [("[collection] link permissions not checked: unreadable outbound-links field in "
                         "kb/theory/COLLECTION.md: must be a list of entries")]
    report = validate_json(repo, "kb/theory", monkeypatch, capsys)
    assert any(item["subject"] == "kb/theory/COLLECTION.md" and "unreadable field" in item["reason"]
               for item in report["diagnostics"] if item["severity"] == "warning"), report["diagnostics"]


def test_case_13_permission_is_not_meaning(repo: Path) -> None:
    # The label is permitted at its destination; whether the premise really grounds
    # the claim is for review.
    path = note(repo, footer("- [Unrelated term](./definitions/term.md) — defined-in: wrongly says it defines the claim"))

    assert findings(path, repo)[0] == []


def test_bare_text_footer_is_reported_as_not_covered(repo: Path) -> None:
    path = note(repo, footer("- [Premise](./premise.md) — foundation: undeclared"), frontmatter=False)

    warns, unchecked, _ = findings(path, repo)

    assert warns == []
    assert unchecked == ["[collection] link permissions not checked: bare text file (no frontmatter) is not covered"]


def test_review_result_named_collection_md_is_governed_by_its_state_tree(repo: Path) -> None:
    contract(repo, "workflow-state", None)
    result = write(
        repo / "kb" / "workflow-state" / "data" / "current" / "review" / "theory" / "subject" / "COLLECTION.md",
        "---\ndescription: \"a review result named after its criterion\"\ntype: types/note.md\n---\n\n"
        "# Review\n\nRelevant Notes:\n\n- [Premise](../../../../../../theory/premise.md) — foundation: x\n",
    )

    assert findings(result, repo) == ([], [], [])
    assert findings(repo / "kb" / "theory" / "COLLECTION.md", repo) == ([], [], [])
