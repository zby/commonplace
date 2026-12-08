"""The model name is shared, but the grant is selected by the workflow."""

import json
import tomllib
from itertools import pairwise
from pathlib import Path

import pytest
import yaml

from commonplace.headless.harness import HARNESSES
from commonplace.headless.profiles import WORKER_PROFILES, resolve_profile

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
