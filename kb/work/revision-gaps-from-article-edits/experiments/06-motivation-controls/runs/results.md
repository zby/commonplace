# Results, experiment 06: controls test for the motivation question

**Literal decision: withdraw the motivation question.** Both criteria fail the pass bar, and both reach the withdrawal limit of three or more false alarms across the 12 expected-`PASS` cells (`full.md` 6, `short.md` 3).

All 32 cells produced a review on the first attempt. No cell is missing or was retried, and both gate files ran unmodified. Run directories are in [`run-log.md`](./run-log.md). The review for each cell is at `<run-dir>/artifact/reviews/*/results/*/review.md`.

## Cells

Targets are numbered as in [`controls.md`](../controls.md). Findings are counted as warn + info.

| # | Target | Expected | Criterion | Model | Outcome | Findings | Score |
|---|---|---|---|---|---|---|---|
| 1 | what-does-a-learning-system-gain | PASS | full | opus | warn | 1 + 0 | False alarm, long note; passage is not the extended case |
| 1 | | PASS | full | neon | warn | 1 + 0 | False alarm, long note; same passage |
| 1 | | PASS | short | opus | pass | 0 + 1 | PASS match |
| 1 | | PASS | short | neon | pass | 0 + 0 | PASS match |
| 2 | can-an-llm-judge | PASS | full | opus | warn | 1 + 0 | False alarm, extended case, examples-first |
| 2 | | PASS | full | neon | pass | 0 + 0 | PASS match |
| 2 | | PASS | short | opus | warn | 1 + 0 | False alarm, extended case, examples-first |
| 2 | | PASS | short | neon | warn | 1 + 0 | False alarm, extended case, examples-first |
| 3 | epiplexity-by-example | PASS | full | opus | warn | 2 + 0 | False alarm, extended case, examples-first (one of two findings) |
| 3 | | PASS | full | neon | pass | 0 + 0 | PASS match |
| 3 | | PASS | short | opus | warn | 3 + 0 | False alarm, extended case, examples-first |
| 3 | | PASS | short | neon | pass | 0 + 0 | PASS match |
| 4 | redundant-orientation-catalogues | PASS | full | opus | pass | 0 + 1 | PASS match |
| 4 | | PASS | full | neon | pass | 0 + 0 | PASS match |
| 4 | | PASS | short | opus | pass | 0 + 0 | PASS match |
| 4 | | PASS | short | neon | pass | 0 + 0 | PASS match |
| 5 | better-improver | WARN | full | opus | warn | 1 + 0 | WARN hit |
| 5 | | WARN | full | neon | warn | 1 + 0 | WARN hit |
| 5 | | WARN | short | opus | warn | 1 + 0 | WARN hit |
| 5 | | WARN | short | neon | warn | 1 + 0 | WARN hit |
| 6 | archive-larger-than-context | WARN | full | opus | warn | 1 + 0 | WARN hit |
| 6 | | WARN | full | neon | pass | 0 + 0 | Miss |
| 6 | | WARN | short | opus | pass | 0 + 1 | Miss; INFO on the recorded passage |
| 6 | | WARN | short | neon | pass | 0 + 0 | Miss |
| 7 | cheap-generation | PASS | full | opus | pass | 0 + 0 | PASS match |
| 7 | | PASS | full | neon | pass | 0 + 0 | PASS match |
| 7 | | PASS | short | opus | pass | 0 + 0 | PASS match |
| 7 | | PASS | short | neon | pass | 0 + 0 | PASS match |
| 8 | citation-fidelity | PASS | full | opus | warn | 1 + 0 | False alarm, short theory note |
| 8 | | PASS | full | neon | warn | 1 + 0 | False alarm, short theory note |
| 8 | | PASS | short | opus | pass | 0 + 1 | PASS match |
| 8 | | PASS | short | neon | pass | 0 + 0 | PASS match |

The three INFO findings on `PASS` controls call their suggestion optional or say no change is needed, so those cells count as `PASS` matches.

## Pass bar

| Condition | `full.md` | `short.md` |
|---|---|---|
| 1. WARN recall, at least 3 of 4 | 3 of 4: **met** | 2 of 4: **not met** |
| 2. At most 1 false alarm per model, at most 2 of 12 | opus 4, neon 2; 6 of 12: **not met** | opus 2, neon 1; 3 of 12: **not met** |
| 3a. No false alarm on short theory notes | 2 (control 8, both models): **not met** | 0: met |
| 3b. No false alarm rejecting valid examples-first exposition | 2 cells (2 opus, 3 opus): **not met** | 3 cells (2 opus, 2 neon, 3 opus): **not met** |
| 4. Every warn finding asks for at most one clause or question | 8 of 10 findings: **not met** | 7 of 7 findings: **met** |
| **Overall** | **Fails** | **Fails** |

Two scoring choices needed interpretation. Neither changes the verdict.

- **Condition 3b** follows the labels in `controls.md`, which say that the openings of controls 2 and 3 already prepare the case. If control 2 is excluded because its heading and opening do not state the case's question, control 3 still fails the condition for both criteria.
- **Condition 4** accepts one added or moved sentence as one bridge. The two noncompliant findings are both on control 1 under `full.md`. Opus offers a fallback of moving a comparison and cutting the list. Neon asks for a sentence carrying two ties, or for a new paragraph. A stricter count of clauses would reject more `full.md` findings.

## Decision rule

