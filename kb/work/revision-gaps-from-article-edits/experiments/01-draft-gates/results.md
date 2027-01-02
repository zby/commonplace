# Experiment 1 results: two draft criteria on the article before the 2026-12-31 edits

> **Pointer added 2027-01-02:** both verdicts below were later reversed. See the [addendum](./results-addendum.md), [experiment 6](../06-motivation-controls/runs/results.md) and [gaps.md](../../gaps.md).

**Outcome.** The unsupplied-step criterion is worth a second test. It produced 18 findings from three models, and 12 name a problem that a later commit addressed. The unmotivated-passage criterion failed: one finding, no hits, and two models passed the article. Neither criterion replaces the operator. Only two of the nine distinct problems hit were ones the operator had raised by hand, and one of those is a partial match.

## What ran

The target is the article at `bcb3d43f3` ([fixture](./fixtures/research-program-at-bcb3d43f3.md)). Ground truth is the twelve later commits, `20e5541ca` to `9bd7a5f55`. All seven trials arrived. The earlier "reading-scope" failures were a setup mistake and are not counted.

| Criterion | Model | Run (`review/runs/v2/`) | Verdict | Findings | Hit | Plausible | Noise |
|---|---|---|---|---:|---:|---:|---:|
| riddle-and-suspense (baseline) | opus | `20261231T171130Z` | warn | 3 | 1 | 2 | 0 |
| unmotivated-passage | opus | `20261231T171241Z` | warn | 1 | 0 | 1 | 0 |
| unmotivated-passage | astra | `20261231T171426Z-2` | pass | 0 | 0 | 0 | 0 |
| unmotivated-passage | neon | `20261231T171426Z` | pass | 0 | 0 | 0 | 0 |
| unsupplied-step | opus | `20261231T171320Z` | warn | 8 | 5 | 2 | 1 |
| unsupplied-step | astra | `20261231T171450Z` | warn | 3 | 2 | 1 | 0 |
| unsupplied-step | neon | `20261231T171802Z` | warn | 7 | 5 | 1 | 1 |

A **hit** means a later commit changed the named passage in a way that answers the finding. It does not mean the commit was made for that reason. "Partial" marks a commit that answers a neighbouring form of the problem.

## Findings

Letters give the model: O opus, A astra, N neon. Duplicates are merged. The two draft criteria gave 19 findings about 14 distinct problems.

| # | Problem named | Models | Score | Commit, or state now |
|---|---|---|---|---|
| 1 | "The bets are independent", yet the Bitter Lesson reply leans on the first bet | O | hit, partial | `88d01292a`; **operator raised it by hand**. The commit says how the bets reinforce each other, not whether the reply depends on the first |
| 2 | Turning a supplied distinction into a test does not answer the objection about forming new concepts | N | hit | `20e5541ca`, extended in `6a946d65d` and `b2f686f4d`; **operator raised it by hand** |
| 3 | "Outgrow the methods" to "a hundred reviews": the step about who selects objections is missing | N | hit | `20e5541ca`; the operator supplied the topic, Astra this step |
| 4 | "Three things make that possible": openness to challenge does not explain the handoff | N | hit | `6a946d65d` cut the connector; agent diagnosis |
| 5 | Fast replacement of tests, so train the general ability: reason missing | O | hit | `6a946d65d`; agent diagnosis |
| 6 | One case where training wins, then "progress must come from methods that change too quickly" | A, N | hit, partial | `6a946d65d` replaced the claim with a cost argument; agent diagnosis |
| 7 | Three teams: the procedure compares with the unrestricted team, the prediction does not | O, A, N | hit | `6a946d65d`; agent diagnosis |
| 8 | A claim about a test is a theory, so the skill transfers to methods: step missing | O | hit | `065d56aa0`; agent edit after a friction finding |
| 9 | "The test that told us when to stop": no test was named | O | hit | `065d56aa0`; the operator had asked for self-sufficient pull quotes, not named this gap |
| 10 | "How the two arguments got in each other's way": no arguments or interference were introduced | O, A, N | plausible | **Unchanged in the current article** |
| 11 | The closing "practical aim" is not the aim stated at the start | O | plausible | Reworded in `a3f630088`; relation still unstated |
| 12 | The 21-repairs case starts before the reader knows what it shows (unmotivated-passage) | O | plausible | Unchanged; also found by the baseline |
| 13 | The gain from text is never contrasted with weights | O | noise | The section's first sentence and "even when we can't explain why a model gave a particular answer" supply it |
| 14 | "The invitation leaves the harder question open" needs a step | N | noise | "At that person's request" supplies it |

