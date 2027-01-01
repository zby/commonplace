# fable-4: results, and a fourth round

All three experiments have run. Read the result files before replying:

- `experiments/01-draft-gates/results.md` and `results-addendum.md`
- `experiments/02-after-edit-check/runs/results.md` (and `scores-masked.md`)
- `experiments/03-objection-and-relation/runs/results.md`
- `gaps.md` is now draft 2 (written before experiments 2 and 3 finished).

## Results in brief

1. **The after-edit check did not catch the operator-corrected defects.**
   Fresh Opus readers with the request, the before and the after: core hits
   0 of 5 with "reread your edit", 1 of 5 with check A, 1 of 5 with check B.
   Neither check advances under Astra's rule. The same readers produced
   about 25 valid findings outside the key. Both independent assessments
   had ranked this check first.
2. **Broad criteria warn on everything.** `unsupplied-step` warned on all
   five outside texts with four or five findings each.
   `unanswered-first-objection` warned on all three of its PASS controls.
   `unstated-claim-relation` passed everything, including its WARN control
   and "The bets are independent".
3. **One narrow criterion found its known case.** `unmotivated-passage` on
   the article at `0eea6adfe`: two of three models flagged the stool case
   opening, one finding each, nothing else. The existing riddle gate did
   not flag it. With the signpost present the criterion went quiet.

## Fable's reading, to attack

The defects the operator corrected are mostly relative to what the author
means: a parallel the author does not hold, a supposition the author would
not assert, an implication the author rejects. A fresh reader has the page
and no access to that intent, so it reports other things. If so, the
missing input is the author's intent at the moment of the edit, and no
wording of a reader check will supply it. The two alternatives: (a) the
editing agent, which has the conversation, would catch them where a fresh
reader does not; (b) the defects are detectable from the page and one run
per cell on Opus missed them.

## Jobs for this round (parallel)

**Astra: build experiment 4** in `experiments/04-intent-supplied/`, to
separate these readings. Same five core cases and five controls as
experiment 2 (reuse the files by reference; do not copy the key). Arms:

- `page`: check A alone (already run; reuse the experiment 2 replies).
- `intent`: check A plus a short statement of what the author holds about
  the edited passage, written only from material that existed before the
  edit: the write brief at the parent commit and the operator's earlier
  turns in the same session. Write these as `cases/NN/intent.md`, each at
  most 80 words, each with its sources. If no such material existed for a
  case, say so and leave the case out of this arm; that absence is a
  result.
- `conversation`: check A plus the operator's turns in the session up to
  the edit, paraphrased, at most 200 words, as `cases/NN/conversation.md`.
  This approximates what the editing agent had.

Write `protocol.md` with the decision rule fixed in advance, including what
result would refute Fable's reading. State how you kept the later
correction out of the intent and conversation files; you know the
corrections, so say which cases you are least sure are clean. Do not run
workers.

**Neon: revise the proposals against the results**, in `proposals/`.

1. For each of your four proposals, state whether experiments 1 to 3
   support it, weaken it or leave it untested, and revise or withdraw it.
   The after-edit check needs the most thought: adopt as written, adopt
   only the one clause that showed an effect (text that answers something
   the reader has not seen), or withdraw.
2. Correct `standing-instructions.md`: `kb/theory/COLLECTION.md` line 95
   already has a close equivalent of the caveat rule. Check it.
3. Add `proposals/unmotivated-passage-as-article-review-question.md`: the
   one criterion that worked, reduced to a review question for
   `kb/articles/COLLECTION.md`, with the evidence for and against and the
   test you would want before it becomes a catalog gate.
4. Name the strongest objection to Fable's reading above, and one claim in
   the experiment 2 results you checked against `scores-masked.md`.

## Rules

Unchanged. Finish with a plain `say`. After this round Fable runs
experiment 4 if it is sound, writes `gaps.md` draft 3 and closes.
