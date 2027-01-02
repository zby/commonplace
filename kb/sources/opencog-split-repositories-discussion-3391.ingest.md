---
description: "OpenCog’s repository split illustrates why allowing merges despite test failures differs from not running dependent tests. A participant also reported components missing from two installation routes."
source: https://github.com/opencog/opencog/issues/3391
api_url: https://api.github.com/repos/opencog/opencog/issues/3391
captured: "2027-01-01T22:08:23.084433+00:00"
capture: gh-api
capture_scope: partial-source
genre: github-issue
snapshot_sha256: 56d6a6ef8ad4b3513b9bf6610ab5538f5eb53e40b7e32a274dc36b191456088b
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [OpenCog, repository splitting, octool, CircleCI]
tags: [architecture]
---

# Ingest: Split OpenCog into multiple GitHub repos! (#3391)

## Classification

In [OpenCog issue #3391](https://github.com/opencog/opencog/issues/3391), linas proposed moving components of the software project into separate repositories. Another participant, vsbogd, questioned what the split would achieve and later reported specific gaps in testing and installation.

## Summary

The proposer wanted commits to the experimental spacetime server to go through even if unit tests failed. The September 2019 report concerned a different question: did the tests run? According to vsbogd, the `cogutil` and `atomspace` automated test jobs were designed to run all dependent components’ tests, but after the split they did not run the suites for `learn`, `spacetime`, `pattern-index` and `attention`. The same participant reported components missing from both the development container and the `octool` installation. In the earlier policy debate, vsbogd had argued that teams could own separate directories in one repository but agreed that different release and merge policies called for separate repositories.

## Quotes

> Different repos can have different owners, different merge policies" -- so, for example, the space-time server, which is pre-alpha, should allow any kind of merges and breakages; a spacetime server commit should not be held up because unit tests fail.
> --- `kb/sources/.snapshots/opencog-split-repositories-discussion-3391.md` @ `sha256:56d6a6ef8ad4b3513b9bf6610ab5538f5eb53e40b7e32a274dc36b191456088b` — linas, 20 December 2018

> Regarding code ownership I don't see big difference with using separate folders.
> --- `kb/sources/.snapshots/opencog-split-repositories-discussion-3391.md` @ `sha256:56d6a6ef8ad4b3513b9bf6610ab5538f5eb53e40b7e32a274dc36b191456088b` — vsbogd, 20 December 2018

> Release process is more complex thing if we need to have different release and merge policies then we need to use different repos.
> --- `kb/sources/.snapshots/opencog-split-repositories-discussion-3391.md` @ `sha256:56d6a6ef8ad4b3513b9bf6610ab5538f5eb53e40b7e32a274dc36b191456088b` — vsbogd, 20 December 2018

> I had also hoped/planned to use the pattern miner instead of having the one-two-three step of MI-pairs->MST->disjuncts->factorization but the pattern-miner does not give me graph factors.
> --- `kb/sources/.snapshots/opencog-split-repositories-discussion-3391.md` @ `sha256:56d6a6ef8ad4b3513b9bf6610ab5538f5eb53e40b7e32a274dc36b191456088b` — linas, 25 February 2019

> we can continue to improve both, and see which one does better at extracting structure for which kinds of problems.
> --- `kb/sources/.snapshots/opencog-split-repositories-discussion-3391.md` @ `sha256:56d6a6ef8ad4b3513b9bf6610ab5538f5eb53e40b7e32a274dc36b191456088b` — linas, 25 February 2019

> After moving repo parts into separate repos the following functionality is not available in `opencog-dev:cli` docker and via `octool` installation: - `ure` - `miner` - `learn`
> --- `kb/sources/.snapshots/opencog-split-repositories-discussion-3391.md` @ `sha256:56d6a6ef8ad4b3513b9bf6610ab5538f5eb53e40b7e32a274dc36b191456088b` — vsbogd, 5 September 2019, first three entries

> `cogutil`, `atomspace`, CircleCI configs were designed to run unit tests for all dependent components. But after separation the following unit tests are not executed: - `learn` - `spacetime` - `pattern-index` - `attention`
> --- `kb/sources/.snapshots/opencog-split-repositories-discussion-3391.md` @ `sha256:56d6a6ef8ad4b3513b9bf6610ab5538f5eb53e40b7e32a274dc36b191456088b` — vsbogd, 5 September 2019, test jobs

> Closing. This task project is more or less completed. All the parts that seemt o be indpendently useful outside of the chatbot framework have been moved to their own repos.
> --- `kb/sources/.snapshots/opencog-split-repositories-discussion-3391.md` @ `sha256:56d6a6ef8ad4b3513b9bf6610ab5538f5eb53e40b7e32a274dc36b191456088b` — linas, 8 July 2021

## Connections Found

The issue illustrates why [the scope of an edit need not match the scope of validation](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md). A team could let a spacetime change through despite a failing test and still want to know whether a change to an upstream component breaks spacetime. A test that runs without blocking a merge supplies evidence that an omitted test cannot supply in that job. The same distinction applies if a KB moves a shared schema: documents that still use it can still break when it changes.

## Extractable Value

1. **Check test execution separately from merge policy.** For each dependent suite, record where it should run and which merges a failure should block. Compare that plan with actual runs. The [CircleCI report](https://github.com/opencog/opencog/issues/3391#issuecomment-528239862) identifies missing runs, not whether anyone intended to omit them. [quick-win]
2. **Check what users get through each supported installation route.** Moving the source does not ensure that an installer includes it. The [installation report](https://github.com/opencog/opencog/issues/3391#issuecomment-528232685) lists `ure`, `miner` and `learn` among the omissions from both `opencog-dev:cli` and `octool`. [quick-win]

## Limitations (our opinion)

The capture includes the opening post and all 16 comments, but not linked pages, code changes or the event timeline. The discussion does not establish which suites ran before the moves, whether replacement jobs ran elsewhere or whether installation coverage recovered. In July 2021, linas closed the issue as largely complete because the components that seemed useful outside the chatbot framework had moved. That judgment does not establish that independent policies reduced coordination costs compared with directory ownership.

## Recommended Next Action

Consider adding the reported CircleCI gaps to the [note on localized changes and their impact](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md) to illustrate why missing test runs do not establish that fewer checks were needed.
