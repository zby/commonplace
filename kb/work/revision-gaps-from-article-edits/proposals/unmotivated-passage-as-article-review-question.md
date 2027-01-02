# Proposal: `unmotivated-passage` as an article review question

> **Pointer added 2027-01-02:** withdrawn after experiment 6; the status below is out of date; see gap 5 in [gaps.md](../gaps.md).

**Status:** **Supported by Experiment 1 addendum (narrowly: one known case, 2/3 models); ready for `kb/articles/COLLECTION.md` `## Review` trial, not yet ready as a standing catalog gate.**  
**Target file:** `kb/articles/COLLECTION.md` (`## Review`, lines 42–52)

## Proposed addition

- Before an extended example, case, or quotation, does the reader know what question it answers or what difference to watch for? *(21 words)*
- **Length rule:** When flagging an unmotivated passage, ask for one bridging clause or question—not a multi-sentence preamble. *(16 words)*

## Evidence for

- **Hit its known operator case cleanly.** On `research-program.md` at `0eea6adfe` (before `e168235f9` added the signpost), 2 of 3 models (Opus and Neon) flagged the stool case opening ("Consider a problem we studied at Commonplace") with 1 finding each and zero other findings (`experiments/01-draft-gates/results-addendum.md`).
- **Beat the existing baseline.** `prose/riddle-and-suspense` (Opus) did not flag that passage on `0eea6adfe` (it flagged only the stool *test* inside the case and the 21-repairs case).
- **Went quiet once fixed.** On `bcb3d43f3` (with the signpost present), `unmotivated-passage` produced 0 hits across all 3 models (Astra and Neon returned `PASS`; Opus returned 1 plausible finding on the 21-repairs case). Unlike `unsupplied-step` (5/5 `WARN` on outside texts) and `unanswered-first-objection` (3/3 `WARN` on `PASS` controls), this narrow trigger did not warn indiscriminately on the fixed article.

## Evidence against

- **Sample size of one.** Only one known operator-flagged passage in one article has been tested.
- **Not 100% recall.** Astra 6.3 returned `PASS` on `0eea6adfe` and missed the stool opening.
- **No outside controls tested yet.** `unmotivated-passage` has not been run on articles or notes outside `research-program.md`.
- **Potential friction with examples-first exposition.** `kb/articles/COLLECTION.md` line 12 prefers "a concrete case before a new abstraction when the case makes the mechanism easier to see." A careless reviewer could misread this question as demanding an abstract summary before every opening anecdote, colliding with `COLLECTION.md` line 45 ("Examples-first exposition is allowed; unexplained anecdotes are not").

## Test required before promoting to a standing catalog gate

Before adding `prose/unmotivated-passage` to `kb/instructions/review-gates/`:

1. **Controls (outside `research-program.md`):** Run the draft gate on at least 6–8 unseen KB articles and notes across at least 2 models:
   - 4–5 expected **PASS** controls, explicitly including examples-first pieces whose heading or opening sentence states the question (such as `kb/articles/the-forgetful-scientists.md` and `kb/articles/what-an-automated-reviewer-should-measure.md`).
   - 2–3 expected **WARN** cases (real or stripped-signpost fixtures where an extended case or quotation opens blind).
2. **Pre-registered pass bar:**
   - Catches at least 2/3 of expected WARN cases across models.
   - At most 1 false-alarm WARN across the PASS controls, and **zero** false alarms rejecting valid examples-first exposition that already states its question in the heading or first sentence.
   - Every WARN finding obeys the length rule (requests one clause or question, not a multi-sentence preamble).

## Strongest reason not to adopt (even in `COLLECTION.md`)

`kb/articles/COLLECTION.md` line 45 already asks *"When an example precedes an abstraction, does the prose say what the example establishes and carry that result into the general argument? Examples-first exposition is allowed; unexplained anecdotes are not."* Adding a second question about what the reader knows *before* an example is based on a single passage in one article, has zero control-text runs, and may nudge reviewers to demand preambles before examples-first openings that work better without them.
