---
description: "METR reports that developers withheld tasks rather than risk working without AI. Commonplace comparisons that remove repository aids need to account for which tasks enter and finish."
source: https://metr.org/blog/2026-02-24-uplift-update/
captured: "2027-01-01"
capture: trafilatura-with-html-image-reference
capture_scope: full-source
genre: practitioner-report
snapshot_sha256: d57c0c17823b443e4819794539857f9c62714bdefda5c74304cea257dba400b5
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [developer productivity, AI coding tools, task selection, randomized experiments]
tags: [evaluation]
---

# Ingest: We are Changing our Developer Productivity Experiment Design

## Classification

Joel Becker, Nate Rush, Tom Cunningham, David Rein and Khalid Mahamud give a [first-hand account](https://metr.org/blog/2026-02-24-uplift-update/) of running METR’s developer productivity experiment. They use preliminary estimates and participant feedback to explain why the team is reconsidering its design.

## Summary

In late 2025, METR randomly allowed or disallowed AI use on each task only after open-source developers submitted it. Some developers declined to participate rather than work without AI. Among those surveyed, 30% to 50% said they withheld some tasks for that reason. After assignment, some participants were less likely to finish tasks on which AI was disallowed. METR thinks the drop in pay from $150 to $50 per hour since the first study also affected who participated. The later study covered 57 developers, 143 repositories and over 800 tasks. METR reports changes in completion time with AI allowed versus disallowed of −18% for returning developers and −4% for new recruits. Both estimates favor AI, but both confidence intervals include no difference. Participants also described differences in testing or documentation between conditions. Overlapping work made it hard for some to report time per task. METR suspects the study understates the benefit of AI but considers the data very weak evidence for the size of any increase since early 2025.

## Quotes

> developers were asked to pre-specify each task that they intended to work on, and then submit the task-description for randomization. Each task was assigned to an “AI allowed” or “AI disallowed” condition.
> --- `kb/sources/.snapshots/metr-developer-productivity-experiment-redesign.md` @ `sha256:d57c0c17823b443e4819794539857f9c62714bdefda5c74304cea257dba400b5` — Study design

> When surveyed, 30% to 50% of developers told us that they were choosing not to submit some tasks because they did not want to do them without AI.
> --- `kb/sources/.snapshots/metr-developer-productivity-experiment-redesign.md` @ `sha256:d57c0c17823b443e4819794539857f9c62714bdefda5c74304cea257dba400b5` — Selection before assignment

> Some developers were less likely to complete tasks that they submitted if they were assigned to the AI-disallowed condition.
> --- `kb/sources/.snapshots/metr-developer-productivity-experiment-redesign.md` @ `sha256:d57c0c17823b443e4819794539857f9c62714bdefda5c74304cea257dba400b5` — Completion after assignment

> However the second study also had a lower pay rate, $50/hour instead of $150/hour in the original study, and this also likely contributed to the higher selection.
> --- `kb/sources/.snapshots/metr-developer-productivity-experiment-redesign.md` @ `sha256:d57c0c17823b443e4819794539857f9c62714bdefda5c74304cea257dba400b5` — Change in compensation

> Some developers told us the types of tasks they attempted were different with agentic AI, leaning on the strengths of AI.
> --- `kb/sources/.snapshots/metr-developer-productivity-experiment-redesign.md` @ `sha256:d57c0c17823b443e4819794539857f9c62714bdefda5c74304cea257dba400b5` — Choice of work

> We have data from 57 developers, across 143 repos, and 800+ tasks.
> --- `kb/sources/.snapshots/metr-developer-productivity-experiment-redesign.md` @ `sha256:d57c0c17823b443e4819794539857f9c62714bdefda5c74304cea257dba400b5` — Details

> For the subset of the original developers who participated in the later study, we now estimate a speedup of -18% with a confidence interval between -38% and +9%. Among newly-recruited developers the estimated speedup is -4%, with a confidence interval between -15% and +9%.
> --- `kb/sources/.snapshots/metr-developer-productivity-experiment-redesign.md` @ `sha256:d57c0c17823b443e4819794539857f9c62714bdefda5c74304cea257dba400b5` — Raw estimates

> This alleviates some of the task-level selection problems, however it makes the developer-level selection problems worse, and has lower power in detecting productivity effects.
> --- `kb/sources/.snapshots/metr-developer-productivity-experiment-redesign.md` @ `sha256:d57c0c17823b443e4819794539857f9c62714bdefda5c74304cea257dba400b5` — Randomizing by developer

> We could revert to a simpler design in which developers are given a fixed task to complete, either with or without AI assistance.
> --- `kb/sources/.snapshots/metr-developer-productivity-experiment-redesign.md` @ `sha256:d57c0c17823b443e4819794539857f9c62714bdefda5c74304cea257dba400b5` — Fixed tasks

## Connections Found

METR varied permission to use AI. It did not test how earlier work was organized or whether earlier capabilities survived a change. Its design problem could recur in [proposed tests of Commonplace](../reference/proposals/ablation-baselines-for-the-declared-objective.md), a knowledge base and framework. If operators choose tasks knowing they might lose access to curated material, they may skip changes they expect to depend on that material. Even on a fixed task list, operators might abandon different changes depending on what they can consult.

## Extractable Value

1. **Distinguish changes never selected from those left unfinished.** Omissions before assignment narrow the pool for both conditions. After assignment, if operators abandon costly changes more often in one condition, that condition can look cheaper among completed changes even if no change takes less effort. [experiment]
2. **Decide whether task choice matters.** METR considers fixed tasks, which prevent selective submission but cannot show how AI changes what developers choose to attempt. Assigning each developer one condition for all work preserves that choice, but METR expects more difficulty recruiting participants and less statistical power. Neither design was tested here. [just-a-reference]

## Limitations (our opinion)

The survey establishes reluctance to work without AI, not how much time respondents expected to save. The [scope of the comparison](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md#scope) stops at submitted tasks: random assignment cannot reveal what developers would have gained on withheld work. Lower pay also makes it hard to attribute recruitment changes to AI adoption alone. The estimates are not established lower bounds on speedup.

Even on completed tasks, shorter times could reflect differences in what developers delivered. Time spent waiting for an agent could overlap with productive work elsewhere.

## Recommended Next Action

Add a capability-extension case to [Ablation baselines for the declared objective](../reference/proposals/ablation-baselines-for-the-declared-objective.md). List nominated changes before operators choose among them and record which they skip. Compare the same selected changes with operators using either curated material or raw repository history and documentation. In each condition, record abandoned attempts and track human effort through acceptance. Require the same checks for new and prior behavior in both conditions.
