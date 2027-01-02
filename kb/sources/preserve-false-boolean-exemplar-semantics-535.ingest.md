---
description: "MeTTa-MOSES PR #535 explains how reconstruction could turn false into true. The author proposed preserving false and giving local search no adjustable controls for it."
source: https://github.com/iCog-Labs-Dev/metta-moses/pull/535
api_url: https://api.github.com/repos/iCog-Labs-Dev/metta-moses/pulls/535
captured: "2027-01-01T22:02:16.324195+00:00"
capture: gh-api
genre: github-issue
snapshot_sha256: 8528e4e25979bd6564a89ba64dee53cd35b81c09f501a64c866886f1ddd1a20d
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [MeTTa-MOSES, Boolean exemplars, logicalCanonize, candidate reconstruction]
---

# Ingest: Preserve false Boolean exemplar semantics (MeTTa-MOSES PR #535)

## Classification

Yadelew-zemene, the author of pull request #535, reports the proposed repair and its test results. The record marks the request closed but does not say whether it merged.

## Summary

MeTTa-MOSES searches for better programs by building variants of a starting program, the exemplar. Yadelew-zemene reports that during initialization, `logicalCanonize` gave both Boolean constants the same expression tree, `OR(AND())`. In the author’s account, the empty `AND` evaluates to true, so a candidate reconstructed from `false` could return `true`. The proposal keeps `False` and `false` as leaves in the tree. Because the author considers them complete values, the proposal gives them no adjustable controls (knobs) for local search. It also skips tree cleanup when finalizing candidates with a Boolean root. The author reports 11 passing regression checks.

## Quotes

> Update `logicalCanonize` to preserve `False` and `false` as Boolean leaf nodes instead of converting them into `OR(AND())`. - Skip logical knob generation for false Boolean exemplars because they already represent complete Boolean values. - Update candidate finalization to preserve Boolean-root candidates without applying tree cleanup that could change their representation.
> --- `kb/sources/.snapshots/preserve-false-boolean-exemplar-semantics-535.md` @ `sha256:8528e4e25979bd6564a89ba64dee53cd35b81c09f501a64c866886f1ddd1a20d` — Summary, Changes

> Previously, `logicalCanonize` converted both true and false Boolean constants into the same representation: `OR(AND())`. Because an empty `AND` evaluates to true, a false exemplar could be reconstructed and evaluated as true.
> --- `kb/sources/.snapshots/preserve-false-boolean-exemplar-semantics-535.md` @ `sha256:8528e4e25979bd6564a89ba64dee53cd35b81c09f501a64c866886f1ddd1a20d` — Motivation and Context

> New Boolean constant regression test: 11 checks passed. - Verified preservation of uppercase and lowercase Boolean constants and compatibility with the existing public true seed.
> --- `kb/sources/.snapshots/preserve-false-boolean-exemplar-semantics-535.md` @ `sha256:8528e4e25979bd6564a89ba64dee53cd35b81c09f501a64c866886f1ddd1a20d` — How Has This Been Tested?

## Connections Found

The [porting instructions](./metta-moses-classic-moses-as-the-oracle.ingest.md) use Classic MOSES as the reference and distinguish behavior from tree shape. [PR #509](./fix-reduct-make-true-false-the-boolean-consta-509.ingest.md) reports an ambiguity during tree cleanup: an empty node could represent a constant or a disposable placeholder. In #535, the author traces the shared tree to initialization, before cleanup.

The dispute concerns which program should return `false`. The proposal treats a change in value during reconstruction as a defect. In the [closing comment](./metta-moses-535-closing-comment-on-false-exemplars.ingest.md), Yagth defends the existing behavior: Classic scores the original `false` separately even though local search starts at `true`. Yagth reports that the proposed change leaves that local search with no variants.

## Extractable Value

1. **If reconstruction must preserve the exemplar’s value, test both constants.** We would evaluate each reconstructed candidate at its default settings, before search changes it. The public `true` exemplar alone would pass even if both candidates returned `true`. The `false` case would expose the mismatch without prescribing a tree shape. [experiment]

## Limitations (our opinion)

The description includes neither the patch nor the test assertions. We cannot tell whether the checks evaluated the reconstructed candidates at their default settings. Even a passing test of value preservation would leave open [whether the requirement serves the objective](../theory/exact-implementation-does-not-validate-a-requirement.md) of finding better programs. A constant needs no adjustment to evaluate it, but search needs a way to vary it.

## Recommended Next Action

Keep #535 alongside the closing comment as the author’s case for preserving the exemplar’s value, not as evidence that preservation improves search.
