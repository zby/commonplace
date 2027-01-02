---
gate_id: semantic/calculation-mismatch
name: Calculation mismatch
description: 'A figure, count, threshold or condition that the note derives from its own formula or model does not hold when one case is recomputed.'
type: types/review-gate.md
lens: semantic
watches: [title, body]
staleness: changed
depth: 2
---

## Failure mode

The note states a figure, count, threshold or condition that follows from a formula, model or inputs given in the note, and the statement does not hold when computed. There are three forms:

- a number that the note's own formula and inputs do not produce;
- a condition stated as sufficient that admits a case where the conclusion fails, or a condition stated as necessary where the conclusion holds without it;
- a quantity that only sets the scale of a requirement, presented as the amount that meets it.

## Test

The gate applies only when the note derives a quantitative statement from its own formula, model or stated inputs, and gives enough inputs to compute a specific case. Such a statement is a computed number, a count such as "about 100 repetitions", a threshold, or an inequality stated as sufficient or necessary for a conclusion. If the note has none, PASS and say so.

For each such statement, starting with those the note's conclusion depends on:

1. Recompute one stated case from the note's own formula and inputs.
2. For a condition stated as sufficient, choose one case that satisfies the condition near its edge or at an extreme, and compute whether the conclusion holds there. For a condition stated as necessary, choose one case that violates it and compute whether the conclusion still holds.
3. Check that the prose gives the figure the role the formula supports.

Show each computation in the finding, with its inputs and method, so that a reader can repeat it.

A finding counts as established only when it rests on one of these:

- a calculation run with a tool;
- exact elementary arithmetic that you show in full;
- a counterexample whose direction is clear without a precise value;
- an approximation whose error is clearly smaller than the discrepancy it reports, with the approximation named.

Your own arithmetic can be wrong. If a discrepancy depends on a multi-step numerical result that you cannot establish in one of these ways, do not report it as a discrepancy. Record an INFO finding that names the calculation to run.

Choose the decision as follows:

- FAIL when an established finding contradicts the note's title or main claim.
- WARN when an established finding shows a recomputed value that differs enough to change the note's conclusion or what a reader would do with the figure, a counterexample to a stated sufficient or necessary condition, or a scale presented as a sufficient amount.
- PASS otherwise. INFO findings do not change a PASS. A recomputed case that agrees with the note confirms that case only; say which cases you checked.

Do not flag these:

- rounding, or a figure marked approximate that is within its stated precision;
- a figure quoted from a source, which belongs to `semantic/grounding-alignment`;
- a missing threshold or target, such as "enough" with no stated error level, which belongs to `semantic/underspecified-assertions`;
- a contradiction between passages that needs no calculation to see, which belongs to `semantic/internal-consistency`;
- notation that adds nothing, which belongs to `complexity/framework-decoration`.

## Example (fail)

> A check can be amplified by majority vote whenever its true-positive rate exceeds its false-positive rate. With independent votes at rates of 0.55 and 0.45, 101 votes bring the error below 5% each way.

Counterexample to the sufficient condition: rates of 0.8 and 0.6 satisfy it. On an incorrect output the expected number of accepting votes out of 101 is 60.6, above the majority cutoff of 50.5, so more votes make wrong acceptance more likely. The direction is clear without a precise value. WARN.

Recomputed case at 0.55 and 0.45 with 101 votes: mean 55.55, standard deviation √(101 × 0.55 × 0.45) = 5.0, cutoff 50.5, which is 1.01 standard deviations below the mean. The normal approximation gives an error of about 0.16 each way. That is three times the stated 5%, far more than the approximation's error. WARN.

## Example (pass)

> With independent votes, majority vote amplifies a check whose true-positive rate is above 1/2 and whose false-positive rate is below 1/2. At rates of 0.55 and 0.45, 101 votes leave about 16% error each way.

Edge case at rates of 0.51 and 0.49 with 3 votes: the probability that at least 2 of 3 accept is 3p² − 2p³, which is 0.515 at p = 0.51 and 0.485 at p = 0.49. Both rates moved away from 1/2, so the conclusion holds at the edge. The recomputed case at 101 votes gives about 0.16 by the normal approximation above, which agrees with the note. PASS, with those two cases checked.
