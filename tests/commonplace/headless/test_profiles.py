"""The model name is shared, but the grant is selected by the workflow."""

import json
import tomllib
from itertools import pairwise
from pathlib import Path
from uuid import uuid4

import pytest
import yaml

from commonplace.headless.harness import HARNESSES
from commonplace.headless.profiles import (
    WORKER_PROFILES,
    resolve_delegation,
    resolve_profile,
)

ROSTER = Path(__file__).resolve().parents[3] / "kb" / WORKER_PROFILES


def test_one_identity_addition_is_visible_to_every_granted_workflow():
    config = yaml.safe_load(ROSTER.read_bytes())
    config["profiles"]["example"] = {"harness": "claude-code", "launch-model": "example-model", "effort": "medium"}
    data = yaml.safe_dump(config).encode()
    profiles = {workflow: resolve_profile(data, "example", workflow)[1] for workflow in config["workflows"]}
    assert {(p.harness, p.launch_model, p.effort) for p in profiles.values()} == {
        ("claude-code", "example-model", "medium")}
    assert "Bash(git commit:*)" in profiles["task"].flags["allowed-tools"]
    for mode in ("review", "sub-worker"):
        assert "Bash" in profiles[mode].flags["disallowed-tools"]
        assert "git commit" not in profiles[mode].flags["allowed-tools"]
    assert "current/review/" in profiles["review"].flags["allowed-tools"]
    grant = profiles["sub-worker"].flags
    assert set(grant["tools"].split(",")) == {"Read", "Grep", "Glob", "Write"}
    assert "Edit" not in grant["disallowed-tools"].split(",")
    assert set(grant["allowed-tools"].split(",")) == {
        "Read", "Grep", "Glob", "Edit(/{output_dir}/answer.md)", "Edit(/{problem_file})"}


def test_missing_grant_refuses_and_identity_cannot_supply_flags():
    data = ROSTER.read_bytes()
    with pytest.raises(ValueError, match="no task grant"):
        resolve_profile(data, "pi-sol", "task")
    config = yaml.safe_load(data)
    config["profiles"]["opus"]["flags"] = {"permission-mode": "acceptEdits"}
    with pytest.raises(ValueError, match="needs only"):
        resolve_profile(yaml.safe_dump(config).encode(), "opus", "sub-worker")


def test_antigravity_search_grant_is_scoped_to_sub_workers(tmp_path):
    def command(workflow):
        profile = resolve_profile(ROSTER.read_bytes(), "neon", workflow)[1]
        return HARNESSES[profile.harness].worker(profile).command({"prompt": tmp_path / "prompt.txt"})

    argv = command("sub-worker")
    assert "--sandbox" in argv and "--dangerously-skip-permissions" not in argv
    assert json.loads(argv[argv.index("--settings") + 1]) == {
        "permissions": {"allow": ["command(rg -n --)", "command(rg -l --)"]}}
    assert "--settings" not in command("review")


def test_grok_sub_worker_grant_is_read_mode_with_scoped_writes(tmp_path):
    profile = resolve_profile(ROSTER.read_bytes(), "grok", "sub-worker")[1]
    argv = HARNESSES[profile.harness].worker(profile).command({
        "prompt": tmp_path / "prompt.txt",
        "output_dir": tmp_path / "outputs",
        "problem_file": tmp_path / "problem.json",
    })
    assert profile.harness == "grok" and profile.launch_model == "grok-4.7"
    assert "--permission-mode" in argv and argv[argv.index("--permission-mode") + 1] == "dontAsk"
    assert "--no-subagents" in argv and "--no-memory" in argv and "--disable-web-search" in argv
    assert {flag.removeprefix("--tools=") for flag in argv if flag.startswith("--tools=")} == {
        "read_file", "list_dir", "grep", "glob", "write"}
    assert {flag.removeprefix("--allowed-tools=") for flag in argv if flag.startswith("--allowed-tools=")} == {
        "Read", "Grep", "Glob", f"Edit({tmp_path / 'outputs'}/answer.md)", f"Edit({tmp_path / 'problem.json'})"}
    assert {flag.removeprefix("--disallowed-tools=") for flag in argv if flag.startswith("--disallowed-tools=")} == {
        "run_terminal_command", "search_tool", "use_tool"}
    assert f"--allowed-tools=Edit(/{tmp_path / 'outputs'}/answer.md)" not in argv
    for workflow in ("task", "review"):
        with pytest.raises(ValueError, match=f"no {workflow} grant"):
            resolve_profile(ROSTER.read_bytes(), "grok", workflow)


