---
description: "MeTTa-MOSES changed table layout and expected scores together. The reported regression shows how a passing test can hide a broken handoff when a migration should preserve behavior."
source: https://github.com/iCog-Labs-Dev/metta-moses/pull/498
api_url: https://api.github.com/repos/iCog-Labs-Dev/metta-moses/pulls/498
captured: "2027-01-01T19:04:31.133506+00:00"
capture: gh-api
genre: github-issue
snapshot_sha256: ef7b68222d7e7aaa8224f91465133765f855c9c17e19a530cacd2c591cfac5c9
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [MeTTa-MOSES, mkITable, column-major migration, regression testing]
tags: [evaluation]
---

# Ingest: MeTTa-MOSES #498 — completing the column-major ITable migration

## Classification

Yagth describes the proposed repair and test results in [pull request #498](https://github.com/iCog-Labs-Dev/metta-moses/pull/498). The captured status, closed, does not say whether it merged.

## Summary

Yagth reports that after [#495](./feat-store-input-tables-in-column-major-forma-495.ingest.md) the CSV loader supplied columns, but scoring and parts of feature selection still read rows. Individual files remained internally consistent. The tests passed despite the disagreement between files. In two scoring tests, even the expected results had changed to match the faulty output. Yagth describes updating consumers and fixtures and restoring earlier scores because changing storage order should preserve the truth table.

## Quotes

> #495 switched the `mkITable` payload to column-major, but only in the CSV loader and part of the feature-selection helpers. The scoring engine, the demo tables, `smd.metta` and `incremental-feature-selection.metta` kept reading that same payload row-major.
> --- `kb/sources/.snapshots/fix-complete-the-column-major-itable-migratio-498.md` @ `sha256:ef7b68222d7e7aaa8224f91465133765f855c9c17e19a530cacd2c591cfac5c9` — Description

> Each file stayed internally self-consistent, so CI went green while the two halves of the pipeline disagreed about the layout of the very same table: `--inputFile` runs were scored against transposed columns, and `--fsAlgo` runs computed mutual information between arbitrary rows. A transpose re-encodes the same truth table, so the expectations #495 rewrote to match the buggy output are **restored**, not adjusted: `input-file-test` asserts a best score of 0 again, and the `score-deme-test` Cscores are back to their pre-#495 values.
> --- `kb/sources/.snapshots/fix-complete-the-column-major-itable-migratio-498.md` @ `sha256:ef7b68222d7e7aaa8224f91465133765f855c9c17e19a530cacd2c591cfac5c9` — Motivation and Context

> Every changed expectation was diffed against the pre-#495 tree to confirm it is a restoration rather than a new value.
> --- `kb/sources/.snapshots/fix-complete-the-column-major-itable-migratio-498.md` @ `sha256:ef7b68222d7e7aaa8224f91465133765f855c9c17e19a530cacd2c591cfac5c9` — How Has This Been Tested?

## Connections Found

This case illustrates the broken handoff in [A check can pass without testing what the user needs](../theory/exact-implementation-does-not-validate-a-requirement.md). Even a test that ran through scoring could miss the mismatch once its expected result came from the faulty pipeline. The [instructions for comparing the port with the original C++ program](./metta-moses-classic-moses-as-the-oracle.ingest.md) likewise distinguish behavior from structure. Here the reference for expected scores was the project before #495, not a reported comparison with Classic.

## Extractable Value

1. **Review changes to expected behavior separately from fixture conversions.** For a KB format migration, the example records may need rewriting while the answers a downstream reader should recover stay fixed. Comparing expected answers with the pre-migration version can expose a regression that regenerating them from the new reader would conceal. [quick-win]
2. **Choose a case that makes the competing interpretations visibly different.** A non-square table forces row and column counts to differ. Check the values that the scoring step receives, not just the table dimensions at the loader. [experiment]

## Limitations (our opinion)

The description supplies neither the patch nor test logs. Restoring earlier scores checks continuity, not [whether those scores were correct to begin with](../theory/exact-implementation-does-not-validate-a-requirement.md). The report does not isolate how much each change contributed to the passing tests.

## Recommended Next Action

Add the changed score expectations to [A check can pass without testing what the user needs](../theory/exact-implementation-does-not-validate-a-requirement.md) as an example of a handoff test losing its ability to detect a regression when its expected result changes with the implementation.
