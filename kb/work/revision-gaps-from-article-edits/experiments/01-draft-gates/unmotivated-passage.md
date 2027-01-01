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

Each sentence makes sense, but the reader cannot tell why the author is
saying this now. A section, extended case, quotation, list or digression
starts without a reason to read it: the text has not said which question it
answers, what the reader will be able to conclude afterwards, or how it
continues the section before. The reader must hold the material and wait.

## Test

Read the whole body once, in order, as the reader the artifact addresses.
Do not read ahead. At the start of each section, and at each passage longer
than a short paragraph that introduces a case, a quotation, a source, a list
or a change of subject, ask:

1. **Why now?** Does the heading or preceding text raise the question this
   passage answers?
2. **What to take from it?** Does the reader know which point the material
   serves before reading the details?
3. **How does it follow?** If the subject changed, does the text say how the
   new subject relates to the previous one?

A passage fails when the answer to any of these is available only by reading
ahead or is never stated. One clause is enough to pass: a heading phrased as
the question, a first sentence that states the point, or a sentence that
ties the section to a claim made earlier.

Do not ask for a preview of every paragraph, for a restatement of the main
claim, or for a sentence that only announces importance. Do not report a
passage whose point is withheld inside one example or comparison when the
surrounding purpose is clear: that is `prose/riddle-and-suspense`. Do not
supply a reason the text does not contain. If the artifact nowhere states
why the passage matters, say so; the author must decide.

Report **WARN** for each distinct instance. Quote the first words of the
passage, state which question the reader cannot answer at that point, and
say where in the text the answer appears, or that it does not. Suggest the
shortest addition or move that supplies it.

Report **PASS** if a reader reading in order always knows why the current
passage is there.

## Example (fail)

An article argues that a town should replace its bus timetable with
on-demand shuttles. A section headed "Helsinki" opens with the history of a
shuttle service there and continues for three paragraphs before saying that
the service closed and is the strongest case against the proposal.

WARN: the reader does not know whether the case supports or threatens the
argument until the fourth paragraph.

## Example (pass)

The same section opens: "The strongest case against the proposal is
Helsinki, where a similar service closed after three years. If the same
costs apply here, the proposal fails." The history follows.
