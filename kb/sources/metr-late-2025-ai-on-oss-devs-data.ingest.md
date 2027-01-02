---
description: "METR’s task records show two gaps in counting only initial work on completed tasks: time spent on unfinished tasks and implementation time after review."
source: https://raw.githubusercontent.com/METR/Measuring-Late-2025-AI-on-OSS-Devs/main/data.csv
captured: "2027-01-01"
capture: curl-raw-csv
capture_scope: full-source
genre: research-dataset
snapshot_sha256: f87f6b7e24a518cb96f53e1b7ac4aff7bba3d13cb8f03e6055e4bc7ae09875e7
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [AI coding tools, open-source developers, task completion, post-review implementation time]
tags: [evaluation]
---

# Ingest: Measuring Late-2025 AI on OSS Devs — data.csv

## Classification

METR publishes the [task data](https://raw.githubusercontent.com/METR/Measuring-Late-2025-AI-on-OSS-Devs/main/data.csv) in its own study repository. The CSV supplies observations rather than a study protocol or an estimated treatment effect.

## Summary

Counting only initial work on completed tasks misses recorded effort both on unfinished tasks and after review. Our counts cover all 1,134 CSV records (snapshot required). Of 244 tasks marked incomplete, 71 recorded positive initial implementation time. Of 828 marked complete (460 of 611 AI-allowed tasks and 368 of 523 AI-disallowed tasks), 301 recorded positive post-review implementation time and 527 recorded zero. The remaining 62 records carry other labels: 57 `ditched`, 3 `corrupted` and 2 `cheating`. Of these 62, 15 recorded positive initial time.

## Quotes

No source quotes have been retained yet.

## Connections Found

[METR’s account of the experiment](./metr-developer-productivity-experiment-redesign.ingest.md) distinguishes which tasks developers submitted from which they finished. The CSV illustrates the accounting problem for Commonplace: the effort spent trying to add a capability can exceed the effort recorded on successful changes alone.

## Extractable Value

1. **Count effort separately from success.** To measure total effort on KB changes, include recorded work on every attempt, whether accepted, abandoned or still open. Keep initial work separate from revisions. Compare the phases across conditions only if the same review event separates them. [experiment]
2. **Distinguish missing time from zero.** Of the 244 incomplete tasks, 223 have blank post-review times. The other 21 all recorded positive initial time; 13 recorded zero post-review time and 8 recorded positive time. A blank may mean the task never reached review or that nobody recorded the time. Leave the field blank in the effort log rather than defaulting it to zero. [quick-win]

## Limitations (our opinion)

Pooling the two groups shows how often tasks recorded work that an initial-time comparison of completed tasks would omit. These counts do not show how much time it would miss, which group would look cheaper as a result or whether AI caused any difference. Permission does not establish AI use. The CSV alone does not specify assignment rules, time units or follow-up periods. An incomplete status need not mean a final failure.

[METR reports](./metr-developer-productivity-experiment-redesign.ingest.md) that some developers withheld tasks before assignment and some were less likely to finish tasks when AI was disallowed. The CSV cannot reveal the withheld tasks. If difficult tasks remain unfinished more often in one group, its completed tasks can look cheaper even when comparable work costs just as much.

The CSV does not say whether work after review fixed regressions, added functionality or addressed other concerns. That time cannot stand in for the cost of preserving earlier capabilities.

## Recommended Next Action

In [Ablation baselines for the declared objective](../reference/proposals/ablation-baselines-for-the-declared-objective.md), add an effort log for matched repository tasks with and without curated guidance. Record initial and post-review effort for every attempt. For our capability test, record results for new and prior behavior separately and count the addition as successful only if both pass.