def test_grok_analysis_grant_uses_unattended_automation_settings(tmp_path):
    from commonplace.lib.agentic_analysis.workflow import unattended_profile

    granted = resolve_profile(ROSTER.read_bytes(), "grok", "analysis")[1]
    profile = unattended_profile(granted)
    argv = HARNESSES[profile.harness].worker(profile).command({"prompt": tmp_path / "prompt.txt"})
    assert profile.harness == "grok" and profile.launch_model == "grok-4.7"
    assert argv[argv.index("--permission-mode") + 1] == "bypassPermissions"
    assert argv[argv.index("--sandbox") + 1] == "workspace"
    assert "--no-memory" in argv and "--no-subagents" in argv and "--disable-web-search" in argv
    worker = HARNESSES["grok"].worker(profile)
    assert worker.track_native_session is False
    overridden = granted
    overridden.flags["permission-mode"] = "dontAsk"
    with pytest.raises(ValueError, match="unattended"):
        unattended_profile(overridden)


def test_codex_sub_worker_grants_only_the_workjig_writable_directory(tmp_path):
    profile = resolve_profile(ROSTER.read_bytes(), "codex-sol", "sub-worker")[1]
    worker = HARNESSES["codex"].worker(profile)
    writable = tmp_path / 'checkout "quoted" {prompt}' / "writable"
    paths = {"writable_dir": writable, "prompt": tmp_path / "prompt.txt", "launch_dir": tmp_path}
    argv = worker.command(paths)
    overrides = [tomllib.loads(arg) for flag, arg in pairwise(argv) if flag == "-c"]
    assert overrides == [
        {"default_permissions": "commonplace-sub-worker"},
        {"permissions": {"commonplace-sub-worker": {"filesystem": {":root": "read", str(writable): "write"}}}},
        {"approval_policy": "never"},
    ]
    assert worker.argv[worker.argv.index("--output-last-message") + 1] == "{writable_dir}/last-message.md"
    with pytest.raises(ValueError, match="writable/ launch layout"):
        worker.command({"prompt": paths["prompt"], "launch_dir": tmp_path})


@pytest.mark.parametrize(("main", "simple"), [
    ("codex-astra", "codex-terra"), ("codex-astra-6-3", "codex-terra"),
    ("codex-sol", "codex-terra"), ("codex-terra", "codex-terra"), ("codex-luna", "codex-luna"),
    ("pi-astra", "pi-terra"), ("pi-astra-6-3", "pi-terra"), ("pi-sol", "pi-terra"),
    ("pi-terra", "pi-terra"), ("pi-luna-low", "pi-luna-low"),
    ("fable", "sonnet"), ("opus", "sonnet"), ("sonnet", "sonnet"), ("haiku", "haiku"),
    ("neon-low", "neon-low"), ("grok", "grok"),
])
def test_delegation_preserves_main_and_applies_worker_grants(main, simple):
    data = ROSTER.read_bytes()
    for role, expected in (("main", main), ("simple", simple)):
        original, chosen, profile = resolve_delegation(data, "sub-worker", role, main_profile=main)
        assert original == main
        assert chosen == expected
        assert (chosen, profile) == resolve_profile(data, expected, "sub-worker")


def test_delegation_rejects_bad_roles_and_targets():
    config = yaml.safe_load(ROSTER.read_bytes())
    for name in (None, "typo"):
        config["delegation"]["opus"]["simple"] = name
        with pytest.raises(ValueError):
            resolve_delegation(yaml.safe_dump(config).encode(), "sub-worker", "simple", main_profile="opus")
    with pytest.raises(ValueError, match="role"):
        resolve_delegation(ROSTER.read_bytes(), "sub-worker", "typo", main_profile="opus")
    with pytest.raises(ValueError, match="no task grant"):
        resolve_delegation(ROSTER.read_bytes(), "task", "simple", main_profile="pi-sol")


def test_codex_detection_and_precedence(monkeypatch, tmp_path):
    data = ROSTER.read_bytes()
    thread = str(uuid4())
    monkeypatch.setenv("CODEX_HOME", str(tmp_path))
    monkeypatch.setenv("CODEX_THREAD_ID", thread)
    for key in ("COMMONPLACE_MAIN_PROFILE", "CLAUDECODE", "PI_CODING_AGENT_DIR"):
        monkeypatch.delenv(key, raising=False)
    directory = tmp_path / "sessions/2026/12/12"
    directory.mkdir(parents=True)
    path = directory / f"rollout-now-{thread}.jsonl"

    def resolve(**options):
        return resolve_delegation(data, "sub-worker", "simple", **options)[:2]

    with pytest.raises(ValueError, match="identify main"):
        resolve()
    path.write_text('{"type":"turn_context","payload":{"model":"gpt-6-luna"}}\n'
                    '{"type":"turn_context","payload":{"model":"gpt-6.3-astra"}}\n'
                    '{"type":"event_msg","payload":{"model":"gpt-6-luna"}}\n')
    assert resolve() == ("codex-astra-6-3", "codex-terra")
    path.write_text('{"type":"turn_context","payload":{"model":"unknown"}}\n')
    with pytest.raises(ValueError, match="identify main"):
        resolve()
    monkeypatch.setenv("COMMONPLACE_MAIN_PROFILE", "fable")
    assert resolve() == ("fable", "sonnet")
    assert resolve(main_profile="codex-sol") == ("codex-sol", "codex-terra")
    assert resolve(main_profile="opus", profile="codex-luna") == ("opus", "codex-luna")
