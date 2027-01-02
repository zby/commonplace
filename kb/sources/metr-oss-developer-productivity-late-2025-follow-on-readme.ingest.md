---
description: "METR’s follow-on README distinguishes effort forecasts from recorded implementation time and warns that selection complicates interpretation of the estimated effect of AI permission."
source: https://raw.githubusercontent.com/METR/Measuring-Late-2025-AI-on-OSS-Devs/main/README.md
captured: "2027-01-01"
capture: curl-raw-markdown
capture_scope: full-source
genre: code-repository
snapshot_sha256: 775cfd473b65b474b1e79dd3c47349374276e1d7f1ea69df6ec9104d72cfc0d1
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [open-source developer productivity, AI permission, task selection, implementation time]
tags: [evaluation]
---

# Ingest: Open Source Developer Productivity — Late 2025 Follow-on Study Results (README)

## Classification

METR documents its own study in the [repository README](https://raw.githubusercontent.com/METR/Measuring-Late-2025-AI-on-OSS-Devs/main/README.md). It defines the released fields and describes how to run the analysis rather than presenting the numerical results.

## Summary

Developers forecast the minutes each issue would take with and without AI. METR then randomly assigned each issue to allow or disallow AI. METR warns that changed expectations about AI’s usefulness may have increased selection, making the estimated effect of AI permission hard to interpret. The warning does not distinguish who participated from which issues they submitted. The README specifies a regression of log total implementation time on AI permission and log forecast time without AI. It defines separate fields for initial work and changes after review but does not say how to compute the total. The analysis covers all developers and repeats the regression separately for returning and new developers. All issues that returning developers completed were new.

## Quotes

> `id`: a unique, randomly generated ID for each issue. - `developerId`: an integer ID for each developer. - `treatmentAssignment`: either "AI-allowed" or "AI-disallowed" - issues are randomly assigned. - `status`: what state the issue is in (`incomplete`, `complete`, or `ditched`). Note that invalid issues from cheating developers are filtered out of this dataset.
> --- `kb/sources/.snapshots/metr-oss-developer-productivity-late-2025-follow-on-readme.md` @ `sha256:775cfd473b65b474b1e79dd3c47349374276e1d7f1ea69df6ec9104d72cfc0d1` — Data specification: identifiers, assignment, listed statuses

> `estimatedTimeWithAI`: how long (in minutes) the developer expects the issue to take with AI access (input before randomization). - `estimatedTimeWithoutAI`: how long (in minutes) the developer expects the issue to take without AI access (input before randomization). - `createdAt`: when the issue was randomized. - `lastModified`: when the issue was last modified. - `initialImplementationTime`: time (in minutes) to complete the initial implementation. - `postReviewImplementationTime`: time (in minutes) to address post-review changes. - `estimatedTimeOtherTreatment`: developer's post-completion estimate of how long it would have taken them to complete this issue in the other treatment would have taken (in minutes).
> --- `kb/sources/.snapshots/metr-oss-developer-productivity-late-2025-follow-on-readme.md` @ `sha256:775cfd473b65b474b1e79dd3c47349374276e1d7f1ea69df6ec9104d72cfc0d1` — Data specification: estimates and recorded work

> log(totalImplementationTime) ~ ai_treatment + log(estimatedTimeWithoutAI)
> --- `kb/sources/.snapshots/metr-oss-developer-productivity-late-2025-follow-on-readme.md` @ `sha256:775cfd473b65b474b1e79dd3c47349374276e1d7f1ea69df6ec9104d72cfc0d1` — Regression specification

> Due to changes in expectations of AI usefulness, we believe these new results are subject to increased selection that renders the results hard to interpret.
> --- `kb/sources/.snapshots/metr-oss-developer-productivity-late-2025-follow-on-readme.md` @ `sha256:775cfd473b65b474b1e79dd3c47349374276e1d7f1ea69df6ec9104d72cfc0d1` — Study selection warning

> For clarity: all issues completed by panel developers were _new_ issues, not from the original study).
> --- `kb/sources/.snapshots/metr-oss-developer-productivity-late-2025-follow-on-readme.md` @ `sha256:775cfd473b65b474b1e79dd3c47349374276e1d7f1ea69df6ec9104d72cfc0d1` — Panel flag

> This runs three regressions: one on all developers, one on panel developers only, and one on new developers only.
> --- `kb/sources/.snapshots/metr-oss-developer-productivity-late-2025-follow-on-readme.md` @ `sha256:775cfd473b65b474b1e79dd3c47349374276e1d7f1ea69df6ec9104d72cfc0d1` — Regression groups

## Connections Found

As [the experimental contrast note](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md) explains, the comparison depends on what varied independently. METR varied AI permission, not how developers organized earlier work. Time spent revising after review does not tell us whether earlier capabilities still worked.

The README helps interpret [METR’s task data](./metr-late-2025-ai-on-oss-devs-data.ingest.md). It distinguishes the two forecasts made before assignment from a developer’s estimate after completion of how long the alternative would have taken. None is an observed cost under the alternative.

## Extractable Value

1. **Check which proposed changes enter the comparison.** To compare two ways of organizing earlier KB work, forecast effort under both arrangements from comparable information before deciding which proposals to include. Compare the forecast savings for included and omitted proposals. This can reveal whether the test favors changes expected to benefit, but not which changes nobody proposed. [experiment]

## Limitations (our opinion)

The README lists `incomplete`, `complete` and `ditched`. Its status list and filtering statement do not establish which statuses occur in the released data or which enter the regression.

Random assignment can support a comparison among submitted issues even if developers withhold the issues on which they expect the largest savings. Adjusting for forecast time without AI cannot recover those issues. The forecasts could be wrong, so this example implies no direction or size of bias in actual savings. Selection can also occur after assignment: if AI permission affects completion, comparing only completed issues could leave the groups with different mixes of difficulty.

## Recommended Next Action

Pilot an eligibility log for the KB comparison. Record both forecasts and the inclusion decision for every proposal, then track completion by assignment. Count an addition as successful only after checking both the new capability and earlier behavior.
