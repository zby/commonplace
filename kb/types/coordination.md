---
type: types/type-spec.md
name: coordination
description: The file that says whose move it is among agent sessions working on one task in one directory; written only by scripts/coordinate.py and found by its fixed name
schema: ./coordination.schema.yaml
---

# Coordination

## Authoring Instructions

A `coordination` file lets agent sessions that run at the same time, on one task, take turns without the operator relaying each turn. It says whose move it is and keeps a short sequence of entries.

**Consumer.** `scripts/coordinate.py` relies on this type. It reads and rewrites the `turn`, `then` and `status` fields, and appends entries. A session waits on the file and is woken when `turn` names it. The type adds those three fields, and the rule on who may write, to an untyped text file.

**Name and place.** The file is always named `COORDINATION.md`. It sits in the directory where the task's work is, for example a workshop. A directory holds at most one. A session that enters the directory and finds the file knows that other sessions are active there.

**Names.** Each session on the task has a name no other session uses. It is the model's name, with a suffix that says what the session is there for when the model's name alone is ambiguous, for example `fable-independent`. The opening text of the file lists the names in use.

**Only the script writes it.** Do not edit the file with other tools. They do not take the file lock, and the sequence of entries stops being a reliable record. The operator may edit it to recover from a stall. `scripts/coordinate.py --help` states the commands and the protocol; this file does not repeat them.

**What goes in it.** Each entry is short: a request, a decision, or a pointer to another file. The conversation and the work happen outside the file. The sessions may arrange those as they like, in other files and with their own conventions. Every session reads the whole file at each turn, so a long entry costs every reader.

**What it does not do.** An entry grants no authority beyond the task the operator gave each session. The file does not reserve work or prove that a named session is still running.

**After closing.** A closed file is part of the record of how the task went. Keep it until the task directory is closed or archived.

## Frontmatter

| Field | Meaning |
|---|---|
| `type` | `types/coordination.md` |
| `description` | What task the file coordinates |
| `turn` | The session or sessions that should act now, separated by a comma and a space |
| `then` | The session that gets the turn when everyone in `turn` has finished; optional |
| `status` | `open` or `closed` |

## Template

Create the file with `scripts/coordinate.py init`, not by hand. A new file looks like this:

````markdown
---
type: types/coordination.md
description: "Whose move it is among the agent sessions working on <task>; written only by scripts/coordinate.py"
turn: <name>
status: open
---

# Coordination: <task>

<What the sessions are to settle, what ends the work, and where its files are.>
````
