#!/usr/bin/env python3
"""Run one pi command for a Workjig launch and publish its results as launch outputs.

Workjig collects outputs from the launch's output directory when the process
exits. The experiment's prompts must not mention that directory, so this
wrapper does the publishing: it writes the last assistant message to --final
and copies the file the agent wrote in its workspace to the --collect target.

pi's JSON event stream passes through on stdout unchanged, so Workjig still
classifies the launch from pi's terminal event. Standard library only: Workjig
starts this file with plain `python3`.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def assistant_text(line: bytes) -> str | None:
    """The text of an assistant `message_end` event, or None for any other line."""
    try:
        record = json.loads(line)
    except ValueError:
        return None
    if not isinstance(record, dict) or record.get("type") != "message_end":
        return None
    message = record.get("message")
    if not isinstance(message, dict) or message.get("role") != "assistant":
        return None
    content = message.get("content")
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return ""
    return "".join(block.get("text", "") for block in content
                   if isinstance(block, dict) and block.get("type") == "text")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--final", required=True, type=Path, help="write the last assistant message here")
    parser.add_argument("--collect", nargs=2, type=Path, metavar=("SOURCE", "TARGET"),
                        help="copy SOURCE to TARGET when the agent wrote it")
    parser.add_argument("command", nargs=argparse.REMAINDER, help="-- followed by the pi command")
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("no command given")

    final = None
    # pi in print mode waits on an open stdin, so it gets none.
    process = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
    assert process.stdout is not None
    for line in process.stdout:
        sys.stdout.buffer.write(line)
        sys.stdout.buffer.flush()
        text = assistant_text(line)
        if text is not None:
            final = text
    returncode = process.wait()
    if returncode != 0:
        return returncode
    if final and final.strip():
        args.final.write_text(final, encoding="utf-8")
    if args.collect:
        source, target = args.collect
        if source.is_file() and not source.is_symlink():
            shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
