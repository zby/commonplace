"""Exercise discovery with real Workjig launches and no live model."""

import json
import re
import subprocess
import sys
from pathlib import Path


def worker(pointer):
    frame = Path(re.search(r"`([^`]+prompt\.txt)`", pointer)[1]).read_text()
    brief = Path(re.search(r"^- brief.md: (.+)$", frame, re.MULTILINE)[1]).read_text()
    snapshot = Path(re.search(r"frozen source at (.*)\. Treat", brief)[1])
    action = snapshot.read_text().strip()
    if action == "stale":
        Path("kb/notes/a.ingest.md").write_text("another version")
    if action == "tamper":
        snapshot.write_text("changed")
    if action == "checkout":
        Path("another").write_text("unexpected")
    if action == "fail":
        return
    if "--output-format" in sys.argv:
        model = "claude-opus-5-5" if action == "other model" else "claude-haiku-5-5"
        if sys.argv[sys.argv.index("--output-format") + 1] == "stream-json":
            assert "--verbose" in sys.argv
            print(json.dumps({"type": "assistant", "message": {"model": model}}))
        print(
            json.dumps(
                {
                    "type": "result",
                    "subtype": "success",
                    "is_error": False,
                    "modelUsage": {model: {}},
                }
            )
        )
    metadata = brief.split("alongside these exact frontmatter values.\n")[1]
    if action == "digest":
        metadata = re.sub(
            "source_sha256: .*", 'source_sha256: "' + "a" * 64 + '"', metadata
        )
    if action == "source":
        metadata = metadata.replace("a.ingest.md", "other.md")
    source_line = re.search(r"Use this source line verbatim: (.+)", brief)[1]
    if action == "link":
        source_line += " [missing](missing.md)"
    headers = (
        "Discovery Trace",
        "Connections Found",
        "Bidirectional Candidates",
        "Reverse-edge Candidates",
        "Off-authorisation Candidates",
        "Raw Text Candidates",
        "Rejected Candidates",
        "Index Membership",
        "Synthesis Opportunities",
        "Maintenance Observations",
        "Flags",
    )
    report = (
        '---\ndescription: "Discovery report for possible KB connections from one source artifact"\n'
        'date: "2026-12-12"\n' + metadata + "---\n\n# Connection Report\n\n"
        f"{source_line}\n\n"
    )
    for heading in headers:
        report += f"## {heading}\n\nNone\n\n"
        if heading == "Discovery Trace" and action != "section":
            report += "### Candidate origins\n\nNone\n\n"
    Path(re.search(r"^- answer.md: (.+)$", frame, re.MULTILINE)[1]).write_text(report)


if __name__ == "__main__":
    worker(sys.argv[-1])
    sys.exit(0)

import pytest

from commonplace.cli import connect
from commonplace.headless.harness import Harness, Profile
from commonplace.lib.review_workflows.results import source_sha256

SOURCE = Path("kb/notes/a.ingest.md")


@pytest.fixture
def project(tmp_path):
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=test",
            "-c",
            "user.email=test@example.org",
            "commit",
            "--allow-empty",
            "-qm",
            "seed",
        ],
        cwd=tmp_path,
        check=True,
    )
    (tmp_path / SOURCE.parent).mkdir(parents=True)
    (tmp_path / SOURCE.parent / "COLLECTION.md").write_text("# Contract")
    return tmp_path


def discover(root, action):
    (root / SOURCE).write_text(action)
    fake = Harness(
        sys.executable,
        {"_subcommand": [__file__]},
        lambda _: {},
        model_used=lambda _: "test-model",
    )
    return connect.discover(
        root, SOURCE, Profile("fake", "test-model", "low"), 20, harnesses={"fake": fake}
    )


def test_publish(project):
    text = "---\ntype: types/note.md\n---\n# Hello\n"
    result = discover(project, text)
    assert result["status"] == "published", result.get("problem", result)
    assert result["model"] == "test-model"
    assert result["model_check"]["verdict"] == "unknown"
    report = project / connect.STATE / "notes/a.ingest.connect.md"
    assert Path(result["report"]) == report
    assert source_sha256(text) in report.read_text()
    assert "source_has_frontmatter: true" in report.read_text()
    assert (project / SOURCE).read_text() == text
    assert discover(project, "ordinary text")["status"] == "published"
    assert "source_has_frontmatter: false" in report.read_text()


