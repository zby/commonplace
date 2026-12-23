---
gate_id: prose/riddle-and-suspense
name: Riddle and suspense
description: "A passage makes readers puzzle out what an example, comparison or calculation shows before telling them what to look for."
type: types/review-gate.md
lens: prose
watches: [body]
staleness: changed
depth: 4
---

## Failure mode

A passage withholds its point while asking the reader to interpret details.
The main claim can be clear and a later paragraph can still read like a
riddle. A teaser such as “One case made the difference clear” does not tell
the reader which difference matters.

## Test

Read the whole body in order. At each teaser, question sequence, analogy,
worked example or comparison, ask: **What does the reader already know to
look for?** Check the heading and preceding text. If the reader must guess
which details matter, work out a result or read ahead to discover why the
case is here, identify the point the passage delays or leaves implicit.

Do not require every paragraph to start with a conclusion. A question
answered directly, a genuinely open question, or a derivation whose purpose
is clear is not a riddle. Allow a deliberate delay when the text gives the
reader a reason to try first, as in an exercise that asks for a prediction
before showing the result. A rhetorical “Can you guess?” alone supplies no
such reason. Judge what the reader sees, not the author's presumed intent.
A buried thesis or reversed section order alone does not qualify: identify
the puzzle the reader has to solve.

Report **WARN** for each distinct instance. Quote the setup, state what the
reader must infer and suggest the shortest lead-in that gives the point
before the details. Preserve qualifications. If the text supports no single
reading, ask for clarification rather than supplying a conclusion.

Report **PASS** if no passage withholds its point in this way.

## Example (fail)

Midway through a note about review costs: “One pair of reviews tells the
story. Both returned a pass. One reviewer opened five of the twelve sources.
The other opened twelve. What couldn't we tell from the verdict?”

WARN: the reader must infer that identical verdicts can hide unequal coverage.

## Example (pass)

“Identical verdicts can hide unequal coverage. Both reviewers returned a
pass, but one opened only five of the twelve sources and the other opened
all twelve.”
