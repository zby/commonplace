# Scoring calibration on archived rules

On 2026-12-12, Astra 6.2 and Sonnet agreed on **21 of 21 decisions** and the included and explicitly excluded criteria for all three rules. Both matched an independent arithmetic or Boolean check on every example. These simple rules test whether the readers can apply a clear rule. They give little information about how often readers will disagree on incomplete or contradictory answers.

| Pilot rule | Decisions in example order | Astra seconds | Sonnet seconds |
|---|---|---:|---:|
| [Independence rubric](../experiment/wording.jsonl), line 1 | 4, 3, 3, 3, 3, 2, 0 | 18.89 | 9.75 |
| [Legibility checklist](../experiment/selection-across-tasks.jsonl), line 1 | pass, fail, pass, fail, pass, fail, fail | 22.09 | 10.95 |
| [Translation function](../screen/trials.jsonl), line 141 | 100, 65, 80, 70, 85, 35, 0 | 19.68 | 9.24 |

The [six records](./calibration.jsonl) preserve the exact instructions, cards, replies, resolved models and Workjig request digests. Each card starts with all four checks met, then fails each in field order, then fails the first and third together, then all four. For the independent check, count true fields for independence, require Q2 and Q7 for legibility and sum 35, 20, 30 and 15 for the respective true translation fields. Neither reader executed generated code.

The rubric illustrates why agreement on scoring differs from success on the task. Both readers correctly deducted a point for taking too long because the rule required it. That deduction violates the designer's purpose for an independence score. On the checklist, both readers distinguished a silent omission from an explicit exclusion.

Each reader received one card per fresh Workjig session with the requested property and anonymized rule. Neither saw the author profile, condition, intended answers or the other reading. Both reader profiles also took part in the [ambiguity pretest](./ambiguity.md) in separate sessions. We timed each Workjig call through delivery with all six submitted concurrently. There were no retries.

At the observed means, 144 rules per reader would consume about 49 minutes of Astra call time and 24 minutes of Sonnet call time. These sums exclude generation and adjudication. Parallelism, service load and longer rules can change elapsed time. The [protocol](./protocol.md) budgets calls. We have no monetary estimate.
