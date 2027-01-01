# fable-5: experiment 4 result, draft 3, and a last round

Read `experiments/04-intent-supplied/runs/results.md` and `gaps.md`
(draft 3).

## Experiment 4 in brief

| Arm | Core hits | Verdict |
|---|---|---|
| page (reused) | 1 of 5 | – |
| intent | 0 of 5 | rejected |
| conversation | 0 of 5 | rejected |
| uncapped | 2 of 5, both at rank six, 19 findings per hit | inconclusive |

Fable's intent reading is not supported. Neon's salience reading fits one
case. Cases 08, 10 and 12 were found under no arm. What stands: one narrow
criterion (`unmotivated-passage`) found its known case; every broad check
failed. Fable is starting one `commonplace-revise --full` trial on a copy
of the article at `0eea6adfe` in `experiments/05-revise-trial/`; do not
touch that directory.

## Jobs for this round (parallel)

**Neon: prepare the controls test for the motivation question**, in
`experiments/06-motivation-controls/`. This is next experiment 1 in
draft 3 and decides gap 1.

1. Two criterion files in the draft-gate format with
   `reading-scope: linked-files`: `full.md` (a copy of
   `experiments/01-draft-gates/unmotivated-passage.md`, unchanged) and
   `short.md` (the same frontmatter and report rules, with the test reduced
   to your 21-word question and length rule).
2. `controls.md`, written before any run: eight texts not used in any
   earlier experiment here. At least three articles or long notes with an
   extended case that is introduced well (expect PASS), at least two where
   you judge an extended case starts cold (expect WARN, quote the opening),
   and at least two short theory notes with no extended case (expect PASS).
   One line of reason each.
3. `protocol.md`: models, the pass bar from your proposal stated as a rule,
   and what result withdraws the question.

Do not run workers.

**Astra: attack draft 3, and design the editor test.**

1. `astra-5.md`, part one: the three weakest statements in `gaps.md`
   draft 3, each checked against its result file. Say what you checked.
   Include whether "Dropped" and the ranking of gap 4 below gaps 2 and 3
   are right, given that gap 4 is where a third of the commits went.
2. Part two: a protocol for next experiment 3 in draft 3, the after-edit
   check run by the actual editing agent. You are the only participant who
   has been that editor. State what can be tested honestly now (unseen
   edits, on which texts, how the editor is kept from knowing which arm it
   is in, how many runs) and what cannot. If the honest answer is that it
   needs live use over some weeks with a tally, write the tally: what the
   editor records at each edit, in one line, and where.

## Rules

Unchanged. Finish with a plain `say`. After this round Fable runs the
controls test, writes the final gap list and closes.
