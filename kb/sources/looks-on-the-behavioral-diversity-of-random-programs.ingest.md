---
description: "In Boolean genetic programming, semantic sampling led on mean best fitness at generation 10. The lead often shrank by generation 50. The stopping generation matters when comparing initializers."
source: https://gpbib.pmacs.upenn.edu/gecco2007/docs/p1636.pdf
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: a944995cf6231908c883114acdfd4c4ce16b673e1c63f34c42b4bb0ac54d515b
ingested: "2027-01-01"
occasion: "Which changes to the organization of candidate programs made later search more or less effective, and on what evidence?"
type: types/ingest-report.md
domains: [genetic programming, semantic sampling, behavioral diversity, Boolean formulas]
tags: [improvement-loop, self-improving-systems, learning-theory]
learning_claims: true
---

# Ingest: On the Behavioral Diversity of Random Programs

## Classification

This [GECCO 2007 paper](https://gpbib.pmacs.upenn.edu/gecco2007/docs/p1636.pdf) presents a sampling algorithm and tests it in repeated experiments. Author: Moshe Looks, Department of Computer Science and Engineering, Washington University in St. Louis.

## Summary

Moshe Looks studies how the initial choice of Boolean formulas affects search in genetic programming (GP). His semantic sampler builds a collection without calling the task’s fitness function. Below a threshold on the number of possible programs (C), the collection includes all minimal formulas. At larger sizes the sampler aims for at least the sample size (N) divided by the maximum formula size (n) in distinct formulas per size. Those formulas resist the sampler’s simplification rules but need not be shortest. In separate sampling trials, nearly every formula computed a different function at six or more input variables (§3.3, Fig. 4). In separate evolution experiments, Looks compared semantic sampling with ramped half-and-half, a conventional tree initializer that rejected syntactic duplicates. With mean initial tree size approximately matched, semantic sampling led on mean best fitness at generation 10 in every reported parity and multiplexer comparison. By generation 50 the gaps were generally smaller and often inconclusive.

## Contribution assessment (our opinion)

The practical advance is a way to vary which functions search starts with while keeping average tree size close to the baseline. Measuring later fitness makes the result useful for choosing an initializer for a fixed number of generations. It leaves the mechanism open: the sampler changes both the mix of functions and the tree structures available for crossover.

## Quotes

> The second column from the right, showing mean ﬁtness after ten generations with 95% conﬁdence intervals, indicates that using semantic sampling to generate the initial sampling boosts GP’s performance, for all problems and population sizes tested. The results of the last column conﬁrm the observation in [13] that GP dynamics tend to obliterate the eﬀects of the initial sampling method in later generations – the diﬀerences that remain are of smaller magnitudes and not generally signiﬁcant.
> --- `kb/sources/.snapshots/looks-on-the-behavioral-diversity-of-random-programs.md` @ `sha256:a944995cf6231908c883114acdfd4c4ce16b673e1c63f34c42b4bb0ac54d515b` — §3.3, interpretation of Table 1

> Table 1: Experiments comparing ramped half-and-half (rhh) and semantic sampling as the initialization method for GP. The two rightmost columns show mean best fitness with 95% confidence after 10 and 50 generations of evolution, respectively.
> --- `kb/sources/.snapshots/looks-on-the-behavioral-diversity-of-random-programs.md` @ `sha256:a944995cf6231908c883114acdfd4c4ce16b673e1c63f34c42b4bb0ac54d515b` — Table 1, caption

> behavioral diversity for semantic sampling follows a qualitatively diﬀerent pattern than for uniform random sampling (compare to Figure 2). It is nearly perfect for arities of six and above, and up to several times higher than for comparable uniform random samplings for arities four and ﬁve.
> --- `kb/sources/.snapshots/looks-on-the-behavioral-diversity-of-random-programs.md` @ `sha256:a944995cf6231908c883114acdfd4c4ce16b673e1c63f34c42b4bb0ac54d515b` — §3.3, comparison with Figure 2

> Sizeseven tournaments were used for selection, with 90% crossover and 10% elitism (the defaults used in [8]).
> --- `kb/sources/.snapshots/looks-on-the-behavioral-diversity-of-random-programs.md` @ `sha256:a944995cf6231908c883114acdfd4c4ce16b673e1c63f34c42b4bb0ac54d515b` — Evolution experiments, settings

> The control was ramped half-and-half with a depth ramp of 2 to 6 and duplicate rejection.
> --- `kb/sources/.snapshots/looks-on-the-behavioral-diversity-of-random-programs.md` @ `sha256:a944995cf6231908c883114acdfd4c4ce16b673e1c63f34c42b4bb0ac54d515b` — Evolution experiments, control

> Semantic sampling was conﬁgured (by setting n, the maximum program size) to generate a uniform distribution of program sizes (starting from a single node), such that the average tree size remained within ±2 of the average size for ramped half-and-half on all experiments.
> --- `kb/sources/.snapshots/looks-on-the-behavioral-diversity-of-random-programs.md` @ `sha256:a944995cf6231908c883114acdfd4c4ce16b673e1c63f34c42b4bb0ac54d515b` — Evolution experiments, size control

> In particular, we will consider the number of unique behaviors as a fraction of the total number of programs sampled (henceforth the behavioral diversity of a sample).
> --- `kb/sources/.snapshots/looks-on-the-behavioral-diversity-of-random-programs.md` @ `sha256:a944995cf6231908c883114acdfd4c4ce16b673e1c63f34c42b4bb0ac54d515b` — Opening definition of behavioral diversity

> An important property of the scheme is that no calls of the problem-speciﬁc ﬁtness function are required.
> --- `kb/sources/.snapshots/looks-on-the-behavioral-diversity-of-random-programs.md` @ `sha256:a944995cf6231908c883114acdfd4c4ce16b673e1c63f34c42b4bb0ac54d515b` — Abstract, semantic sampling

> Note that the cache does not store duplicate programs. After Generate(N, n) has been called, the cache will contain all minimal programs up to the largest size where there are less than C programs total. For every larger size up to n, it will contain at least N/n unique, irreducible programs.
> --- `kb/sources/.snapshots/looks-on-the-behavioral-diversity-of-random-programs.md` @ `sha256:a944995cf6231908c883114acdfd4c4ce16b673e1c63f34c42b4bb0ac54d515b` — Generation procedure, cache contents

## Connections Found

The initializer makes one [search-controller decision](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md): which formulas enter the first fitness evaluation. The same selection and crossover rules then act on different starting populations. Counting distinct functions at the start would miss how much the early fitness advantage shrinks.

## Learning Claims (our opinion)

Within a run, tournaments favor fitter programs, crossover recombines their subtrees and elitism carries some programs forward unchanged. Retained programs shape the next generation. That is [learning within the run](../theory/definitions/generate-and-test-learning.md). The experimenter chose the initializer. The early fitness advantage does not show that the population learned a sampling rule or transferred one across runs or problems.

A [theory builder](../theory/definitions/theory-builder.md) acts on stated content and uses criticism of that content to guide the next round. Here the formulas state explicit mappings that the evaluator executes. Selection repeatedly uses aggregate fitness, not a stated objection to what a particular formula says.

## Extractable Value

1. **Specify the stopping generation.** The comparison in Table 1 tracks the best fitness in each run, averaged across runs. Semantic sampling's advantage at ten generations was consistent across the configurations tested. By fifty generations, the remaining differences were generally smaller and statistically inconclusive. An early lead alone gives weak grounds for choosing how to start a longer search. [quick-win]
2. **Count distinct functions separately from trees and scores.** Looks measures behavioral diversity as the number of distinct Boolean functions divided by the number of formulas sampled. Different trees can have identical truth tables. Different truth tables can earn the same score by failing on different inputs. Neither rejecting duplicate trees nor counting distinct scores measures that diversity. [just-a-reference]

## Limitations (our opinion)

The diversity plots use uniform random trees as the baseline, not the duplicate-rejecting initializer used in evolution. Matching mean tree size within two nodes leaves the size distribution and subtree composition free to differ. The trials do not isolate diversity as the cause of the early advantage. Only initialization changed, so they also do not test removing behavioral duplicates during evolution.

As in [learning inside a fixed decomposition](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), the comparison does not test the rules held fixed: tournament selection, 90% crossover and 10% elitism. Equal generation counts need not mean equal elapsed time because simplification adds work.

## Recommended Next Action

Use Table 1 in [the search-controller note](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) to show why an initializer comparison should name the stopping generation. Contrast the consistent early lead with the weaker evidence for a lasting advantage. Leave the comparison at equal elapsed time open.
