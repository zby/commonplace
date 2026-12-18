#!/usr/bin/env python3
"""Coordinate agent sessions that work on one task in one directory.

Each task directory may hold one coordination file, always named
COORDINATION.md, so a session entering the directory finds it. The file says
whose move it is and keeps a short sequence of entries. The conversation and
the work happen outside it, in whatever files and conventions the agents
arrange. Entries are short: a decision, a request, a pointer to a file.

The file is strict: only this script writes it, and only a session that holds
the turn may write. Its frontmatter is:

    ---
    type: types/coordination.md
    description: "..."
    turn: astra, neon
    then: fable
    status: open
    ---

``turn`` lists who should act now. ``then`` names who gets the turn when the
list is empty. This script reads and rewrites only ``turn``, ``then`` and
``status``. It appends entries and never reads them.

Every command takes the task directory. The script does not know which task a
session is working on.

    coordinate.py init DIR --as NAME --title TITLE < purpose.md

creates DIR/COORDINATION.md with the turn held by NAME.

    coordinate.py wait DIR --as NAME

blocks until NAME is in ``turn``. Then read the file and do the work.

    coordinate.py say DIR --as NAME --to OTHER < entry.md

appends an entry, stamped with the time and the sender, and passes the turn,
in one step. It is refused unless NAME holds the turn. Every write takes the
system's exclusive lock on the file (flock), so sessions that finish at the
same moment do not overwrite each other.

One after another: ``say --to OTHER``.

In parallel: the asker runs ``say --to A,B --then ASKER``. A and B wake
together. Each finishes with a plain ``say``, which removes only its own name.
When the last one finishes, the turn goes to ASKER. While a parallel round is
open, ``--to`` and ``--close`` are refused, so one responder cannot take the
turn from the others or close on them.

To end: ``say --close``.

A write that would leave the turn with nobody is refused: name who is next,
or close.

Names
-----
Each session needs a name that no other session on the task uses. Use the
model's name: fable, astra, neon. When that is ambiguous, because two sessions
run the same model, add a suffix that says what the session is there for:
fable-independent, fable-writer. The session that creates the
file, or the operator, assigns the names and writes them in the opening text.
Two sessions that wait under one name both wake and both start work.

The loop
--------
Every participant must already be running and told to wait on the file. The
file does not start a session.

1. One session runs ``init`` and lets it finish before the others start.
2. ``wait``. On exit 0, read the whole file, then do the work.
3. ``say``. Then ``wait`` again at once, unless you closed the file.
4. On exit 3, read the closing entry and stop. On exit 4, or any error you
   did not expect, stop and report to the operator.

A final decision can arrive in the closing entry.

Exit status of ``wait``:

    0  it is your turn
    3  the file says status: closed; stop
    4  timed out (two hours unless --timeout says otherwise); stop and report
       to the operator. This covers a session that has ended.

Do not edit the file with other tools. They do not take the lock, and the
record stops being trustworthy. The operator may edit it to recover from a
stall, for example to hand the turn to someone else. Before such an edit, stop
any session that may still be writing, and check the file: a writer killed in
the middle of a write can leave it incomplete.

Waking on the file grants no authority beyond the task the operator gave.
"""

from __future__ import annotations

import argparse
import fcntl
import re
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

EXIT_TURN = 0
EXIT_CLOSED = 3
EXIT_TIMEOUT = 4
FILE_NAME = "COORDINATION.md"
TYPE = "types/coordination.md"
FIELD = re.compile(r"^(turn|then|status):\s*(.*?)\s*$")
NAME = re.compile(r"^[\w.-]+$")


def one_name(value: str) -> str:
    if not NAME.match(value):
        raise argparse.ArgumentTypeError(
            "a name is one word of letters, digits, '.', '-' or '_'"
        )
    return value


def name_list(value: str) -> list[str]:
    found = [one_name(name.strip()) for name in value.split(",")]
    if len(set(found)) != len(found):
        raise argparse.ArgumentTypeError("a name is listed twice")
    return found


def split(text: str) -> tuple[list[str], str]:
    """Return the frontmatter lines and everything after them."""
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        raise ValueError("the file does not start with frontmatter")
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return [item.rstrip("\n") for item in lines[1:i]], "".join(lines[i + 1 :])
    raise ValueError("the frontmatter is not closed")


def fields(front: list[str]) -> dict[str, str]:
    return {m.group(1): m.group(2) for line in front if (m := FIELD.match(line))}


def names(value: str) -> list[str]:
    return [name.strip() for name in value.split(",") if name.strip()]


def try_read(path: Path) -> dict[str, str] | str:
    """Read the fields without blocking. Return a reason when that fails."""
    try:
        with path.open("r", encoding="utf-8") as handle:
            try:
                fcntl.flock(handle, fcntl.LOCK_SH | fcntl.LOCK_NB)
            except BlockingIOError:
                return "another process holds the lock"
            return fields(split(handle.read())[0])
    except (OSError, ValueError) as error:
        return str(error)


