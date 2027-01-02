---
description: "Hyperon’s PR author cited possible effects on PLN and Pattern Miner when agreeing not to merge a cache change. The only reported performance loss was on one example, not a result for either project."
source: https://github.com/trueagi-io/hyperon-experimental/pull/558
api_url: https://api.github.com/repos/trueagi-io/hyperon-experimental/pulls/558
captured: "2027-01-01T22:08:23.098989+00:00"
capture: gh-api
capture_scope: partial-source
genre: github-issue
snapshot_sha256: 441d033f1ae95852ed14f9be172ebbe06f5b0aa02dae76a87aade720dd58e4f8
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [Hyperon, interpreter evaluation cache, minimal-MeTTa, Pattern Miner]
---

# Ingest: Turn off evaluation cache in interpreter (#558)

## Classification

[OpenCog Hyperon PR #558](https://github.com/trueagi-io/hyperon-experimental/pull/558) records a proposed change to the interpreter for Hyperon's programming language, MeTTa. The author, vsbogd, changed position in an exchange with Necr0x0Der on 31 January 2024. The pull request was closed at capture.

## Summary

To fix #553, vsbogd proposed turning off the interpreter's evaluation cache. The author attributed a roughly 20% performance drop on one example to the proposed fix. Given the planned move to cache-free minimal MeTTa, vsbogd expected the cost to matter little. Necr0x0Der agreed that the migration made the change safe but questioned its necessity: “bhv integration” would proceed another way. The commenter also asked about effects on two other projects, PLN and Pattern Miner. Citing those possible effects, vsbogd agreed not to merge the change.

## Quotes

> Fixes #553, the price is some decrease of the performance. About 20% on SICP example. Taking into account we anyway plan to migrate to minimal MeTTa which doesn't use caching it should not be an issue.
> --- `kb/sources/.snapshots/hyperon-turn-off-evaluation-cache-discussion-558.md` @ `sha256:441d033f1ae95852ed14f9be172ebbe06f5b0aa02dae76a87aade720dd58e4f8` — Opening post, vsbogd

> I wonder if it is an issue for other projects like PLN or Pattern Miner... I agree that migration to minimal metta makes this change safe, but do we really need it? bhv integration will be done in a different way in any case.
> --- `kb/sources/.snapshots/hyperon-turn-off-evaluation-cache-discussion-558.md` @ `sha256:441d033f1ae95852ed14f9be172ebbe06f5b0aa02dae76a87aade720dd58e4f8` — Necr0x0Der, 10:29 UTC

> Ok, I agree that it may have some consequences for PLN and Pattern Miner, so lets not merge it.
> --- `kb/sources/.snapshots/hyperon-turn-off-evaluation-cache-discussion-558.md` @ `sha256:441d033f1ae95852ed14f9be172ebbe06f5b0aa02dae76a87aade720dd58e4f8` — vsbogd, 11:28 UTC

## Connections Found

The [OpenCog Hyperon overview](./opencog-hyperon-framework-for-agi.ingest.md) looks to minimal MeTTa for programmable control over inference. The PR illustrates a separate decision during the transition: accepting that the migration would make a change safe did not settle whether the existing interpreter needed it.

## Extractable Value

1. **The author's stated reason.** The final reply cites possible consequences for PLN and Pattern Miner, not the separate objection about integration. This is evidence about the author's position, not evidence that either project slowed down. [just-a-reference]

## Limitations (our opinion)

The opening post and both issue comments leave “bhv integration” unexplained. The capture excludes the patch, linked issue and event timeline, so it cannot establish how disabling the cache would fix #553 or what ultimately shipped. The author identifies the workload only as a “SICP example” and gives no metric, baseline or procedure. The percentage therefore establishes neither a specific increase in runtime nor the effect of changing the cache setting alone.

## Recommended Next Action

Keep this discussion as a source-only reference for why the author backed away from disabling Hyperon's evaluation cache.
