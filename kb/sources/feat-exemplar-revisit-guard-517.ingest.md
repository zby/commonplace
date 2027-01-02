---
description: "MeTTa-MOSES #517 reports more successful runs on majority5 and parity3 when search cannot revisit a starting program. Under the same generation cap, mean run time rose nearly ninefold on majority5 but fell on parity3."
source: https://github.com/iCog-Labs-Dev/metta-moses/pull/517
api_url: https://api.github.com/repos/iCog-Labs-Dev/metta-moses/pulls/517
captured: "2027-01-01T22:02:16.344744+00:00"
capture: gh-api
genre: github-issue
snapshot_sha256: 7f271b87e76c903c39fdd54c13a8f2fb11a64830e2535850e2c6d7e236910ace
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [MeTTa-MOSES, exemplar revisit guard, Boolean tree canonicalization]
tags: [improvement-loop, self-improving-systems, learning-theory]
learning_claims: true
---

# Ingest: MeTTa-MOSES exemplar revisit guard (#517)

## Classification

In [MeTTa-MOSES pull request #517](https://github.com/iCog-Labs-Dev/metta-moses/pull/517), contributor leawi-t proposes a change to the MOSES program search method and reports benchmark results. The pull request is closed. That alone does not establish a merge.

## Summary

MOSES selects a starting program, or *exemplar*, to explore nearby variants. The proposed default allows at most one selection per normalized Boolean tree in a run. That rules out a second attempt before search can determine what it would find. With 30 seeds per condition and a 50-generation cap, leawi-t reports 11 successful runs on `majority5` versus none with unlimited revisits, but nearly nine times the mean wall time per run. On `parity3`, 25 runs succeeded versus nine, and mean run time fell. On `parity4` only one run succeeded, with the guard on. On `mux6` all runs succeeded either way.

## Quotes

> `revisit < 0`: unlimited revisits; guard disabled. - `revisit = N >= 0`: permit $N + 1$ total selections. - Default: `revisit = 0`, so each exemplar is selected at most once. `selectExemplar` now filters the metapopulation to eligible exemplars, performs roulette selection over that filtered pool, and records the visit immediately upon selection (`recordExemplarVisit`). When no eligible exemplar remains, it returns `(Error $metaPop (NO_EXEMPLAR))`; `runMoses` terminates cleanly with `(Termination: EXHAUSTED)` without looping through remaining generations.
> --- `kb/sources/.snapshots/feat-exemplar-revisit-guard-517.md` @ `sha256:7f271b87e76c903c39fdd54c13a8f2fb11a64830e2535850e2c6d7e236910ace` — Description, selection rule

> This implementation keys visit counts by a canonical Boolean-tree representation: `AND`/`OR` children are flattened, sorted, and deduplicated.
> --- `kb/sources/.snapshots/feat-exemplar-revisit-guard-517.md` @ `sha256:7f271b87e76c903c39fdd54c13a8f2fb11a64830e2535850e2c6d7e236910ace` — Design Note

> **Summary ($N = 30$ seeds per condition, $\text{maxGen} = 50$):**
> --- `kb/sources/.snapshots/feat-exemplar-revisit-guard-517.md` @ `sha256:7f271b87e76c903c39fdd54c13a8f2fb11a64830e2535850e2c6d7e236910ace` — Results, design

> | Benchmark | Condition | Solves | Solve Rate | Two-Tailed Fisher $p$ | Mean Best Raw ($\pm$ SD) | MWU $p$ (Raw) | Mean Revisits | Mean Distinct Exemplars | Avg Wall Time | | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | | **majority5** | **Guard-On (`revisit=0`)** | **11 / 30** | **36.7%** | \multirow{2}{*}{$p = 3.19 \times 10^{-4}$} | **-0.542 $\pm$ 0.509** | \multirow{2}{*}{$p = 3.06 \times 10^{-11}$} | **0.0** | **37.5** | 2248.0s | | | Guard-Off (`revisit=-1`) | 0 / 30 | 0.0% | | -2.069 $\pm$ 0.371 | | **43.7** | 4.9 | 252.0s | | **parity3** | **Guard-On (`revisit=0`)** | **25 / 30** | **83.3%** | \multirow{2}{*}{$p = 6.32 \times 10^{-5}$} | **-0.107 $\pm$ 0.315** | \multirow{2}{*}{$p = 2.41 \times 10^{-6}$} | **0.0** | **30.3** | 62.5s | | | Guard-Off (`revisit=-1`) | 9 / 30 | 30.0% | (OR = 11.7) | -0.900 $\pm$ 0.712 | | **34.4** | 5.1 | 98.0s |
> --- `kb/sources/.snapshots/feat-exemplar-revisit-guard-517.md` @ `sha256:7f271b87e76c903c39fdd54c13a8f2fb11a64830e2535850e2c6d7e236910ace` — Full Quantitative Comparison Table, first two problems

> The fixed-seed `parity3` benchmark previously solved within the old 10-generation budget by re-expanding an exemplar. With strict revisit semantics, it solves at generation **23** instead. The benchmark budget in `moses/tests/demo-problems-benchmark-test.metta` was raised to **50** generations so it continues to validate eventual successful search under the new default behavior.
> --- `kb/sources/.snapshots/feat-exemplar-revisit-guard-517.md` @ `sha256:7f271b87e76c903c39fdd54c13a8f2fb11a64830e2535850e2c6d7e236910ace` — Compatibility / Behavior Change

> | **parity4** | **1 / 30 (3.3%)**, raw: -3.034 $\pm$ 1.239 | **0 / 30 (0.0%)**, raw: -5.000 $\pm$ 1.017 | | **mux6** | **30 / 30 (100.0%)**, raw: 0.000 $\pm$ 0.000 |
> --- `kb/sources/.snapshots/feat-exemplar-revisit-guard-517.md` @ `sha256:7f271b87e76c903c39fdd54c13a8f2fb11a64830e2535850e2c6d7e236910ace` — Results, summary rows in guard-on then guard-off order

> 0.000 $\pm$ 0.000 | **30 / 30 (100.0%)**, raw: 0.000 $\pm$ 0.000 | | **Pooled (All 4)**| **67 / 120 (55.8%)** | **39 / 120 (32.5%)** |
> --- `kb/sources/.snapshots/feat-exemplar-revisit-guard-517.md` @ `sha256:7f271b87e76c903c39fdd54c13a8f2fb11a64830e2535850e2c6d7e236910ace` — Results, continuation of mux6 row through pooled total

> | Problem | revisit=0 (Guard-On) | revisit=-1 (Guard-Off) |
> --- `kb/sources/.snapshots/feat-exemplar-revisit-guard-517.md` @ `sha256:7f271b87e76c903c39fdd54c13a8f2fb11a64830e2535850e2c6d7e236910ace` — Results, summary table header for the parity4 and mux6 rows

## Connections Found

The proposed default illustrates [search allocation before decisive evaluation](../theory/open-ended-improvement-allocates-search-before-evaluation.md) on a bounded task. It excludes a starting point, not a particular edit. [Moshe Looks’s MOSES paper](./looks-scalable-estimation-of-distribution-program-evolution.ingest.md) examines edits that leave the program’s output unchanged. Selecting the same starting program twice need not produce the same edits.

## Learning Claims (our opinion)

The proposed guard records a visit at selection, regardless of what the search finds. The retained count changes which programs MOSES can select later in the run. That qualifies as [learning within a run](../theory/definitions/generate-and-test-learning.md), but the rule itself stays fixed.

A [theory builder](../theory/definitions/theory-builder.md) uses criticism of what a stated theory says to guide later work. A Boolean tree states a function, but a visit count records only how often search chose it. The report does not show a later round acting on a stated criticism of that function.

## Extractable Value

1. **Define which starting points share a retry limit.** The guard flattens, sorts and deduplicates the children of AND and OR nodes for counting. Thus `AND(x,y)` and `AND(y,x)` share a count. This is narrower than testing all Boolean equivalences. A KB search that caps attempts per question likewise needs a rule for which reformulations count as the same question. [just-a-reference]
2. **Measure search breadth and elapsed time separately.** Going from unlimited revisits to none, the reported mean number of distinct exemplars per run rose from 4.9 to 37.5 on `majority5` and from 5.1 to 30.3 on `parity3`. Mean wall time rose from 252 to 2,248 seconds on the first problem but fell from 98 to 62.5 seconds on the second. To compare success rates by a deadline, give both policies the same elapsed time limit. [experiment]

## Limitations (our opinion)

The comparison does not isolate the effect of normalizing trees from that of limiting revisits. A generation cap need not mean equal work: the guard can stop a run early if no exemplar remains eligible. Mean run time is not time to solution among successful runs.

As in [Looks’s comparison of search initializers](./looks-on-the-behavioral-diversity-of-random-programs.ingest.md), the stopping point matters. For one fixed `parity3` seed, leawi-t credits a repeat with solving the problem within ten generations. With the guard, the run succeeded at generation 23. The report supplies no trace to verify which step produced the earlier solution. Filtering the pool can also change later draws. Raising the test limit to 50 generations preserves a check for eventual success but drops the ten-generation requirement.

## Recommended Next Action

Use `parity3` to illustrate the [open question of how to evaluate a search policy](../theory/open-ended-improvement-allocates-search-before-evaluation.md#open-questions). Pair the higher success rate under the guard with the author’s account of one productive repeat. Counting repeats alone cannot tell us what search would lose by excluding them.