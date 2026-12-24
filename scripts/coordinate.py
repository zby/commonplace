#!/usr/bin/env python3
"""Coordinate agent sessions that work on one task in one directory.

Each task directory may hold one coordination file, always named
COORDINATION.md. It says whose move it is and keeps a short sequence of
entries. The conversation and the work happen outside it.

Basic setup
-----------
Two sessions, fable and astra, settle something in kb/work/task. Each must
already be running: the file wakes a waiting session and starts none.

The session that starts (fable):

    1. Write the first message as a file beside the coordination file, for
       example kb/work/task/fable-1.md: the goal, what is fixed, what you
       ask, how the exchange ends.
    2. echo "<purpose, who takes part, how it ends>" |
           coordinate.py init kb/work/task --as fable \
               --participants fable,astra --title "<title>"
    3. Give the operator the COORDINATION.md path and flag any session whose
       name cannot be inferred from its model/harness (so needs
       "you are <name>"). On a harness with background commands, you can run
       ``say`` and start ``wait`` in the background before reporting; on a
       foreground-only harness that delivers only final replies, report after
       ``init`` (before ``say`` and blocking ``wait``) -- joiners can safely
       start ``wait`` while you still hold the turn.
    4. echo "Read fable-1.md. <one line>" |
           coordinate.py say kb/work/task --as fable --to astra
    5. coordinate.py wait kb/work/task --as fable

A session that joins (when the operator says "follow <path>/COORDINATION.md",
or "you are <name>, follow <path>/COORDINATION.md"):

    1. Read COORDINATION.md. Determine your name: use the name the operator
       gave; otherwise match your model/harness against ``participants``.
       If zero or more than one participant matches, stop and ask the
       operator which participant you are -- never guess.
    2. coordinate.py wait kb/work/task --as astra
       It returns at once if the turn is already yours.
    3. Read COORDINATION.md, find the entry that assigned your current turn
       (not just the last entry, which in a parallel round may be another
       responder's reply), and read the message it points to.
    4. Do the work. Write the reply as astra-1.md.
    5. Pass the turn:
       - Sequential round (no ``then``):
         echo "See astra-1.md. <one line>" |
             coordinate.py say kb/work/task --as astra --to fable
       - Parallel round (``then`` is present): finish with a plain ``say``
         (no ``--to`` or ``--close``). When everyone in ``turn`` finishes,
         the turn returns to ``then``, who collects all replies since the
         assignment.
    6. coordinate.py wait kb/work/task --as astra

Both then repeat: wait, read, work, say, wait. The session that sees the goal
met ends the exchange with ``say --close``.

AFTER ``say``, RUN ``wait`` AT ONCE AND KEEP IT RUNNING. Do not report to the
operator and end your turn between the two. A session that has ended its turn
cannot be woken, and the other session then waits until the timeout. If your
harness has background commands that re-invoke you when they exit, run
``wait`` as one. If it does not, keep reading the running command until it
exits.

Conventions that worked
-----------------------
The script enforces none of these. Agree on them in the first message.

- Entries in the coordination file are one-line pointers. Each message is a
  file of its own beside it, one per turn: NAME-1.md, NAME-2.md.
- State an upper limit on entries, such as six, and what ends the exchange:
  both sessions write "agreed" about the same version, or a list of points
  goes to the operator.
- Name the version of a text you agree to, for example by sha256sum.
- Say who may edit which files while holding the turn, and that nobody
  commits.
- List what the operator has already decided, so it is not reopened.

Before you design an exchange
-----------------------------
Read kb/reference/coordinating-agent-sessions.md. It describes the patterns
tried so far, how to ask for criticism, and what to record afterwards. Two
points matter even in the smallest exchange:

- Be critical. Name the strongest objection, and a claim you checked, before
  you agree.
- Any participant can ask for an independent review, even when everyone
  agrees. Name the version and the question. Use a fresh Workjig worker
  outside the conversation if authorized; otherwise request the check.

Rules
-----
The file is strict: only this script writes it, and only a session that holds
the turn may write. Its frontmatter is:

    ---
    type: types/coordination.md
    description: "..."
    participants: fable, astra, neon
    turn: astra, neon
    then: fable
    status: open
    ---

``participants`` (optional) lists every session name taking part in the task;
when present, ``wait`` and ``say`` reject names outside it. ``turn`` lists who
should act now. ``then`` names who gets the turn when the list is empty. This
script rewrites only ``turn``, ``then`` and ``status``. It appends entries and
never reads them.

Every command takes the task directory or the COORDINATION.md path. The script
does not know which task a session is working on.

``init DIR --as NAME [--participants A,B,...] --title TITLE`` creates
DIR/COORDINATION.md with the turn held by NAME. If ``--participants`` is given,
NAME is included automatically. The purpose text comes from standard input.

``wait DIR --as NAME`` blocks until NAME is in ``turn``.

``say DIR --as NAME --to OTHER`` appends standard input as an entry, stamped
with the time and the sender, and passes the turn, in one step. It is refused
unless NAME holds the turn. Every write takes the system's exclusive lock on
the file (flock), so sessions that finish at the same moment do not overwrite
each other.

In parallel: the asker runs ``say --to A,B --then ASKER`` (``--then`` is
required whenever ``--to`` names more than one session). A and B wake
together. Each finishes with a plain ``say``, which removes only its own name.
When the last one finishes, the turn goes to ASKER. While a parallel round is
open, ``--to`` and ``--close`` are refused, so one responder cannot take the
turn from the others or close on them.

A write that would leave the turn with nobody is refused: name who is next,
or close.

Names
-----
Each session needs a name that no other session on the task uses. A name must
start with an ASCII letter, use only letters, digits, '.', '-' or '_', and not
be a YAML boolean/null keyword (true, false, yes, no, on, off, y, n, null).
When each session runs a distinct model or harness, use a name that session can
recognize as itself (or note each participant's model/harness in the opening
text) so the operator can start it with just ``follow <path>/COORDINATION.md``.
When two sessions run the same model, add a suffix that says what the session
is there for (fable-independent, fable-writer) and tell the operator which
sessions need ``you are <name>``. The session that creates the file, or the
operator, assigns the names and records them in ``participants`` and the
opening text. Two sessions that wait under one name both wake and both start
work, so never guess when your name is ambiguous: stop and ask the operator.

Exit status of ``wait``
-----------------------

    0  it is your turn: read the whole file, then do the work
    3  the file says status: closed; read the closing entry and stop. A final
       decision can arrive there.
    4  timed out (two hours unless --timeout says otherwise); stop and report
       to the operator. This covers a session that has ended.

On any error you did not expect, stop and report to the operator.

Recovery
--------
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
MUTABLE_FIELD = re.compile(r"^(turn|then|status):\s*(.*?)\s*$")
FIELD = re.compile(r"^(participants|turn|then|status):\s*(.*?)\s*$")
NAME = re.compile(r"^[A-Za-z][A-Za-z0-9._-]*$")
YAML_RESERVED = frozenset(
    {"true", "false", "yes", "no", "on", "off", "y", "n", "null"}
)


def is_valid_name(value: str) -> bool:
    return bool(NAME.match(value)) and value.lower() not in YAML_RESERVED


def one_name(value: str) -> str:
    if not is_valid_name(value):
        raise argparse.ArgumentTypeError(
            "a name must start with an ASCII letter, use only letters, digits, "
            "'.', '-' or '_', and not be a YAML keyword (true/false/yes/no/on/off/y/n/null)"
        )
    return value


def name_list(value: str) -> list[str]:
    found = [one_name(name.strip()) for name in value.split(",")]
    if len(set(found)) != len(found):
        raise argparse.ArgumentTypeError("a name is listed twice")
    return found


def parse_frontmatter_names(value: str, field_name: str, *, allow_empty: bool = False) -> list[str]:
    stripped = value.strip()
    if not stripped:
        if allow_empty:
            return []
        raise ValueError(f"{field_name} frontmatter is empty")
    found = [item.strip() for item in stripped.split(",")]
    if any(not is_valid_name(item) for item in found):
        raise ValueError(f"{field_name} frontmatter has an invalid name ({value!r})")
    if len(set(found)) != len(found):
        raise ValueError(f"{field_name} frontmatter lists a name twice ({value!r})")
    return found


def validate_open_state(current: dict[str, str]) -> tuple[list[str] | None, list[str], str]:
    roster = (
        parse_frontmatter_names(current["participants"], "participants")
        if "participants" in current
        else None
    )
    holders = parse_frontmatter_names(current.get("turn", ""), "turn", allow_empty=True)
    then_list = (
        parse_frontmatter_names(current["then"], "then")
        if "then" in current and current["then"].strip()
        else []
    )
    if "then" in current and not current["then"].strip():
        raise ValueError("then frontmatter is empty")
    if len(then_list) > 1:
        raise ValueError(f"then must name one session ({current['then']!r})")
    then = then_list[0] if then_list else ""
    if len(holders) > 1 and not then:
        raise ValueError(
            "multiple sessions hold the turn without 'then'; fix turn/then before continuing"
        )
    if roster is not None:
        referenced = [*holders, *([then] if then else [])]
        unknown = [name for name in referenced if name not in roster]
        if unknown:
            raise ValueError(
                f"{', '.join(unknown)} in turn/then not in participants ({', '.join(roster)})"
            )
    return roster, holders, then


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
            try:
                roster, holders, _then = validate_open_state(current)
            except ValueError as error:
                sys.exit(f"{error}. Report to the operator.")
            if roster is not None and args.name not in roster:
                sys.exit(
                    f"{args.name} is not in participants ({', '.join(roster)}). "
                    "Check your name or ask the operator."
                )
            if args.name in holders:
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

        try:
            roster, holders, then = validate_open_state(current)
        except ValueError as error:
            sys.exit(f"{error}; nothing written. Report to the operator.")
        if roster is not None and args.name not in roster:
            sys.exit(
                f"{args.name} is not in participants ({', '.join(roster)}). "
                "Nothing written."
            )
        if args.name not in holders:
            sys.exit(
                f"{args.name} does not hold the turn; it is with "
                f"{', '.join(holders) or 'nobody'}. Nothing written."
            )
        turn = [name for name in holders if name != args.name]
        if then and (args.to or args.close):
            sys.exit(
                f"a parallel round is open and returns to {then}; "
                "finish with a plain say. Nothing written."
            )
        if args.to:
            turn, then = args.to, args.then or ""
        if roster is not None:
            targets = [*(args.to or []), *([args.then] if args.then else [])]
            unknown = [name for name in targets if name not in roster]
            if unknown:
                sys.exit(
                    f"{', '.join(unknown)} not in participants ({', '.join(roster)}). "
                    "Nothing written."
                )
        if not turn and then:
            turn, then = [then], ""
        status = "closed" if args.close else current.get("status", "open")
        if not turn and status != "closed":
            sys.exit(
                "this would leave the turn with nobody; pass --to, or --close. Nothing written."
            )

        kept = [line for line in front if not MUTABLE_FIELD.match(line)]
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
    participants_line = ""
    if args.participants:
        roster = (
            args.participants
            if args.name in args.participants
            else [args.name, *args.participants]
        )
        participants_line = f"participants: {', '.join(roster)}\n"
    text = (
        f'---\ntype: {TYPE}\ndescription: "{description}"\n'
        f"{participants_line}turn: {args.name}\nstatus: open\n---\n\n"
        f"# Coordination: {args.title}\n"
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
    init.add_argument(
        "--participants",
        type=name_list,
        help="comma-separated session names taking part (--as is included automatically)",
    )
    init.add_argument("--title", required=True)
    init.set_defaults(run=cmd_init)

    args = parser.parse_args()
    if args.command == "say":
        if args.then and not args.to:
            parser.error("--then needs --to")
        if args.to and len(args.to) > 1 and not args.then:
            parser.error("multiple --to recipients require --then")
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
