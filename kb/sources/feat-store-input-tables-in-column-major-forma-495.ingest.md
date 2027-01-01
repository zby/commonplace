---
description: "MeTTa-MOSES #495 reports faster runs and passing tests after a table migration. A follow-up disputes whether the tests still checked the same behavior."
source: https://github.com/iCog-Labs-Dev/metta-moses/pull/495
api_url: https://api.github.com/repos/iCog-Labs-Dev/metta-moses/pulls/495
captured: "2027-01-01T19:04:31.129058+00:00"
capture: gh-api
genre: github-issue
snapshot_sha256: ab2497e66076e50e0c5da7bffd202b1c5790e24dfd970f7c2655f3ab9f4ca89c
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [metta-moses, column-major layout, mux6]
---

# Ingest: Store input tables in column-major format (metta-moses #495)

## Classification

Yadelew-zemene describes a change to MeTTa-MOSES, a port of the MOSES program search system, and reports test and benchmark results as the author of [pull request #495](https://github.com/iCog-Labs-Dev/metta-moses/pull/495). The captured status is closed, which alone does not establish whether the project merged the change.

## Summary

Yadelew-zemene says most parts of MeTTa-MOSES that read the table need columns, so storing inputs by row required repeated conversions. The author changed CSV loading and table construction to store columns directly, updated dependent utilities and tests, and reports that all tests passed. On the mux6 benchmark, mean wall-clock time over five runs per version fell from 57.4 to 43.8 seconds (about 24%) after the loader, utilities and related files changed.

## Quotes

> This PR changes the internal representation of input tables from **row-major** to **column-major** to match how they are used throughout the MOSES evaluation pipeline.
> --- `kb/sources/.snapshots/feat-store-input-tables-in-column-major-forma-495.md` @ `sha256:ab2497e66076e50e0c5da7bffd202b1c5790e24dfd970f7c2655f3ab9f4ca89c` — Description

> By storing the table directly in column-major format, these conversions are eliminated, reducing runtime while keeping the external behavior unchanged.
> --- `kb/sources/.snapshots/feat-store-input-tables-in-column-major-forma-495.md` @ `sha256:ab2497e66076e50e0c5da7bffd202b1c5790e24dfd970f7c2655f3ab9f4ca89c` — Motivation and Context

> Updated the affected unit tests to use the new input table representation. - Verified that all existing tests pass.
> --- `kb/sources/.snapshots/feat-store-input-tables-in-column-major-forma-495.md` @ `sha256:ab2497e66076e50e0c5da7bffd202b1c5790e24dfd970f7c2655f3ab9f4ca89c` — How Has This Been Tested?

> Most consumers of the input table access data by **column**, while the existing representation stores it by **row**.
> --- `kb/sources/.snapshots/feat-store-input-tables-in-column-major-forma-495.md` @ `sha256:ab2497e66076e50e0c5da7bffd202b1c5790e24dfd970f7c2655f3ab9f4ca89c` — Motivation and Context

> Benchmarked using the **mux6** benchmark with: - `nEval = 1000` - `maxGen = 1` - 5 runs before and 5 runs after the change. Average wall-clock (`real`) execution time: | Before | After | Improvement | |--------:|------:|------------:| | 57.4 s | 43.8 s | **~24% faster** |
> --- `kb/sources/.snapshots/feat-store-input-tables-in-column-major-forma-495.md` @ `sha256:ab2497e66076e50e0c5da7bffd202b1c5790e24dfd970f7c2655f3ab9f4ca89c` — How Has This Been Tested?

## Connections Found

The [follow-up report](./fix-complete-the-column-major-itable-migratio-498.ingest.md) disputes the claim that the new layout preserved behavior. [Keeping the same test](../theory/keeping-the-same-test-can-require-changing-its-input.md) distinguishes updating test inputs from accepting different scores.

## Extractable Value

1. **Keep the timing tied to the version tested.** The reported speedup cannot be assigned to a version with corrected readers without another comparison. [just-a-reference]

## Limitations (our opinion)

The author gives neither per-run timings nor a separate measurement of conversion costs. The averages cannot show how variable the gain was or how much came from eliminating conversions rather than other loader and utility changes. The averages do not isolate costs to readers that need rows. As [the follow-up](./fix-complete-the-column-major-itable-migratio-498.ingest.md) illustrates, the passing tests alone did not establish that all readers still interpreted the table correctly.

## Recommended Next Action

File metta-moses #495 as a source-only reference.
