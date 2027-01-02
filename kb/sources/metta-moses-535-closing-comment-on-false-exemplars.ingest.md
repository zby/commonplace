---
description: "Yagth reports that Classic MOSES scores false separately but starts local search at true with 32 adjustable controls. The proposed MeTTa-MOSES change gave false none."
source: https://github.com/iCog-Labs-Dev/metta-moses/pull/535#issuecomment-7734712297
api_url: https://api.github.com/repos/iCog-Labs-Dev/metta-moses/issues/comments/7734712297
captured: "2027-01-01T22:02:47.739330+00:00"
capture: gh-api
capture_scope: full-source
genre: github-issue
snapshot_sha256: 09ec386436497dab0e87213d40697fa54d0955a9cac784fc211591d25104d8d4
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [MeTTa-MOSES, false exemplars, logical_canonize, deme construction]
tags: [improvement-loop, self-improving-systems, learning-theory]
learning_claims: true
---

# Ingest: MeTTa-MOSES #535 — scoring false and starting local search at true

## Classification

Classic MOSES and MeTTa-MOSES search for programs. In a [pull-request comment](https://github.com/iCog-Labs-Dev/metta-moses/pull/535#issuecomment-7734712297), Yagth explains the decision to close #535 because the existing behavior matched Classic. Yagth describes running Classic and reports a comparison of two MeTTa-MOSES branches.

## Summary

In Yagth’s account, Classic scores the original program (the exemplar) separately from the starting point for local search. In the reported run, `false` scored −2. Classic converted either Boolean constant to the same template for generating variants, `or(and())`. The template had 32 adjustable controls (knobs) and returned `true` at its default settings. Yagth reports that the [proposal to preserve `false`](./preserve-false-boolean-exemplar-semantics-535.ingest.md) gave that exemplar zero knobs, leaving its local population (deme) no variants to explore. On a small truth table for `(X1 xor X2) ∧ X3 ∧ X4` over 90 seeds, Yagth reports that `dev` found a perfect program 62 times and the proposed branch 43 times.

## Quotes

> I checked it against classic and I'm going to close it, since the current behaviour is actually what classic does.
> --- `kb/sources/.snapshots/metta-moses-535-closing-comment-on-false-exemplars.md` @ `sha256:09ec386436497dab0e87213d40697fa54d0955a9cac784fc211591d25104d8d4` — Closing decision

> Classic's `logical_canonize` (`build_knobs.cc:150-157`) turns *any* boolean constant into `or(and())`, so `false` gets the same knobs as `true` and its deme starts from `true`. I ran classic with `-e false` and it builds the same 32-knob prototype as `-e true`, and the center instance evaluates as `true`. The `false` exemplar itself is still scored on its own (−2 there),
> --- `kb/sources/.snapshots/metta-moses-535-closing-comment-on-false-exemplars.md` @ `sha256:09ec386436497dab0e87213d40697fa54d0955a9cac784fc211591d25104d8d4` — Classic run

> With this change a `FALSE` exemplar gets 0 knobs, so its deme does no search at all. On a small `(X1 xor X2) ∧ X3 ∧ X4` table over 90 seeds, `dev` found the perfect program 62 times and this branch 43 times,
> --- `kb/sources/.snapshots/metta-moses-535-closing-comment-on-false-exemplars.md` @ `sha256:09ec386436497dab0e87213d40697fa54d0955a9cac784fc211591d25104d8d4` — Branch comparison

## Connections Found

The comment illustrates the [distinction between search and evaluation](../theory/anatomy-of-the-generate-and-test-learning-loop.md#search-determines-what-enters-consideration). The score describes how well `false` performs. The template determines where local search starts and which changes it can propose.

## Learning Claims (our opinion)

The Boolean expressions state rules a reviewer can inspect. Yagth objects to the proposed change in how the optimizer builds variants. The comparison tests search rules supplied by developers. It does not show the optimizer revising those rules itself.

The comment does not show how a score affected the next round of search or which candidates the optimizer kept for later use. The higher success count for `dev` does not show that the optimizer retained a change that altered later behavior or improved its capacity on future tasks.

## Extractable Value

1. **Check the original score, the default candidate and the available variants separately.** For a minimal input, record the original program’s score and evaluate the template with every control untouched. Then inspect the controls and try a change before selection. An unchanged final program alone cannot distinguish a lack of variants from rejection of every variant. [experiment]

## Limitations (our opinion)

Yagth does not say which exemplars the 90-seed comparison used or give branch revisions, search budgets or per-seed traces. The 43 successes show that the proposed branch could find a perfect program, not how it did so. The [proposal](./preserve-false-boolean-exemplar-semantics-535.ingest.md) also changes candidate cleanup. The branch comparison cannot isolate the effect of removing the knobs or tell us how a template that returned `false` by default but still allowed changes would perform.

## Recommended Next Action

Use #535 in the [proposal-selection note’s search section](../theory/anatomy-of-the-generate-and-test-learning-loop.md#search-determines-what-enters-consideration) to illustrate why the original program’s score cannot tell us where local search starts or what it can change.