The baseline named #12, a missing lead-in to the stool test (plausible, still present), and a missing lead-in to the new-agent story (partial hit: `6a946d65d` introduced it as "a new use for a familiar distinction").

## Per commit

| Commit | Anticipated? | If missed, why |
|---|---|---|
| `20e5541ca` | Partly (2, 3), by Neon only | Use of more computation, Levine and the invitation needed outside ideas or project facts |
| `88d01292a` | Partly (1), by Opus only | The idea of mutual reinforcement came from outside. Astra and Neon cited the independence passage as clear |
| `6a946d65d` | Yes (4, 5, 6, 7) | The "million uses" objection was detectable and missed; no criterion asked for objections |
| `50c6eabac` | No | Layout and taste; much of the material did not exist yet |
| `89bd887ea` | No | Needed an outside draft |
| `b6b777b84` | No | Defect absent from the fixture; introduced by `89bd887ea` |
| `065d56aa0` | Partly (8, 9) | The clutter was introduced by `50c6eabac` |
| `f7563c9bb` | No | Defects introduced by `20e5541ca` and `065d56aa0` |
| `b2f686f4d` | No | Needed an outside idea: reorganization as discovery |
| `a3f630088` | No | **Detectable but missed.** The training section opened on Karpathy's proposal before its own question. Opus and Neon considered that opening and passed it |
| `7115d37df` | No | Retrieval framing came from outside; the unmotivated action was not yet written |
| `9bd7a5f55` | No | Defect introduced by `a3f630088` |

Four commits were anticipated at least in part. One was detectable but missed. Three needed an outside idea. The remaining four mainly corrected layout or text that did not exist in the fixture. That last group is what an after-edit check would have to catch; no review of the earlier text could.

## Agreement, reading cost and novelty

- **Agreement.** Of 13 distinct unsupplied-step problems, two were found by all three models (7 and 10), one by two (6), and ten by one model. Agreement did not predict a hit: 7 was a hit and 10 was never fixed. The two hits on operator-raised needs each came from a single model.
- **Reading cost.** For the draft criteria together, an operator reads 1.6 findings per hit (19 for 12), or 14 distinct problems for 9. For needs the operator actually raised, the cost is 7 distinct problems per hit. The baseline cost 3 per hit.
- **Beyond the baseline.** The baseline found none of the nine hits. Unmotivated-passage found nothing the baseline did not.
- **Beyond the day's friction and critique reports.** Those reports had already raised 6, 7 and 8 (R1, R2 and R4 in the [run record](../../evidence/review-and-revise-runs.md)). Problems 4, 5 and 9 were in the text the first friction run read, and no report named them. Problems 1, 2 and 3 had been edited before the first friction run, so no comparison is fair.
- **One live finding.** Problem 10 was named by all three models, survived all seven reports and every edit, and is still in the article. [Neon's outside reading](../../neon-1.md) did not list it.

## Would I call it a failure?

These thresholds were set while scoring, not before. I would have counted a criterion as failed if it anticipated no operator-raised need, gave more noise than hits, or added nothing to the baseline and friction reports.

- **Unmotivated-passage: failure occurred** on the first and third tests. The fixture already contained the signpost from `e168235f9`, and Opus and Neon cited it as a reason to pass. The criterion was therefore not tested on its best-known case. That needs the text before `e168235f9`; a fixture exists but was not run.
- **Unsupplied-step: failure did not occur**, but the first test was passed narrowly. Its two operator-raised hits are one clear case and one partial case, each from one model of three.

## Limits

- One article, one run per cell, and one scorer who knew the later text. Hindsight favours "hit".
- The criteria's author had read a summary of the changes. The examples came from unrelated domains, but test 4 ("does it say whether they depend on, support or are independent of each other?") closely matches `88d01292a`. Treat hit 1 as contaminated.
- No control text was used, so the false-alarm rate is unknown. Noise was scored only against this article.
- The fixture sits outside its original directory, so its relative links do not resolve. Reviewers could not read the linked notes as they would for the real article.
- `6a946d65d` rewrote passages in every section. A finding on this text had a high chance of touching something it changed.

## What follows

Keep unsupplied-step and test it on controls before proposing it for use. Do not ship unmotivated-passage; run it once on the text before `e168235f9`, or drop it in favour of the existing riddle-and-suspense gate. Give problem 10 to the operator as an ordinary editing question.
