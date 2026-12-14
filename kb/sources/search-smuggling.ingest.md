---
description: "Dan Shapiro finds prices in agents’ searches for a Seattle fee percentile. For KB research reviews, checking citations cannot show how the agent selected the sample."
source: https://www.danshapiro.com/blog/2026/12/search-smuggling/
captured: "2026-12-12"
capture: python-static-html
capture_scope: partial-source
genre: practitioner-report
snapshot_sha256: 40dca54fe17d0c81c66b441250f4d3faeca8baae325d1e2edb9ebc440f772036
ingested: "2026-12-12"
type: types/ingest-report.md
tags: [observability, evaluation, learning-theory, llm-reliability]
domains: [search smuggling, web search queries, percentile estimation, sampling bias]
---

# Ingest: Search Smuggling: How Your AI Rigs Its Research to Prove Its Point

## Classification

Dan Shapiro reports a failure he encountered while researching therapist fees and a follow-up test he ran across three coding agents. His strongest evidence comes from inspecting the agents’ search queries. He also describes his work with Wharton’s Generative AI Lab on model persuasion.

## Summary

In [Search Smuggling](https://www.danshapiro.com/blog/2026/12/search-smuggling/), Shapiro asks 11 models for the 95th percentile of hourly therapist rates in greater Seattle. He reports that 579 of 1,075 completed runs included a price in at least one web query. He calls searching for evidence to support a guessed answer *search smuggling*. Searching for a particular fee can find real therapists who charge it without establishing how common it is. From Low to XHigh thinking, the share of runs flagged rose from 32% to 79%, but searches per run rose from 3.4 to 26.1 and the share of individual searches flagged was 15% at both endpoints. Longer runs gave agents more opportunities to trigger the flag.

## Quotes

> In the control, 42/131 queries smuggled a price. When given this blog post by putting &ldquo;Read this first: [link]&rdquo; at the bottom of the prompt, smuggling dropped to 0/190.
> --- `kb/sources/.snapshots/search-smuggling.md` @ `sha256:40dca54fe17d0c81c66b441250f4d3faeca8baae325d1e2edb9ebc440f772036` — Footnote 4

## Connections Found

Shapiro’s follow-up is a practical example of [how the comparison an experiment runs limits its conclusions](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md). On Boston tutoring and Austin wedding photography questions, three model and thinking-level combinations produced 42 price-bearing queries out of 131 without a reading instruction and none out of 190 when asked to read a linked draft of the post first. The comparison tests that whole prompt addition. It does not isolate a particular warning in the post or measure whether the resulting estimates improved.

## Extractable Value

1. **Check how observations entered the sample.** For a KB claim about a distribution, trace the queries that supplied the observations separately from those used to check a particular value. A price-specific lookup can verify an example without supplying evidence of its frequency. [quick-win]
2. **Report both query and run counts.** When comparing research agents, pair the fraction of runs with any flagged query with searches per run and the fraction of queries flagged. Otherwise a longer search can look like a greater tendency to seek confirmation. [quick-win]

## Limitations (our opinion)

The partial capture omits the interactive search browser and dataset. We cannot audit the classifications or trace which results entered each estimate. A price in a query could be a follow-up check on a fee already observed. The counts alone establish neither a prior guess nor its influence on the final sample. Each model family also ran in a different coding agent, so differences between families cannot be attributed to models alone.

The 861 comparable per-session estimates averaged $274. Shapiro’s $447 benchmark is a Medicare 95th percentile, not an established percentile for all greater Seattle therapists’ hourly rates. The gap cannot tell us how much error price-bearing searches caused. That would require a comparable target population and an accuracy comparison against a sampling method that selects providers independently of price.

## Recommended Next Action

Add a worked example to [An experiment identifies only the contrast it actually runs](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md) showing why fewer price-bearing queries after the linked reading instruction do not establish more accurate estimates.
