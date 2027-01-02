---
description: "Google’s scoped_ptr migration distinguishes how many references need editing from how many callers must change together. The same distinction informs replacement costs for shared KB formats."
source: https://abseil.io/resources/swe-book/html/ch22.html
captured: "2027-01-01"
capture: html-body-extraction
capture_scope: excerpt
genre: practitioner-report
snapshot_sha256: 3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [large-scale changes, Rosie, type aliasing, TAP train]
---

# Ingest: Large-Scale Changes

## Classification

Chapter 22 of *Software Engineering at Google* describes internal practice through migration cases and engineering judgments rather than a controlled comparison.

Author: Hyrum Wright gives a first-person account of Google's infrastructure and its operating constraints. Adam Bender contributes the testing case study.

## Summary

Wright calls a change large-scale when its parts serve one purpose but cannot practically go into one commit. Merge conflicts, testing time and review limit how much one commit can carry. At Google, infrastructure teams typically generate edits for their users. A tool called Rosie groups edits by project and ownership for independent testing, review and submission. But splitting the edits can require changing a shared interface first. Google had more than 500,000 references to `scoped_ptr`. Where APIs took that type as a parameter, making it another name for `std::unique_ptr` let callers switch names independently.

## Quotes

> Google’s codebase had more than 500,000 references to <code>scoped_ptr</code> scattered among millions of source files.
> --- `kb/sources/.snapshots/google-large-scale-changes.md` @ `sha256:3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e` — Ch. 22, scoped_ptr case

> uses in generated code that weren’t detectable by our automated tooling. We continued to work on these manually as they were discovered by the testing infrastructure.
> --- `kb/sources/.snapshots/google-large-scale-changes.md` @ `sha256:3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e` — Ch. 22, scoped_ptr case

> <code>scoped_ptr</code> was also used as a parameter type in some widely used APIs, which made small independent changes difficult.
> --- `kb/sources/.snapshots/google-large-scale-changes.md` @ `sha256:3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e` — Ch. 22, scoped_ptr case

> In the end, we were able to finally remove <code>scoped_ptr</code> by first making it a type alias of <code>std::unique_ptr</code> and then performing the textual substitution between the old alias and the new, before eventually just removing the old <code>scoped_ptr</code> alias.
> --- `kb/sources/.snapshots/google-large-scale-changes.md` @ `sha256:3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e` — Ch. 22, scoped_ptr case

> As our experience with such changes has increased and the cost of LSCs has dropped, the threshold for approval has as well.
> --- `kb/sources/.snapshots/google-large-scale-changes.md` @ `sha256:3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e` — Ch. 22, note 13, approval threshold

> one of these header files was named <em>stl_util.h</em> and another was named <em>map-util.h</em> (note the different separators in the file names).
> --- `kb/sources/.snapshots/google-large-scale-changes.md` @ `sha256:3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e` — Filling Potholes, naming difference

> the maturity of our LSC tooling and process enabled us to do it with just a couple weeks’ worth of background-task effort. Library authors could find and apply this change en masse without having to bother end users of these files, and we were able to quantitatively reduce the number of build failures caused by this specific issue.
> --- `kb/sources/.snapshots/google-large-scale-changes.md` @ `sha256:3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e` — Filling Potholes, effort and reported result

> As the ability to make changes across our entire codebase has improved, the diversity of changes has also expanded, and we can make some engineering decisions knowing that they aren’t immutable in the future.
> --- `kb/sources/.snapshots/google-large-scale-changes.md` @ `sha256:3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e` — Filling Potholes: which work becomes possible

> As Google’s LSC tooling improved, it became easier to generate a large number of changes very cheaply, and it became equally easy for a single engineer to impose a burden on a large number of reviewers across the company.
> --- `kb/sources/.snapshots/google-large-scale-changes.md` @ `sha256:3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e` — Authorization, reviewer burden

> There are obvious technical costs here in terms of compute and storage, but the human costs in time to review a change far outweigh the technical ones.
> --- `kb/sources/.snapshots/google-large-scale-changes.md` @ `sha256:3c60eeb33f674b217db38f0ff1046439761506b2187a9295332d1382646c339e` — Note 10, cost comparison

## Connections Found

When a new capability requires replacing a shared KB format, which readers and records must change together to keep existing tasks working throughout the migration? This question addresses the cost of replacement in [the distinction between adoption and costly structural entrenchment](../theory/current-task-fit-alone-does-not-warrant-costly-entrenchment.md).

Wright reports that engineers gradually brought the behavior of `scoped_ptr` closer to that of `std::unique_ptr` before making the old name an alias. Without compatibility, changing a shared parameter type could force callers to move together. With the alias, both names denoted the same type until engineers finished replacing the old name and removed it. The case informs that cost estimate, not whether a shared format deserves adoption.

## Extractable Value

1. **Test a mix of old and new records.** A reader that accepts both formats could let records move independently, but parsing both is not enough. Run existing tasks on partially converted data and check that they still give the required results. Testing only the final state cannot expose failures specific to the mix. [experiment]
2. **Count investigation and repeated checks separately from edit generation.** Tests uncovered uses in generated code that Google’s tools missed. Engineers handled them manually. Wright also notes in “Barriers to Atomic Changes” that smaller batches make failures easier to trace but can repeat tests. For a KB migration, list which checks would run for each batch and which missed uses would need manual investigation. [quick-win]

## Limitations (our opinion)

Most reported changes aim to preserve behavior. The chapter does not test whether a learner can acquire new capabilities without losing earlier ones. Google's reported throughput depends on shared tooling, extensive tests and authority to edit across projects. The team considered but did not try migrating whole caller chains in one commit. The case therefore supplies no measured savings from aliasing to use in [comparing migration costs](../theory/current-task-fit-alone-does-not-warrant-costly-entrenchment.md#scope). The book excerpt is Chapter 22, not the separate chapters on testing and deprecation. It cannot establish how thoroughly the checks covered existing behavior or how often regressions escaped.

## Recommended Next Action

To assess [whether replacement would be costly](../theory/current-task-fit-alone-does-not-warrant-costly-entrenchment.md) for one proposed KB schema extension, compare a direct switch with a staged migration that first adds support for both formats, if feasible. For each plan, identify the smallest set of readers and records that must change together to preserve the same task results. Include the work of adding and checking compatibility in the second estimate.
