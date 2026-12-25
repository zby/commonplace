---
description: "Agents did better in four comparisons when they discarded task-specific guidance but kept execution records. The study distinguishes reusing a bad rule from inferring it again from actions it shaped."
source: https://arxiv.org/abs/2610.27406
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 8fcd8bbfa867d45367e47da8236abfb1ac9cf444c45c35efa185402b3b89aa00
ingested: "2026-12-25"
occasion: "When does maintaining reusable accounts of past experience help or harm later agents compared with reconstructing lessons on demand, and what difference does access to the original evidence make?"
type: types/ingest-report.md
domains: [anti-persistence, error reproduction, trajectory memory, contextual bandits]
tags: [agent-memory, learning-theory, continual-learning, evaluation, trace-learning]
learning_claims: true
---

# Ingest: More Memory, Worse Agents: Error Reproduction and Anti-Persistence in LLM Agents

## Classification

Ruhan Wang and Dongruo Zhou (Indiana University) and Kishan Panaganti (Tencent HY) present a memory algorithm, benchmark comparisons and a provenance audit in an [arXiv preprint](https://arxiv.org/abs/2610.27406). The authors report their own experiments.

## Summary

A bad rule can recur without anyone retrieving it again: actions taken under its influence can become examples from which another agent infers the same rule. The authors call this error reproduction. Their Anti-Persistence design keeps task histories and outcomes. It uses feedback from similar tasks to choose between showing records directly and generating temporary guidance. Across three models and three text environments, this combination averaged 59.9% held-out success after ten rounds, versus 53.5% for direct trajectory retrieval, 49.0% for stored abstractions and 49.3% for retrieval of both. It also averaged the fewest synthesis and execution calls among the four designs. Discarding guidance prevents direct reuse, but neither removes its effects on recorded actions nor establishes that error reproduction caused the performance gaps.

## Contribution assessment (our opinion)

The strongest contribution is a test of whether guidance useful enough to supply now should also be available later. Varying retention after current use makes a stronger case for temporary guidance than comparing whole memory systems would. The proposed feedback mechanism matters because it predicts where to look for an error after deleting its source. The evidence for that explanation is much weaker: the audit tracks associations with failure, not the recurrence of a particular mistake. Immediate interference from unrelated advice could also explain a retention penalty.

## Quotes

No source quotes have been retained yet.

## Connections Found

The paper adds a comparison to [the case for keeping episode evidence available for re-examination](../theory/retaining-episode-evidence-keeps-a-distilled-rule-open-to.md). A later task can use the records to construct fresh advice without starting from the earlier rule. But a trace may faithfully record an action that the rule induced. Seeing that action again need not provide independent support for the rule. The joint-memory baseline retrieves both kinds of material; it does not test following a challenged rule back to its specific supporting observations.

## Learning Claims (our opinion)

A controller consults a reloadable log of mode choices, outcomes and synthesis costs. Similarity and recency weight past rewards. The chosen mode retrieves examples directly, extracts action patterns or plans from successes, or diagnoses failures with a contrasting success when available. Training episodes change later choices and examples across tasks; held-out episodes cannot update either store. This is system-level learning. On Qwen3-Coder-Next in ALFWorld and WebShop, adaptive selection beat the tested fixed synthesis modes and random selection. That supports improvement within a [fixed set of choices](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), not the superiority of the four-mode vocabulary, embedding, prompts or reward rule. None of those changes through feedback.

Against the [theory builder conditions](../theory/definitions/theory-builder.md):

- **Localized content:** Temporary plans and avoidance rules state identifiable recommendations and reasons.
- **Consumption:** The executor receives the text. In a separate AppWorld test, changing supplied skills from correct to incorrect versions changed aggregate success from 40% to 20%. This supports sensitivity to content, not use of each generated recommendation in the main runs.
- **Criticism:** Corrective synthesis asks where a failed action went wrong. It need not identify or challenge the earlier rule behind that action. The controller scores a mode, not the truth of a recommendation.
- **Iteration:** Outcomes inform later mode selection, but the study does not show a stated criticism of a rule surviving to guide its revision. Guidance lasts one task. The log can survive restart; performance after transfer to another deployment was not tested.

## Extractable Value

1. **Separate current use from future reuse.** Both Table 2 variants use synthesized advice when invoked. Discarding it rather than storing it for retrieval raised mean held-out success by 28.0 and 12.3 percentage points for Llama-4-Scout on ALFWorld and WebShop, respectively, and by 3.3 and 6.7 points for Qwen3-Coder-Next. This is a more direct test of retention than the nine-setting comparison, which also changes how records are selected and transformed. [quick-win]
2. **Test what stored advice adds to the alternative already available.** In the auxiliary Qwen WebShop study, filtering skills before storage improved abstraction memory from 38.7% to 46.0%. Adding a frozen layer of selected skills to on-demand synthesis reduced success from 56.0% to 44.0%. Better screening within a skill library need not make that library useful alongside reconstruction. [experiment]
3. **Track exposure separately from error inheritance.** In the persistent designs, a stored rule can enter a prompt, the resulting trace can feed a new rule, and that rule can enter the store for later retrieval. Deleting the first rule leaves those traces and descendants intact. Record which advice was present when the evidence was produced, then check whether the same mistake actually recurs before attributing it to the advice. [experiment]

## Limitations (our opinion)

The audit flags stored rules when held-out success was at least five points lower with retrieval than without it, subject to minimum exposure. Harder tasks could attract both parent and descendant rules. The authors did not verify the aggregates against event logs, and the audit excludes unadmitted candidates. It cannot distinguish generating more bad rules from admitting more of them. Its parent definition excludes temporary advice, so it cannot estimate how much indirect feedback survives discarding.

The main results average three seeds per setting. Joint retrieval led on Gemma ScienceWorld (56.3% versus 54.1% for Anti-Persistence). The auxiliary skill studies lack task- and seed-level uncertainty estimates. Call counts omit differences in token volume and the cost of maintaining evidence. Neither the joint baseline nor the persistence test isolates the value of letting an agent inspect the original evidence for a specific rule after an assumption fails.

## Recommended Next Action

Extend [Comparing the retention choices](../theory/retaining-episode-evidence-keeps-a-distilled-rule-open-to.md#comparing-the-retention-choices) with a matched test of on-demand synthesis, stored advice alone and the same advice with access to its supporting episodes, scoring recovery when a known assumption breaks under equal resource limits.
