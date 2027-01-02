"""Worker profiles as Workjig command workers for the harnesses' headless modes.

A worker profile names a harness, a launch model and an effort, as in
kb/instructions/worker-profiles.yaml.
`Harness.worker()` turns a profile into a `workjig.CommandWorker`: the
harness's print-mode command with its machine-readable output, so Workjig
classifies the launch from the harness's terminal event. `model_used()` reads
the model the harness itself recorded for a finished launch, from the launch's
retained stdout or the harness's session file; that is the run's provenance.

Workers load their normal configuration. The working directory is the
prepared worktree, so the harness reads the project's AGENTS.md / CLAUDE.md,
skills, settings and permissions exactly as an interactive session there
would. Nothing here strips ambient context: no --safe-mode,
--ignore-user-config, --no-skills or --no-context-files.

Adapted from mdflow (MIT): the command builder that turns a dictionary of
flags into arguments (src/command-builder.ts), the per-harness print-mode
defaults (src/adapters/{claude,codex,pi}.ts) and Claude's background-task
ceiling disabled (src/adapters/claude.ts).
"""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import ClassVar

from workjig import CommandWorker, LaunchRecord
from workjig.adapters import agy_worker, parse_evidence

POINTER = ("Read the complete invocation at `{prompt}` and follow it. "
           "Recover any truncated read before proceeding.")
"""The prompt argument; Workjig fills `{prompt}` with each launch's frame file."""


@dataclass
class Profile:
    harness: str                      # claude-code, codex, pi, antigravity or grok
    launch_model: str                 # the name the harness selects a model by
    effort: str
    flags: dict = field(default_factory=dict)   # extra harness flags, as in mdflow frontmatter

    @classmethod
    def from_yaml_entry(cls, entry: dict) -> Profile:
        return cls(entry["harness"], entry["launch-model"], entry["effort"], dict(entry.get("flags", {})))


# --- Building commands (ported from mdflow's src/command-builder.ts) ---------

# Variadic flags consume every following argument, so they are written as
# --flag=value; otherwise `--add-dir x PROMPT` would take the prompt as a directory.
VARIADIC_FLAGS = frozenset({
    "allowed-tools", "allowedTools", "disallowed-tools", "disallowedTools",
    "tools", "add-dir", "betas", "mcp-config", "plugin-dir",
})


def to_flag(key: str) -> str:
    """"model" -> "--model", "p" -> "-p"; a key that already starts with "-" is kept."""
    if key.startswith("-"):
        return key
    return f"-{key}" if len(key) == 1 else f"--{key}"


def build_args(flags: dict, variadic_flags: frozenset[str] = VARIADIC_FLAGS) -> list[str]:
    """Each key becomes a flag. True -> the bare flag; False or None -> omitted;
    a list -> the flag repeated per value; anything else -> the flag and its value.
    Keys starting with "_" are for the builder (_subcommand, _env), not the harness;
    dictionaries are skipped, since they do not map to flags."""
    args: list[str] = []
    for key, value in flags.items():
        if key.startswith("_") or value is None or value is False or isinstance(value, dict):
            continue
        flag = to_flag(key)
        if value is True:
            args.append(flag)
            continue
        if isinstance(value, str) and key in variadic_flags:
            # mdflow splits "Read,Edit" and "Bash(git commit:*), Bash(git add:*)".
            value = value.split(", ") if ", " in value else value.split(",")
        for v in value if isinstance(value, list) else [value]:
            args.extend([f"{flag}={str(v).strip()}"] if key in variadic_flags else [flag, str(v)])
    return args


def subcommands(flags: dict) -> list[str]:
    sub = flags.get("_subcommand")
    if not sub:
        return []
    return [str(s) for s in sub] if isinstance(sub, list) else [str(sub)]


class CodexCommandWorker(CommandWorker):
    def command(self, paths: Mapping[str, Path]) -> tuple[str, ...]:
        """Quote the Workjig write grant as a TOML key in Codex configuration."""
        token = "{writable_dir:toml}"
        if "writable_dir" not in paths and any(token in template for template in self.argv):
            raise ValueError("Codex sub-workers require Workjig with the writable/ launch layout")
        args = list(super().command(paths))
        for index, template in enumerate(self.argv):
            if token in template:
                quoted = json.dumps(str(paths["writable_dir"]), ensure_ascii=False).replace("\x7f", "\\u007f")
                args[index] = args[index].replace(token, quoted)
        return tuple(args)


@dataclass
class Harness:
    """A harness's executable, its print-mode defaults and how a profile maps onto its flags.

    `translate(profile)` returns the profile's flags for this harness.
    Precedence, as in mdflow: defaults < translation < profile.flags.
    `protocol` names the Workjig output protocol of the harness's stdout, or
    None to classify by exit status and the file protocol alone.
    `model_used(launch)` reads the model the harness recorded for a finished
    launch, or None when it recorded none.
    `native_session` is false when Workjig would bind another harness's session
    flags from a borrowed protocol, or when the harness has no session support.
    `answering_model_check` is false when Claude-shaped stream fields are not
    accepted as answering-model evidence.
    """
    executable: str
    defaults: dict
    translate: Callable[[Profile], dict]
    protocol: str | None = None
    model_used: Callable[[LaunchRecord], str | None] | None = None
    variadic_flags: frozenset[str] = VARIADIC_FLAGS
    native_session: bool = True
    answering_model_check: bool = True

    def worker(self, profile: Profile) -> CommandWorker:
        flags = {**self.defaults, **self.translate(profile), **profile.flags}
        env = {str(k): str(v) for k, v in (flags.get("_env") or {}).items()}
        argv = (self.executable, *subcommands(flags), *build_args(flags, self.variadic_flags), POINTER)
        worker = CodexCommandWorker if profile.harness == "codex" else CommandWorker
        if flags.get("_track_native_session") and not self.native_session:
            raise ValueError(f"native session tracking is not supported for {profile.harness}")
        return worker(argv=argv, name=profile.harness, env=env, output_protocol=self.protocol,
                      track_native_session=(flags.get("_track_native_session", False)
                                            and self.protocol is not None and self.native_session))


