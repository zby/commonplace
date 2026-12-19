# Design cases for the development skill

Questions and proposed tests from independent Astra 6.3 and Gemini 4 Neon
reviews, 2026-12-19. These are not adopted procedures or trial results.

## Route by the decision left open

Consider the same draft under different requests. A settled writing task or
specified edit belongs with [write](../../instructions/cp-skill-write/SKILL.md)
or [edit](../../instructions/cp-skill-edit/SKILL.md). Improving an established
note calls for [revision](../../instructions/cp-skill-automated-revision/SKILL.md).
Revision already offers a held rewrite and an interactive split. Which
requests can those operations satisfy without reopening the purpose or
choosing among materially different contributions?

[Multistage writing](../../instructions/cp-skill-write-multistage/SKILL.md)
can reconstruct an argument from sources. For an existing note it asks the
operator to settle which contribution they intend if several fit. If the
operator delegates that choice, development should make it. A need for
evidence alone does not distinguish the skills.

Test a workshop draft and a live note with a brief. Decide whether a bare
request without a draft belongs here. For a live note, distinguish applicable
brief items and earlier decisions from wording choices. Inspect passages that
cite the note: they show what readers rely on, not whether the claim is true.
Surface conflicts that require an operator decision, not a checklist asking
the operator to reconfirm every settled point.

## What would expose a bad recommendation?

| Case | What to check |
|---|---|
| One argument, several steps | Keep it together if the parts have no independent use. Three is not a target. |
| A mechanism and two independently useful applications | Explain who would retrieve each separately. Test whether a reader of one application can tell when it applies without reading the others. |
| A qualification negotiated in an earlier review | Revision must notice the dependency. Development may restate the limit, but moving it to note B while note A makes an unqualified claim still fails. Check existing citing passages against the proposed successors. |
| A more tractable thesis emerges | Does it answer the original question or quietly replace it? Identify what the narrower claim leaves unanswered. Repeat [KB orientation](../../instructions/orient-before-writing.md) and [source checks](../../instructions/guard-named-source-dependencies.md) where earlier checks no longer cover the claims. Distinguish missing evidence from contrary evidence. |
| Four useful treatments emerge | Try a coherent subset and name deferred work. Do not pack leftovers into note three. If no bounded set meets the purpose, report the scope conflict. Decide whether three is a hard limit or a point to seek permission. |
| Evidence refutes the thesis, or another note already does the job | Recommend no new note. Retain the decisive evidence or existing note, any surviving question and a proposed disposition of the draft. This does not authorize deletion. |

## One editorial decision, possibly several publication steps

A design worth testing: let one author take responsibility for the whole
set and a fresh reviewer assess it against the purpose and evidence. A vote
on prose quality cannot settle which of two different questions the work
should answer. Let the reviewer challenge the split as well as each note.
Keep a short account of where material commitments are satisfied, which
conflict with the evidence and which incoming references would need attention.
Show consequential exceptions up front; keep the detailed comparison optional.

Hold the exact recommendation separately from any plan to publish it. Walk
through partial approval, a change to one note after review, and a failure
while publishing the second note. Which claims, links and approvals need
rechecking? How would the operator know what changed and how to recover?

Compare leaving a workshop draft untouched with replacing, relocating or
[retiring a live note](../../instructions/retire-artifact.md). Account for
separate relocation and extraction commits, authority over citing notes and
briefs, and whether verification and connection metadata still apply. One
approval need not mean one Git commit. Can existing operations safely publish
the set without a new multi-file command?
