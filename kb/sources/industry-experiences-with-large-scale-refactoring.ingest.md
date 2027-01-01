---
description: "A survey of large-scale refactoring identifies costs on both sides of the decision: coordinating feature edits when restructuring is deferred and checking for side effects when it proceeds."
source: https://arxiv.org/abs/2202.00173
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [large-scale refactoring, software evolution, feature delivery, refactoring tools]
tags: [goal-prioritization]
---

# Ingest: Industry Experiences with Large-Scale Refactoring

## Classification

The [paper](https://arxiv.org/abs/2202.00173) reports a branching online survey with fixed questions and qualitative coding of open responses. James Ivers and colleagues at CMU's Software Engineering Institute, Carnegie Mellon University and Oakland University describe their pilot surveys, coding and adjudication procedure, and point to public study materials.

## Summary

Ivers et al. distinguish pervasive or substantial restructuring intended to preserve external behavior from small cleanups interleaved with feature work. Of 107 respondents, 82% had participated in large-scale refactoring and 71% had wanted to do it but been unable to on some occasion. The leading reasons for forgoing it were giving new features priority and expecting the work to cost too much. Separately, the authors report that 56% of respondents to the question about consequences cited slower or blocked feature delivery. These figures do not pair reasons with outcomes for individual decisions. For refactoring undertaken, effort estimates ranged from 2 to 20,000 staff days, with a mean above 1,500. Respondents relied more on general-purpose development environments than specialized refactoring tools. They reported relatively little tool use for deciding what to change, despite ranking it among the hardest and most time-consuming tasks. Their top request was help automating tests.

## Contribution assessment (our opinion)

A proposal rejected before anyone edits code need leave no trace in commits or tool logs. Compared with the commit and tool-use studies the authors discuss, the survey's main contribution seems to be asking about forgone work alongside completed work. The accounts suggest a conflict worth investigating: could giving today's features priority make later ones harder to deliver?

## Quotes

> distributed our survey to members of the software engineering community via email (dlist: 7,700), LinkedIn (subscribers: 16,012), Twitter (followers: 5,383), research colleagues (for redistribution to their industry collaborators), and company internal technical interest groups. A total of 107 participants took part in the survey.
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — Recruitment

> 82% of respondents had participated in large-scale refactoring at least once.
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — Prevalence of LSR

> 71% of respondents reported that there were occasions that they wanted to conduct large-scale refactoring, but were unable to do so.
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — Unperformed refactorings, Fig. 6 discussion

> The reasons for deciding not to perform large-scale refactoring centered around opportunity cost (new features were prioritized and anticipated cost was too high) as the most important reasons. 35% of respondents reported both as driving reasons, indicating that when resources are scarce, new features are commonly preferred over other investments.
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — Fig. 6 discussion

> We do not make a generalizability claim, but position our findings as observations supported by our data and research literature.
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — External Validity

> The mean time to complete refactoring was estimated at more than 1500 staff days.
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — Results summary, estimated effort

> While prioritizing new features over refactoring was the most common reason for forgoing large-scale refactoring, 56% of respondents reported the inability or slowing pace of delivering features as a consequence of forgoing refactoring.
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — Results summary, reported consequences

> Feature delivery took longer as it required changes to multiple parts of the system.
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — Participant account of consequences

> 74% worked in industry.
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — Participant profile

> ranging from 2 days to 20,000 staff days
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — Figure 3 discussion

> Difficulties in understanding code structure, flow, and possible side-effects Lack of tests to ensure behavior
> --- `kb/sources/.snapshots/industry-experiences-with-large-scale-refactoring.md` @ `sha256:f9902b07c9e7f47ef620a408b0b2ba12740dd18b3ccc11c5437b39f1aae910ec` — Table 2

## Connections Found

The survey illustrates costs on both sides of the decision to [revise a design while preserving what depends on it](../theory/theory-and-capacity-building-make-the-same-kind-of-commitment.md). One respondent attributed slower feature work to having to change several parts of the system. Those who did restructure reported difficulty tracing side effects and insufficient tests to check existing behavior. These are candidate costs for a learner adding capabilities, not measurements of learning.

## Extractable Value

1. **Compare the cost of the same sequence of additions.** Compare extending an agent workflow in place with reorganizing it once before making the same extensions. Allow small cleanups during ordinary feature work on both paths. Count all effort from the first addition, including the initial reorganization: coordinated edits could cost more even on that first addition. [experiment]
2. **Separate finding dependencies from checking preservation.** A small edit can require broad investigation even if nothing else needs changing. On both paths, count the effort to trace dependencies and to test earlier behavior. Record what could not be checked. Counting edits alone misses both the difficulty of understanding side effects and the gaps in test coverage reported in Table 2. [quick-win]

## Limitations (our opinion)

The percentages describe volunteers, 74% of whom worked in industry. People with refactoring experience may have been more inclined to respond, so the survey cannot establish how common that experience is across industry. The survey did not compare the same feature under alternative architectures. Resource shortages could explain both deferral and later delays. Preserving behavior was part of the definition of refactoring, not an outcome the researchers independently tested. The survey therefore cannot establish when the [cost of revising an earlier design](../theory/theory-and-capacity-building-make-the-same-kind-of-commitment.md) is recovered.

## Recommended Next Action

Propose the comparison above in the [capacity-building note's open questions](../theory/theory-and-capacity-building-make-the-same-kind-of-commitment.md#open-questions). Require both workflows to meet the same reliability standard on every earlier task and count the trials needed to check it. At which extension, if any, does reorganizing first cost less in total than extending in place?