@pytest.mark.parametrize(
    "action", ["source", "digest", "link", "section", "fail", "tamper"]
)
def test_failed_discovery_preserves_previous_report(project, action):
    report = project / connect.STATE / "notes/a.ingest.connect.md"
    report.parent.mkdir(parents=True)
    old = f"---\nsource: {SOURCE.as_posix()}\n---\n# Previous\n"
    report.write_text(old)
    result = discover(project, action)
    assert result["status"] == ("launch-failed" if action == "fail" else "rejected"), (
        result
    )
    assert "answer" not in result
    assert report.read_text() == old


def test_unrelated_checkout_change_does_not_block_saving(project):
    result = discover(project, "checkout")
    assert result["status"] == "published", result
    assert Path(result["report"]).is_file()
    assert (project / "another").read_text() == "unexpected"


def test_preflight(project, monkeypatch, capsys):
    monkeypatch.chdir(project)
    assert connect.main([str(SOURCE), "--profile", "missing"]) != 0
    assert "unknown worker" in json.loads(capsys.readouterr().out)["problem"]
    (project / SOURCE.parent / "COLLECTION.md").unlink()
    with pytest.raises(ValueError, match="missing"):
        discover(project, "no contract")


def test_changed_ignored_source_is_rejected(project):
    (project / ".gitignore").write_text(SOURCE.as_posix() + "\n")
    result = discover(project, "stale")
    assert result["status"] == "rejected"
    assert "source changed" in result["problem"]
    assert not (project / connect.STATE / "notes/a.ingest.connect.md").exists()


def test_same_stem_in_different_directory_cannot_overwrite(project):
    report = project / connect.STATE / "notes/a.ingest.connect.md"
    report.parent.mkdir(parents=True)
    old = "---\nsource: kb/notes/other/a.ingest.md\n---\n"
    report.write_text(old)
    with pytest.raises(ValueError, match="does not identify"):
        discover(project, "some text")
    assert report.read_text() == old


@pytest.mark.parametrize(
    ("action", "private", "verdict"),
    [
        ("normal", False, "match"),
        ("other model", False, "mismatch"),
        ("normal", True, "unknown"),
    ],
)
def test_connect_records_advisory_evidence(project, action, private, verdict):
    source = SOURCE.parent / ".snapshots" / SOURCE.name if private else SOURCE
    (project / source).parent.mkdir(exist_ok=True)
    (project / source).write_text(action)
    claude = connect.HARNESSES["claude-code"]
    fake = Harness(
        sys.executable,
        {"_subcommand": [__file__], "output-format": "json"},
        lambda _: {},
        protocol=claude.protocol,
        model_used=claude.model_used,
    )
    profile = Profile("claude-code", "haiku", "medium")
    result = connect.discover(
        project, source, profile, 20, harnesses={"claude-code": fake}
    )
    assert result["status"] == "published", result.get("problem", result)
    assert not profile.flags
    check = result["model_check"]
    assert check["verdict"] == verdict
    assert check["allowed_models"] == ["claude-haiku-5-5"]
    assert check["observed_models"] == [result["model"]]
    assert ("assistant.message.model" in check["sources"]) == (not private)
    recorded = json.loads((project / result["run_dir"] / "result.json").read_text())
    assert recorded["model_check"] == check


def test_connect_refuses_grok_for_a_private_snapshot(project):
    source = SOURCE.parent / ".snapshots" / SOURCE.name
    (project / source).parent.mkdir(exist_ok=True)
    (project / source).write_text("private")
    with pytest.raises(ValueError, match="private snapshot"):
        connect.discover(project, source, Profile("grok", "grok-4.7", "medium"))


@pytest.mark.parametrize(
    ("args", "main", "worker"),
    [
        ([], "codex-astra", "codex-terra"),
        (["--main-profile", "opus"], "opus", "sonnet"),
        (["--main-profile", "opus", "--profile", "haiku"], "opus", "haiku"),
    ],
)
def test_connect_selects_simple_unless_overridden(
    project, monkeypatch, capsys, args, main, worker
):
    monkeypatch.chdir(project)
    monkeypatch.setenv("COMMONPLACE_MAIN_PROFILE", "codex-astra")
    selected = []

    def discover_stub(root, source, profile, timeout):
        selected.append(profile.launch_model)
        return {"status": "published"}

    monkeypatch.setattr(connect, "discover", discover_stub)
    assert connect.main([str(SOURCE), *args]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["main_profile"] == main
    assert result["profile"] == worker
    assert selected == [{"codex-terra": "gpt-6.1-terra"}.get(worker, worker)]
