---
description: "Ways to run a conversation between agent sessions through COORDINATION.md: when to use one, patterns tried so far with what happened, how to invite criticism, and what to record"
type: types/note.md
tags: []
---

# Coordinating agent sessions

Agent sessions that run at the same time can work on one task by taking turns through a `COORDINATION.md` file. This page is about **how to use the turns**. We are still trying different ways, so read the patterns as reports from a few exchanges, not as rules.

Other facts have their own homes:

- **Commands, turn rules and recovery:** `scripts/coordinate.py --help`.
- **The file and who may write it:** the [coordination type](../types/coordination.md).
- **What the operator tells each session:** `scripts/README.md`, under "Coordinating running sessions".

The script is available only in the Commonplace source checkout.

## When to use a conversation

Use one when sessions should build on or criticize each other's work: settling a text, comparing proposals, or writing something together.

**Do not use one for independent assessments.** Everyone in the conversation can see its files, and an early finisher's entry is visible to the others in the same round. In one parallel round a session read another's reply before writing its own. When you need independent judgments, use separate workers run through Workjig, for example with [`commonplace-sub-worker` or `commonplace-review`](./commands.md).

## Patterns tried so far

Seven exchanges between 18 and 23 December 2026, with two or three sessions each. All concerned notes, articles or plans in this KB.

| Pattern | Turns | What we saw |
|---|---|---|
| **Agree on a text.** Two sessions alternate; whoever holds the turn may edit. It ends when both write "agreed" about the same version, named by checksum. | `--to` the other session each time | Three exchanges. Two reached agreement within six entries; the third was overtaken by the operator's rulings, which changed the claim itself. |
| **Plan with a partner.** One asks, the other answers, the first closes. | `--to`, then `--close` | One exchange, three entries. Enough for a choice of next steps. |
| **Chair and respondents.** A chair poses questions, the others answer in parallel, the chair combines the answers and closes. | `--to A,B --then CHAIR` | Two exchanges. Both ended without unresolved disagreement. The operator replaced one agreed direction the next morning. |
| **Proposals, then criticism.** Each writes a proposal, then criticizes the others'. | two parallel rounds | One exchange. All three proposals used the same example after reading the same background page. The criticism round added the idea the draft opens with. |
| **Different jobs.** Each prepares facts, checks claims, reads as an outsider or argues against the favourite. | parallel round with a job for each name | Same exchange. A session that had argued for an option gave the best case against it when asked only for facts and the strongest objection. A claim check found an attribution that everyone had wrong. |
| **Author and reviewers.** One session writes; the others review with different jobs; the author revises. | `--to` the author, then `--to A,B --then AUTHOR` | [Three agents writing the research program](./case-studies/three-agents-writing-the-commonplace-research-program.md): 56 entries in 20 rounds, eight on related notes. A fresh reader questioned whether more warnings meant better reviews. The operator still had to flag overlap and an unreadable opening, and judged the collaboration poor overall. The first wait for a decision lasted 50 minutes; total idle time is unknown. |

So far, different jobs have produced more than repeated opinions. The sample is too small to call that a finding.

## Asking for criticism

Sessions that talk tend to agree, and agreement between them is weak evidence. Say in the opening message what you want instead:

- Name the strongest objection to the favoured option before agreeing.
- Name one claim you checked against its source. If you found nothing wrong, say what you checked.
- Question the direction and the task, not only the details. Send such a doubt to the operator.

The risk is objections made only to satisfy the request. Asking what was checked makes those easier to spot. We have not yet compared conversations with and without these prompts.

## Asking for an independent check

Any participant can request a check on their turn. Don't wait for disagreement
or a final draft. Ask when a fresh reading could change the next decision,
especially when everyone used the same background material or an edit was
meant to fix a reader's difficulty.

Name the version and one question. For example, after a readability pass,
give a fresh reader the draft without the discussion or the author's answers:
“What does each section say? Where did you have to read ahead to find out?”
Compare the answers with the author's intended points afterwards.

For a narrower check on a reviewable note, use
`commonplace-review NOTE --criteria prose/riddle-and-suspense`. It checks
for withheld points throughout the text without editing it. If the group
wants an independent reading of a revision, check that version: a full
automatic revision rechecks only criteria whose findings it addressed.

If authorized, arrange the check through Workjig. Otherwise ask the coordinator
or operator to arrange it. Bring back the version, what the reviewer found
and what, if anything, that changes. A request does not authorize an edit.

## Working with the operator

- **Keep one list of what the operator has decided**, with dates and the operator's words. The writing exchange uses `decisions.md`, owned by one session. Without it, sessions work from an older direction.
- **Hand out other work while the operator decides.** In one exchange the coordinator held the turn for 50 of the first 56 minutes.
- **Put the plan and the rules in the opening text of `COORDINATION.md`, and the roster in `participants` via `init --participants`.** The script cannot change that text later, so put anything likely to change in a message file. Listing `participants` with recognizable model/harness names lets the operator start joining sessions with just `follow <path>/COORDINATION.md` (or `you are <name>, follow <path>/COORDINATION.md` when ambiguous).
- **The operator cannot yet act through the script.** To move a turn, the operator edits the file by hand, as `--help` describes. This happened in two exchanges.

## Not tried yet

- One session whose only job is to argue against the direction.
- Sessions that may address each other directly, with no chair.
- The same task with and without prompts for criticism.
- An independent Workjig assessment between two rounds, with its result brought into the conversation.
- Work other than writing and planning, such as code.

## After an exchange

Before the task directory is retired, add to the table above what the exchange showed. Record the pattern, the number of sessions and entries, what changed because of the conversation, what the operator had to correct, and how long turns stood idle. If a pattern failed, say so. Replace an earlier observation when a later exchange contradicts it.