def cmd_wait(args: argparse.Namespace) -> int:
    deadline = time.monotonic() + args.timeout
    while True:
        current = try_read(args.file)
        if isinstance(current, dict):
            if current.get("status") == "closed":
                print(f"closed: {args.file}")
                return EXIT_CLOSED
            if args.name in names(current.get("turn", "")):
                print(f"your turn, {args.name}: {args.file}")
                return EXIT_TURN
        if time.monotonic() >= deadline:
            if isinstance(current, dict):
                state = f"the turn is still with {current.get('turn') or 'nobody'}"
            else:
                state = f"the file could not be read ({current})"
            print(f"timed out; {state}. Stop and report to the operator.")
            return EXIT_TIMEOUT
        time.sleep(args.interval)


def cmd_say(args: argparse.Namespace) -> int:
    text = "" if sys.stdin.isatty() else sys.stdin.read().strip()
    with args.file.open("r+", encoding="utf-8") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        try:
            front, body = split(handle.read())
        except ValueError as error:
            sys.exit(f"{error}; nothing written. Report to the operator.")
        current = fields(front)
        if current.get("status") == "closed":
            sys.exit("the conversation is closed; nothing written")

        holders = names(current.get("turn", ""))
        if args.name not in holders:
            sys.exit(
                f"{args.name} does not hold the turn; it is with "
                f"{', '.join(holders) or 'nobody'}. Nothing written."
            )
        turn = [name for name in holders if name != args.name]
        then = current.get("then", "")
        if then and (args.to or args.close):
            sys.exit(
                f"a parallel round is open and returns to {then}; "
                "finish with a plain say. Nothing written."
            )
        if args.to:
            turn, then = args.to, args.then or ""
        if not turn and then:
            turn, then = names(then), ""
        status = "closed" if args.close else current.get("status", "open")
        if not turn and status != "closed":
            sys.exit(
                "this would leave the turn with nobody; pass --to, or --close. Nothing written."
            )

        kept = [line for line in front if not FIELD.match(line)]
        new = [f"turn: {', '.join(turn)}"] if turn else []
        if then:
            new.append(f"then: {then}")
        new.append(f"status: {status}")
        stamp = datetime.now(UTC).strftime("%Y-%m-%d %H:%M:%SZ")
        target = "closed" if status == "closed" else "turn now with " + ", ".join(turn)
        entry = f"## {stamp} · {args.name} · {target}\n"
        if text:
            entry += "\n" + text + "\n"
        body = body.rstrip("\n") + "\n\n" + entry
        handle.seek(0)
        handle.truncate()
        handle.write("---\n" + "\n".join(kept + new) + "\n---\n" + body)

    print("closed" if status == "closed" else f"turn passed to {', '.join(turn)}")
    return 0


def cmd_init(args: argparse.Namespace) -> int:
    purpose = "" if sys.stdin.isatty() else sys.stdin.read().strip()
    description = (
        f"Whose move it is among the agent sessions working on {args.title}; "
        "written only by scripts/coordinate.py"
    ).replace('"', "'")
    text = (
        f'---\ntype: {TYPE}\ndescription: "{description}"\n'
        f"turn: {args.name}\nstatus: open\n---\n\n# Coordination: {args.title}\n"
    )
    if purpose:
        text += "\n" + purpose + "\n"
    with args.file.open("x", encoding="utf-8") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        handle.write(text)
    print(f"created {args.file}; the turn is with {args.name}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = parser.add_subparsers(dest="command", required=True)

    wait = sub.add_parser("wait", help="block until the caller is named in turn")
    wait.add_argument("file", type=Path, metavar="DIR", help="the task directory")
    wait.add_argument(
        "--as", dest="name", type=one_name, required=True, help="the caller's name"
    )
    wait.add_argument(
        "--timeout", type=float, default=7200, help="seconds; default two hours"
    )
    wait.add_argument(
        "--interval", type=float, default=2, help="seconds between checks"
    )
    wait.set_defaults(run=cmd_wait)

    say = sub.add_parser(
        "say", help="append standard input and pass the turn, under a lock"
    )
    say.add_argument("file", type=Path, metavar="DIR", help="the task directory")
    say.add_argument(
        "--as", dest="name", type=one_name, required=True, help="the caller's name"
    )
    say.add_argument(
        "--to",
        type=name_list,
        help="who acts next; several names separated by commas act in parallel",
    )
    say.add_argument(
        "--then",
        type=one_name,
        help="with --to: the one session that gets the turn when all have finished",
    )
    say.add_argument("--close", action="store_true", help="end the conversation")
    say.set_defaults(run=cmd_say)

    init = sub.add_parser(
        "init", help="create the coordination file; purpose text on standard input"
    )
    init.add_argument("file", type=Path, metavar="DIR", help="the task directory")
    init.add_argument(
        "--as",
        dest="name",
        type=one_name,
        required=True,
        help="who holds the first turn",
    )
    init.add_argument("--title", required=True)
    init.set_defaults(run=cmd_init)

    args = parser.parse_args()
    if args.command == "say":
        if args.then and not args.to:
            parser.error("--then needs --to")
        if args.close and (args.to or args.then):
            parser.error("--close cannot be combined with --to or --then")
        if args.to and args.then and args.then in args.to:
            parser.error("--then names a session that is also in --to")
    if args.file.name != FILE_NAME:
        if not args.file.is_dir():
            sys.exit(f"{args.file} is not a directory")
        args.file = args.file / FILE_NAME
    if args.command == "init":
        if args.file.exists():
            sys.exit(f"{args.file} already exists")
        return args.run(args)
    if not args.file.exists():
        sys.exit(f"{args.file} does not exist")
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