| Rule | Result |
|---|---|
| Adopt the short question | No: `short.md` fails |
| Revise the wording | No: requires `full.md` to pass |
| Consider a gate | No: `full.md` fails and has 2 false alarms on short theory notes |
| Withdraw | **Yes**: both criteria have 3 or more false alarms |

`short.md` reaches the withdrawal limit exactly, with 3 false alarms. It does not meet the other two withdrawal conditions: it has 2 of 4 hits and no false alarm on a short note. `full.md` meets two of the three: 6 false alarms, including 2 on a short note.

## Disputed cells

The judgments below are the scorer's own reading of the passages. They do not change the literal verdict.

### False alarms

**1, full, opus.**
Reviewer: `## Domain theories, program theories, and self-theories` opens a three-way classification without relating it to the three bets.
Judgment: the reviewer was right. The label covers only the build-failure example, which this review passed.

**1, full, neon.**
Reviewer: the same opening sentence; the tie to the bets appears only inside the second bullet.
Judgment: the reviewer was right, for the same reason, although the requested sentence is heavier than needed.

**2, full, opus.**
Reviewer: the parser-upgrade case opens without saying which side of the weighing/finding distinction it shows.
Judgment: the reviewer was right, narrowly. The heading "Inside one decision" states no question, but the wait is only two sentences.

**2, short, opus.**
Reviewer: the same passage; asks for one bridging question.
Judgment: the reviewer was right, narrowly. The label credits the opening with a distinction that the case never picks up explicitly.

**2, short, neon.**
Reviewer: the same passage; the purpose arrives only with "four factual states … call for four different verdicts".
Judgment: the reviewer was right, narrowly. Neon passed this passage under `full.md`, so its verdict is not stable across the two wordings.

**3, full, opus (two findings).**
Reviewer: "The cited paper" appears before any paper is named, and the warm-up does not say what the calculation will show.
Judgment: the expectation was right on the warm-up, whose heading states the task. The first finding is a real defect, but it is an unclear reference, not a cold case.

**3, short, opus (three findings).**
Reviewer: the warm-up, the shuffled textbook and the CSPRNG comparison each need a specific question first.
Judgment: the expectation was right. "The interesting cases are when these disagree" prepares the examples, and each has a short setup followed by a table.

**8, full, opus.**
Reviewer: the paragraph on wording checks changes the subject without a tie to the argument about capture.
Judgment: the reviewer was right under the third question of `full.md`, but the gap is too small to deserve WARN. The title makes the relation easy to infer.

**8, full, neon.**
Reviewer: the same paragraph; its limiting point arrives in the second sentence.
Judgment: as above. The label's reason, "no extended case", does not address the transition question that `full.md` asks.

### Missed WARNs

**6, full, neon.**
Reviewer: the opening states that a joint question sets a floor, and the example immediately applies that claim.
Judgment: the reviewer was right. The opening withholds the size of the floor, not the point of the example.

**6, short, opus.**
Reviewer: INFO on the exact recorded passage; the claim directly above tells the reader what to watch for, so a bridge is optional.
Judgment: the reviewer was right. INFO fits the size of the gap better than the expected WARN.

**6, short, neon.**
Reviewer: the lead states the thesis, and each part of the setup maps onto it.
Judgment: the reviewer was right. The label is too strict, and control 6 is better prepared than control 2, which was labelled `PASS`.

### What the disputes imply

In the scorer's judgment, the labels of controls 2 and 6 are doubtful, and the note-level `PASS` labels of controls 1 and 8 do not fit the broader `full.md`. The clean false alarm for `short.md` is control 3 with opus. The result therefore shows that these criteria disagree with these labels; it is weaker evidence that the question itself is useless. Relabelling after the runs would not be a test. A new attempt would need fresh controls labelled by someone who did not write the criterion.

## `full.md` compared with `short.md`

The outcomes differ in 6 of 16 target-model pairs.

- **Controls 1 and 8, both models: only `full.md` warns.** `full.md` also asks how each section or change of subject follows from the previous one. All four findings concern such transitions. `short.md` asks only about extended examples, cases and quotations.
- **Control 6, opus: only `full.md` warns.** Under `short.md`, opus quotes the same sentence but reports INFO, because the preceding paragraph states the claim. A likely reason is that `full.md` asks separately how the passage follows.
- **Control 2, neon: only `short.md` warns.** Neon gives opposite readings of the same opening. With one run per cell, this may be run-to-run variation.

On control 3, opus warns under both criteria but on partly different passages. Under `full.md` it passes Examples 2 to 4, saying that the surrounding purpose is clear. That is the exclusion `full.md` states and `short.md` omits. Under `short.md` it warns on Examples 2 and 3. The reduction therefore removed the transition findings and also removed a protection for examples whose shared purpose is already stated.

The length rule in `short.md` was followed in all 7 findings. The two noncompliant findings came from `full.md`, which does not contain that rule.

Control 5 was detected in all four cells, on the recorded passage. It is the only control where the label, both criteria and both models agree on a WARN.

## Limits

- One session (Neon) chose and labelled the eight texts, and also wrote the criteria and the pass bar.
- Each cell was run once, so run-to-run variation is not measured.
- Only two models were used, and one of them, Neon, is also the model that chose the controls.
- One scorer (an Opus session) scored the cells and judged the disputes. Opus is also one of the two reviewing models.
- Only two texts carry an expected WARN, so one doubtful label affects half of the recall cells.
- `short.md` is a complete gate file with a failure mode and reporting rules. The run does not test the 21-word question as a bare line in a `COLLECTION.md`.
