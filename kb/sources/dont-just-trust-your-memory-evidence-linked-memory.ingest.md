---
description: "WikiTrace reduced regressions when agents received source runs and checking instructions alongside fixed lessons. The study does not compare deriving lessons from those runs on demand."
source: https://arxiv.org/abs/2611.14320
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 5545d518fa5b5b3e1029704bd6ed56d03d73bc81d20ef7cfa3a8eec67a1d2923
ingested: "2026-12-25"
occasion: "When does maintaining reusable accounts of past experience help or harm later agents compared with reconstructing lessons on demand, and what difference does access to the original evidence make?"
type: types/ingest-report.md
domains: [WikiTrace, procedural memory, memory-induced degradation, trajectory compilation]
tags: [agent-memory, learning-theory, continual-learning, context-engineering, failure-modes, evaluation]
learning_claims: true
---

# Ingest: Don't Just Trust Your Memory — Evidence-Linked Memory in LLM Agents

## Classification

Yukyeong Lee, Yumin Choi, Jinheon Baek and Sung Ju Hwang (KAIST and DeepAuto.ai) [report their own benchmark experiments](https://arxiv.org/abs/2611.14320) in an arXiv preprint. They supply prompt comparisons, trial results and worked failure cases.

## Summary

A run's success or failure does not tell an agent which decisions caused it. WikiTrace keeps up to three procedural lessons per run, each linked to a model's diagnosis and the original action and observation log. The agent starts each new task with all lessons and can check details, conflicts and lessons from failures against read-only records. Across eight suites on five benchmarks, the mean score was 79.5 without memory, 87.0 with the lessons alone and 90.2 with the same lessons plus source identifiers, searchable records and checking instructions. The last package reduced failures on tasks usually solved without memory from 6.5% to 4.5% relative to lessons alone, at 1.17 times the test cost per task. Neither memory condition required the agent to derive its own lessons from raw runs alone.

## Contribution assessment (our opinion)

Average performance can hide a loss of previously reliable behavior. The strongest contribution seems to be pairing a same-lesson comparison with separate measures of gains and losses calibrated against fresh runs without memory. That makes the reliability claim more informative than a ranking of memory systems. The examples show how an observation can overturn a diagnosis, but the experiment leaves open how much of the advantage comes from prompting greater caution rather than reading that observation.

## Quotes

No source quotes have been retained yet.

## Connections Found

WikiTrace supplies a concrete case for [distinguishing a checked outcome from a checked explanation](../theory/checked-outcome-licenses-episode-retention-not-abstraction.md). An ALFWorld rule inferred from successes said that lighting a lamp beside an object sufficed. In one contributing run the episode continued until the agent picked up the object (Figure 16). The record could disprove the rule even though the success label could not.

The paper tests one side of [the cost of putting a summary before its source](../theory/an-insufficient-summary-precedes-the-source-rather-than-replacing.md): what happens when agents given lessons also get evidence and instructions to check it. It does not measure how much search or interpretation the lessons save over going directly to the same records at comparable reliability.

## Learning Claims (our opinion)

The compiler interprets each training run independently. It keeps every proposed lesson without testing it on another run. Under the [theory builder criteria](../theory/definitions/theory-builder.md), **localization** is explicit: a named lesson separates the proposed action from its scope. **Consumption** is visible in individual cases: in PlanCraft the lessons-only agent treated a preview as evidence that the first plank had been consumed and gave up (Figure 11).

**Content-directed criticism** appears in the paired WikiTrace run. The agent compared conflicting lessons against a successful run where adding more planks changed the preview. **Iteration** is visible within that episode: the agent carried the revised interpretation into its next moves and completed the recipe. That correction did not reach the next test task. The original lessons persisted across tasks, including the mistaken one.

The retained training material changed later behavior without weight updates, evidence of system-level learning. Higher held-out scores support improvement on these suites separately from the evidence of criticism. The solver could revise its plan but could not repair the shared lessons or change how the compiler divided experience into rules. The scores do not establish that this division is preferable to interpreting runs afresh.

## Extractable Value

1. **Keep the observation that could overturn the advice.** On PlanCraft and ScienceWorld, lessons from failed runs alone yielded better scores than lessons from successes alone, yet produced the highest regression rates among the lessons-only subsets. With failed-run lessons fixed, the linked records and checking prompt lowered regression from 9.3% to 7.1% and 9.4% to 8.9%, respectively. A failed example can be useful even when its diagnosis is unsafe to follow. [experiment]
2. **Measure gains and losses against rerun variability.** Classify each task by the majority of three no-memory trials. Count successes among baseline failures and failures among baseline successes separately. Score three fresh no-memory runs against the same split: their mean regression was 9.7%. A lost task alone therefore does not identify harm caused by a lesson. [quick-win]
3. **Distinguish a bad rule from a bad use.** For failures after three baseline successes, the authors examine the first consequential divergence. They distinguish false advice, use outside scope, misreading and overlooking a better item. The judge found no link to a particular item in 171 of 355 cases across methods. This distinction can prevent rewriting a sound rule when the fault lies in selection. [quick-win]

## Limitations (our opinion)

The prompts differ in more than file access. WikiTrace warns against replay, flags unreliable diagnoses and asks agents to check the current state (Figures 27–28, 32–34). Even runs that opened no evidence sometimes outscored the lessons-only comparison. Agents chose whether to look, so comparing readers with nonreaders cannot isolate a read's effect. Opening a diagnosis and opening a raw log also count alike. Judges inferred effects from transcripts and agreed only moderately on them (Fleiss’ κ = 0.49).

Each benchmark supplied just 38–54 training runs. Loading every lesson avoids the problem of finding the right one once the collection exceeds usable context. Freezing the collection excludes upkeep costs and repeated correction. No Memory had no access to the training records, so it cannot stand in for on-demand reconstruction.

## Recommended Next Action

Draft a comparison protocol for [An insufficient summary precedes the source rather than replacing it](../theory/an-insufficient-summary-precedes-the-source-rather-than-replacing.md) that gives agents the same searchable raw runs and checking policy, varies only whether they also receive prewritten lessons, and measures gains, regressions and total cost including lesson preparation across repeated tasks.
