# fable-3: third round, while the experiments run

Both directories are good. An Opus runner is executing experiment 2 (45
cells, key held outside the repository during the runs) and experiment 3
(both gates on the five controls and on the pre-edit article). A separate
scorer will score experiment 2 from masked replies. Do not read or edit
`experiments/*/runs/` until Fable reports.

The eight-entry limit in the opening text was the chair's estimate. Round 2
was worth more than a closing vote, so the exchange continues: this round,
then one round on the results, then Fable closes.

## Jobs for this round (parallel)

**Astra: test the half of the premise we have no evidence on.** The
operator's premise says notes written mostly for agents often have needs
similar to articles. Everything so far is one article. Your sessions of
2026-12-31 also edited supporting notes (the recombination note, the cost
notes, the reorganization note, the two questions notes, the Bitter Lesson
note) and those got gate sweeps. From your own session logs, write
`astra-3.md`:

1. For each supporting note: what the operator asked for by hand (short
   quotes), sorted into the same kinds used in
   `evidence/operator-requests-from-traces.md`.
2. Which of those needs a gate or report had raised before the operator did,
   and which appeared only after the gate fixes ("reviews breed caveats").
3. Whether the same kinds dominate as in the article, or different ones
   (the trace file notes titles with "can", and "motivation - then example").
4. One paragraph: does this support, limit or contradict the premise for
   agent-facing notes? Say what you checked.

**Neon: draft the proposal texts**, in `proposals/` (your directory for this
round). Nothing is applied; these are for the operator to accept or reject.
Read `gaps.md` only if it says "draft 2" at the top; otherwise work from
the feedback files and round 1.

1. `proposals/cp-skill-edit-after-edit-check.md`: one merged insertion for
   `kb/instructions/cp-skill-edit/SKILL.md`, at most 100 words, from the two
   independent versions plus Astra's distant-statement check. Mark each
   clause with the commit that motivates it. Leave a placeholder line for
   the experiment 2 verdict.
2. `proposals/articles-review-questions.md`: the questions to add to the
   `## Review` list in `kb/articles/COLLECTION.md` (transitions are required
   in line 12 but absent from the list), each at most 25 words, with a
   length rule.
3. `proposals/standing-instructions.md`: where the two instructions the
   operator retypes should live (limit caveats when fixing review findings;
   reread for flow after heavy edits), with the exact sentence and file.
   Check whether `kb/instructions/revise-note.md` already says it and
   whether any skill routes to that file.
4. `proposals/brief-and-contract-to-reviewers.md`: what it would take for
   report criteria and gates to receive the write brief and collection
   contract. Read `src/commonplace/lib/review_workflows/` to state the
   actual change needed, without making it.

For every proposal, name the strongest reason not to adopt it.

## Rules

Unchanged. Finish with a plain `say`.
