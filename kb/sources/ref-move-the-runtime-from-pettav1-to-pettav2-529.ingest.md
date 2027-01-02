---
description: "MeTTa-MOSES #529 reports a test failure visible only when swapping PeTTa versions between two revisions. New assertions check for duplicate results even though expected values stayed the same."
source: https://github.com/iCog-Labs-Dev/metta-moses/pull/529
api_url: https://api.github.com/repos/iCog-Labs-Dev/metta-moses/pulls/529
captured: "2027-01-01T22:02:16.332563+00:00"
capture: gh-api
genre: github-issue
snapshot_sha256: ff3226882ccbd726a72e8f2f525bbd1f92fa33c490832dec59a73131d8171bae
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [MeTTa-MOSES, PeTTaV2, unify, duplicate results]
tags: [evaluation]
---

# Ingest: MeTTa-MOSES #529 — Move the runtime from PeTTaV1 to PeTTaV2

## Classification

In [pull request #529](https://github.com/iCog-Labs-Dev/metta-moses/pull/529), author Yagth reports testing two revisions of the MeTTa-MOSES application on two versions of its PeTTa runtime. The pull request is closed, which alone does not establish a merge.

## Summary

Yagth reports that all 106 test files passed on the first commit with PeTTaV1 and on the second with PeTTaV2, the latter also in continuous integration. Switching runtimes without switching commits exposed the same failing file in both directions: `unify`. The second commit changed the declared type of unevaluated arguments from `Expression` to `Atom` to reflect a change in meaning upstream. The migration also changed how one test calls `lruCache` and added 35 `collapse` assertions to detect duplicate results. Yagth reports no change to expected values.

## Quotes

> It changes the unevaluated argument types from `Expression` to `Atom`, because the meanings swapped upstream.
> --- `kb/sources/.snapshots/ref-move-the-runtime-from-pettav1-to-pettav2-529.md` @ `sha256:ff3226882ccbd726a72e8f2f525bbd1f92fa33c490832dec59a73131d8171bae` — Description, commit 2

> PeTTaV1 is about 300 commits behind upstream. On the current upstream, `dev` passes only 1 of 106 test files.
> --- `kb/sources/.snapshots/ref-move-the-runtime-from-pettav1-to-pettav2-529.md` @ `sha256:ff3226882ccbd726a72e8f2f525bbd1f92fa33c490832dec59a73131d8171bae` — Motivation and Context

> | Tree | PeTTaV1 | PeTTaV2 | |---|---|---| | commit 1 | 106/106 | 105/106 (`unify`) | | commit 2 | 105/106 (`unify`) | 106/106, also in CI | - **Test changes:** no assert is removed, and no expected value changes.
> --- `kb/sources/.snapshots/ref-move-the-runtime-from-pettav1-to-pettav2-529.md` @ `sha256:ff3226882ccbd726a72e8f2f525bbd1f92fa33c490832dec59a73131d8171bae` — How Has This Been Tested?

> `lru-cache-test` changes its call shape for the new `lruCache` API. - `general-helper-functions-test` and `list-methods-test` get 35 new `collapse` asserts, which catch duplicate results.
> --- `kb/sources/.snapshots/ref-move-the-runtime-from-pettav1-to-pettav2-529.md` @ `sha256:ff3226882ccbd726a72e8f2f525bbd1f92fa33c490832dec59a73131d8171bae` — Test changes

> **Demo problems** (7 problems, 5 alternating rounds, seed 0): all runs give the same results. - The search speed is the same on both runtimes. - PeTTaV2 adds a fixed load cost of about 2 to 4 s per process.
> --- `kb/sources/.snapshots/ref-move-the-runtime-from-pettav1-to-pettav2-529.md` @ `sha256:ff3226882ccbd726a72e8f2f525bbd1f92fa33c490832dec59a73131d8171bae` — Demo problems

> PeTTaV2 is upstream PeTTa `ee5cacb`, plus a fix for a type-inference loop and the `--profile` flag.
> --- `kb/sources/.snapshots/ref-move-the-runtime-from-pettav1-to-pettav2-529.md` @ `sha256:ff3226882ccbd726a72e8f2f525bbd1f92fa33c490832dec59a73131d8171bae` — Description, runtime version

## Connections Found

The `lruCache` change raises the question in [Keeping the same test can require changing its input](../theory/keeping-the-same-test-can-require-changing-its-input.md): does the new call still ask the same question? An unchanged expected value cannot settle that without comparing the two API contracts. Even when the question stays the same, a test may need to check how often the answer occurs. The new `collapse` assertions target that property in two other test files.

## Extractable Value

1. **Preserve the expected count when translating a test.** If a KB lookup should return one note exactly once, both `[Harbors]` and `[Harbors, Harbors]` pass a membership check. Compare the returned list with the expected single entry before removing duplicates. [quick-win]
2. **Test each revision on both runtimes.** Testing only the intended pairings would have missed the `unify` failures. The separate report that only one of 106 files passed on the development branch concerns upstream PeTTa. PeTTaV2 includes patches to upstream, so that result cannot stand in for testing the development branch on V2. [just-a-reference]

## Limitations (our opinion)

The report gives no `unify` failure trace or test varying only the argument declarations. The results identify which pairings failed the suite, not which edit was responsible or whether the fault lay in the application or its tests. Yagth describes what the new assertions check, not an observed change in how often results appeared.

On seven demo problems over five alternating rounds, Yagth reports the same results and search speed on both runtimes, with about two to four seconds of extra load time per V2 process. All rounds used seed 0. Agreement on those runs does not establish correctness or agreement on other seeds.

## Recommended Next Action

In the [lookup example](../theory/keeping-the-same-test-can-require-changing-its-input.md), make the count explicit when the test switches from note titles to numbers. The requirement “Harbors alone” translates to `[17]`, not merely a list containing `17`. A result of `[17, 17]` would expose the difference.