def _claude(profile: Profile) -> dict:
    return {"model": profile.launch_model, "effort": profile.effort}


def _codex(profile: Profile) -> dict:
    return {"model": profile.launch_model, "config": [f"model_reasoning_effort={profile.effort}"],
            "output-last-message": "{launch_dir}/last-message.md"}


def _pi(profile: Profile) -> dict:
    # pi takes the thinking level as a ":<level>" suffix on the model.
    return {"model": f"{profile.launch_model}:{profile.effort}"}


def _grok(profile: Profile) -> dict:
    return {"model": profile.launch_model, "effort": profile.effort}


class Antigravity:
    executable = "agy"
    defaults: ClassVar[dict] = {}

    @staticmethod
    def worker(profile: Profile) -> CommandWorker:
        flags = profile.flags
        unknown = flags.keys() - {"mode", "sandbox", "allowed-commands", "_env", "_track_native_session"}
        if unknown:
            raise ValueError(f"unsupported Antigravity profile flags: {', '.join(sorted(unknown))}")
        suffix = f"-{profile.effort}"
        model = profile.launch_model.removesuffix(suffix) + suffix
        worker = agy_worker(model, mode=flags.get("mode"), sandbox=flags.get("sandbox", True),
                            effort=profile.effort, track_native_session=flags.get("_track_native_session", False))
        argv = worker.argv
        if "allowed-commands" in flags:
            commands = flags["allowed-commands"]
            if not isinstance(commands, list) or not all(isinstance(c, str) and c for c in commands):
                raise ValueError("allowed-commands requires a list of command prefixes")
            settings = {"permissions": {"allow": [f"command({c})" for c in commands]}}
            argv = (argv[0], "--settings", json.dumps(settings), *argv[1:])
        return replace(worker, argv=argv, name=profile.harness,
                       env={str(k): str(v) for k, v in flags.get("_env", {}).items()})

    @staticmethod
    def model_used(launch: LaunchRecord) -> str | None:
        model = parse_evidence("agy", stdout(launch)).get("reported_model")
        return model if isinstance(model, str) else None


def stdout(launch: LaunchRecord) -> str:
    path = Path(launch.launch_dir) / "stdout.log"
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""


def _models(values: set[str]) -> str | None:
    """One recorded model, or every recorded model joined, so a mixed launch shows as such."""
    return ", ".join(sorted(values)) or None


def _claude_model(launch: LaunchRecord) -> str | None:
    """Claude Code's result event lists the models used under `modelUsage`."""
    evidence = parse_evidence("claude", stdout(launch))
    usage = evidence.get("model_usage")
    if isinstance(usage, dict) and usage:
        return _models(set(usage))
    reported = evidence.get("reported_model")
    return reported if isinstance(reported, str) else None


def _codex_model(launch: LaunchRecord) -> str | None:
    """codex writes `payload.model` on its turn_context events in the session file under ~/.codex/sessions."""
    session = parse_evidence("codex", stdout(launch)).get("session_id")
    if not isinstance(session, str):
        return None
    models = set()
    for path in (Path.home() / ".codex" / "sessions").rglob(f"*{session}*.jsonl"):
        for line in path.read_text(errors="replace").splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            value = event.get("payload") if isinstance(event, dict) else None
            if isinstance(value, dict) and isinstance(value.get("model"), str):
                models.add(value["model"])
    return _models(models)


def _pi_model(launch: LaunchRecord) -> str | None:
    """pi's assistant `message_end` events carry the model that answered."""
    evidence = parse_evidence("pi", stdout(launch))
    model = evidence.get("served_model") or evidence.get("reported_model")
    return model if isinstance(model, str) else None


HARNESSES = {
    "claude-code": Harness("claude", {
        # Keep completion/model evidence without duplicating the persisted session trace.
        "print": True, "output-format": "json",
        # Print mode ends the run when background tasks are still alive after
        # 600 s; "0" disables that ceiling (mdflow's claude adapter).
        "_env": {"CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS": "0"},
    # Workjig's Claude parser accepts a single result record as well as a stream.
    }, _claude, "claude-stream-json", _claude_model),
    "codex": Harness("codex", {"_subcommand": "exec", "json": True}, _codex, "codex-json", _codex_model),
    # Pi accepts one comma-separated value after --tools, not repeated --tools=name.
    "pi": Harness("pi", {"print": True, "mode": "json"}, _pi, "pi-json", _pi_model,
                  variadic_flags=VARIADIC_FLAGS - {"tools"}),
    "antigravity": Antigravity(),
    # Installed Workjig 0.7 has no Grok protocol. streaming-messages-json is
    # Claude-shaped JSONL, so classify it with claude-stream-json until the
    # dependency provides grok-messages-json. That reuse is not Claude
    # answering-model evidence, and native session tracking would bind Claude.
    "grok": Harness("grok", {
        "p": True, "output-format": "streaming-messages-json", "no-auto-update": True,
        "no-memory": True, "no-subagents": True, "disable-web-search": True,
    }, _grok, "claude-stream-json", _claude_model,
       native_session=False, answering_model_check=False),
}


def model_used(profile: Profile, launch: LaunchRecord, harnesses=HARNESSES) -> str | None:
    """The model the profile's harness recorded for `launch`, or None."""
    reader = harnesses[profile.harness].model_used
    return reader(launch) if reader else None
