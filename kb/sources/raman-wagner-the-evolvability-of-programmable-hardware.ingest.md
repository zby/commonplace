---
description: "In simulated circuits, edits that preserve every output can change which functions lie one edit away. How to measure that change separately from success at a task."
source: https://pmc.ncbi.nlm.nih.gov/articles/PMC3033018/
captured: "2027-01-01"
capture: trafilatura
capture_scope: full-source
doi: "10.1098/rsif.2010.0212"
genre: scientific-paper
snapshot_sha256: dd998784848f36560852cb715ed5045f7b084b2422584480fc8df079d4e0ce90
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [evolvable hardware, neutral networks, mutational robustness, Cartesian genetic programming]
tags: [improvement-loop, self-improving-systems, learning-theory]
learning_claims: true
---

# Ingest: The evolvability of programmable hardware

## Classification

Karthik Raman and Andreas Wagner report a simulation study with explicit rules for sampling circuits, changing them and measuring their behavior. Wagner's earlier work on biological robustness supplies the conjecture they test in an engineered system.

## Summary

Two circuits can compute the same function yet offer different starting points for the next change. Raman and Wagner simulate arrays of gates with four input and four output bits. An edit changes a gate type, a connection or a mapping between the array and its inputs or outputs. The authors find large *neutral networks*: sets of circuits connected by edits that preserve the entire Boolean function. In the 4 × 4 example (§2.6), after six such changes, over two-thirds of the distinct functions then one edit away had been unavailable in one edit at the start.

## Contribution assessment (our opinion)

A designer who must keep a circuit working might still want to prepare it for a new task. Counting implementations of the current function tells that designer little. The study's main contribution is to follow paths between working implementations and measure how much the available alternatives change along the way. That establishes room for exploration in the model. It leaves open how readily a designer can find a useful alternative.

## Quotes

> We studied here a computational model of digital electronic circuits with various sizes.
> --- `kb/sources/.snapshots/raman-wagner-the-evolvability-of-programmable-hardware.md` @ `sha256:dd998784848f36560852cb715ed5045f7b084b2422584480fc8df079d4e0ce90` — §3

> let us first define a circuit's neighbourhood as comprising all its neighbours, circuits that differ from it by a single elementary change. We explored different neighbourhoods on a neutral network through function-preserving random walks that start with a circuit *C*<sub>0</sub>.
> --- `kb/sources/.snapshots/raman-wagner-the-evolvability-of-programmable-hardware.md` @ `sha256:dd998784848f36560852cb715ed5045f7b084b2422584480fc8df079d4e0ce90` — §2.6

> Even after as few as six changes of the starting circuit *C*<sub>0</sub>, over two-thirds of the functions found in the neighbourhood are new, that is, they do not occur in the neighbourhood of *C*<sub>0</sub>.
> --- `kb/sources/.snapshots/raman-wagner-the-evolvability-of-programmable-hardware.md` @ `sha256:dd998784848f36560852cb715ed5045f7b084b2422584480fc8df079d4e0ce90` — §2.6, Figure 4b

## Connections Found

A [generate-and-test learning loop](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md#open-questions) generates candidates, evaluates them and retains a choice for later use. The study suggests a way to investigate the first step: compare the sets of behaviors that a single edit can produce. Even with [fixed rules for what can change](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), moving to a different implementation can change the set.

## Learning Claims (our opinion)

The authors study adaptation by separating what the walk keeps from what the researchers count. Each step retains a circuit that still computes the original function. The researchers compare the functions one edit away with two baselines: those available from any earlier step and those available from the starting circuit alone. Neither comparison guides the walk.

The circuit description specifies the gates and their connections. The simulator uses those choices to compute outputs. Rejecting a change because the outputs differ tests the whole circuit. It supplies no diagnosis of which gate to revise.

Commonplace, a framework for agent-operated knowledge bases, uses [learning](../theory/definitions/generate-and-test-learning.md) for a retained change that alters later behavior. Here the retained circuit can change which alternatives the search tries next. The rule for choosing steps stays fixed. The walk need not improve the chances of meeting a later requirement.

## Extractable Value

1. **Separate new options from differences already present.** For two versions of an instruction that pass the same cases, record how each behaves on held-out tasks before editing. For example, count distinct sets of documents an agent selects, ignoring differences in how the agent describes the same set. Compare new sets from edits to both versions against new sets from two batches of edits to just one. Match total effort and check that the edits still pass the original cases. Repeat each unchanged instruction on the same held-out tasks to estimate variation unrelated to edits. [experiment]
2. **Count functions separately from edits.** A circuit can have many edits that leave it working yet few distinct new functions nearby. Counting each function once prevents an outcome reached by many edits from dominating a measure of variety. [quick-win]

## Limitations (our opinion)

The authors sampled 20 million 4 × 4 circuits uniformly, not 20 million functions uniformly. Of the 1,000 functions used in many analyses, 750 were among the most frequent. Connecting sampled implementations does not establish that every implementation belongs to one network. Likewise, a short minimum distance between two sets of implementations says little about the cost of reaching a target from a given starting circuit: the search may first have to find the right departure point.

The authors vary array size, not the rules that define one edit. Preserving a Boolean function need not preserve timing or power use on silicon. For instructions, even agreement on a test suite can hide differences elsewhere. A [comparison of search strategies](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) would also need to ask which proposals prove useful. Variety alone can count many ways to fail.

## Recommended Next Action

Propose the two-version comparison above for the [open question about measuring search range](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md#open-questions).
