---
gate_id: prose/unmotivated-passage
name: Unmotivated passage
description: "A passage asks for sustained attention before the text has told the reader what it is for, what to take from it, or how it follows from the previous section."
type: types/review-gate.md
lens: prose
watches: [body]
staleness: changed
reading-scope: linked-files
depth: 4
---

## Failure mode

An extended example, case, or quotation begins before the reader knows what
question it answers or what difference to watch for.

## Test

Read the body once, in order, as the reader the artifact addresses. Do not
read ahead.

- Before an extended example, case, or quotation, does the reader know what
  question it answers or what difference to watch for?

**Length rule:** When flagging an unmotivated passage, ask for one bridging
clause or question—not a multi-sentence preamble.

Report **WARN** for each distinct instance. Quote the first words of the
passage, state which question the reader cannot answer at that point, and
say where in the text the answer appears, or that it does not. Suggest the
shortest addition or move that supplies it (one bridging clause or question).

Report **PASS** if every extended example, case, or quotation is preceded by
what it is for, or if the artifact contains no extended example, case, or
quotation.
