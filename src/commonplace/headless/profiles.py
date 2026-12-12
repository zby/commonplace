"""Resolve one roster identity with only the calling workflow's harness grant."""

import json
import os
from pathlib import Path
from uuid import UUID

import yaml

from commonplace.headless.harness import Profile

WORKER_PROFILES = "instructions/worker-profiles.yaml"  # relative to the library (or pinned worktree KB)


def resolve_profile(data: bytes, name: str | None, workflow: str) -> tuple[str, Profile]:
    return _resolve_profile(yaml.safe_load(data), name, workflow)


def _resolve_profile(config: dict, name: str | None, workflow: str) -> tuple[str, Profile]:
    roster = config.get("profiles") if isinstance(config, dict) else None
    if not isinstance(roster, dict) or not roster:
        raise ValueError("worker profiles need a nonempty profiles mapping")
    policies = config.get("workflows")
    policy = policies.get(workflow) if isinstance(policies, dict) else None
    if not isinstance(policy, dict):
        raise ValueError(f"no workflow policy for {workflow!r}")  # noqa: TRY004 - invalid config
    chosen = name if name is not None else policy.get("default")
    if chosen not in roster:
        raise ValueError(f"unknown worker profile {chosen!r}; choose one of {', '.join(sorted(roster))}")
    entry = roster[chosen]
    fields = {"harness", "launch-model", "effort"}
    if (not isinstance(entry, dict) or set(entry) != fields
            or any(not isinstance(value, str) or not value.strip() for value in entry.values())):
        raise ValueError(f"worker profile {chosen} needs only harness, launch-model and effort")
    grants = policy.get("harnesses")
    flags = grants.get(entry["harness"]) if isinstance(grants, dict) else None
    if not isinstance(flags, dict):
        raise ValueError(f"no {workflow} grant for harness {entry['harness']!r}")  # noqa: TRY004 - invalid config
    return chosen, Profile.from_yaml_entry({**entry, "flags": flags})


def load_profile(path: Path, name: str | None, workflow: str) -> Profile:
    return resolve_profile(path.read_bytes(), name, workflow)[1]


def model_identifiers(path: Path, profile: Profile) -> set[str]:
    """Resolve the acceptance policy separately from the launch configuration."""
    config = yaml.safe_load(path.read_bytes())
    aliases = config.get("model-identifiers", {})
    if not isinstance(aliases, dict) or not isinstance(aliases.get(profile.harness, {}), dict):
        raise TypeError("model-identifiers must map harnesses to launch models")
    models = aliases.get(profile.harness, {}).get(profile.launch_model, [profile.launch_model])
    if not isinstance(models, list) or not models or not all(isinstance(m, str) and m.strip() for m in models):
        raise ValueError(f"expected a nonempty list of model identifiers for {profile.launch_model}")
    return set(models)


def _codex_turn_model() -> str | None:
    """Read only the current thread. A model change supersedes earlier turns."""
    thread = os.environ.get("CODEX_THREAD_ID")
    if not thread or os.environ.get("CLAUDECODE") or os.environ.get("PI_CODING_AGENT_DIR"):
        return None
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    try:
        if str(UUID(thread)) != thread:
            return None
        paths = list((home / "sessions").glob(f"*/*/*/rollout-*-{thread}.jsonl"))
        if len(paths) != 1:
            return None
        model = None
        with paths[0].open("rb") as stream:
            for line in stream:
                if b'"turn_context"' in line:
                    event = json.loads(line)
                    if isinstance(event, dict) and event.get("type") == "turn_context":
                        payload = event.get("payload")
                        model = payload.get("model") if isinstance(payload, dict) else None
        return model if isinstance(model, str) else None
    except (OSError, ValueError):
        return None


def identify_main_profile(data: bytes, main_profile: str | None = None) -> str | None:
    """An explicit identity must exist. Inference requires a unique match."""
    config = yaml.safe_load(data)
    if not isinstance(config, dict) or not isinstance(config.get("profiles"), dict):
        raise TypeError("worker profiles need a profiles mapping")
    if main_profile is None:
        main_profile = os.environ.get("COMMONPLACE_MAIN_PROFILE")
    if main_profile is None:
        model = _codex_turn_model()
        matches = [name for name, entry in config["profiles"].items()
                   if model and isinstance(entry, dict) and entry.get("harness") == "codex"
                   and entry.get("launch-model") == model]
        if len(matches) != 1:
            return None
        main_profile = matches[0]
    if main_profile not in config["profiles"]:
        raise ValueError(f"unknown main profile {main_profile!r}")
    return main_profile


def resolve_delegation(data: bytes, workflow: str, role: str, *, main_profile: str | None = None,
                       profile: str | None = None) -> tuple[str | None, str, Profile]:
    """Return original main name, chosen name and the chosen workflow grant."""
    if role not in ("main", "simple"):
        raise ValueError(f"unknown worker role {role!r}")
    if profile is not None:
        return main_profile, *resolve_profile(data, profile, workflow)
    main_profile = identify_main_profile(data, main_profile)
    if main_profile is None:
        raise ValueError("cannot identify main profile; supply --main-profile or --profile")
    config = yaml.safe_load(data)
    chosen = main_profile
    if role == "simple":
        delegation = config.get("delegation", {})
        if not isinstance(delegation, dict) or not isinstance(delegation.get(main_profile, {}), dict):
            raise TypeError("delegation must map main profiles to worker roles")
        chosen = delegation.get(main_profile, {}).get(role, main_profile)
        if not isinstance(chosen, str) or not chosen:
            raise ValueError(f"invalid simple profile for {main_profile!r}")
    return main_profile, *_resolve_profile(config, chosen, workflow)
