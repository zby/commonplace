---
description: "MOSES reduced the share of Boolean edits that left outputs unchanged. Separate JOIN trials tested how modeling edit dependencies affected evaluations to optimum, not whether rebuilding neighborhoods helped search."
source: https://gpbib.pmacs.upenn.edu/gecco2007/docs/p539.pdf
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: e91527bcadb840ad27a8c2490d26f97233563793765c890d59a0334e3d5f2802
ingested: "2027-01-01"
occasion: "Which changes to the organization of candidate programs made later search more or less effective, and on what evidence?"
type: types/ingest-report.md
domains: [MOSES, estimation-of-distribution program evolution, Boolean formula neighborhoods, JOIN]
tags: [improvement-loop, self-improving-systems, learning-theory]
learning_claims: true
---

# Ingest: Scalable Estimation-of-Distribution Program Evolution

## Classification

Moshe Looks of Washington University in St. Louis presents his own algorithm in a [GECCO 2007 paper](https://gpbib.pmacs.upenn.edu/gecco2007/docs/p539.pdf). He measures how edits affect random formulas and compares repeated searches on parity, multiplexer, ORDER and TRAP problems.

## Summary

MOSES builds a neighborhood of possible edits around an exemplar program. A population sharing those choices is a *deme*. MOSES divides search effort among demes and samples combinations of edits within each one. On random Boolean formulas, a smaller share of single edits left the output unchanged when Looks combined formula simplification with a redesign of the edits. Did that help search find solutions? The search comparison in a different language, JOIN, varied the sampling model instead. Both variants used the same neighborhood rules without simplification. Modeling dependencies among edits took more evaluations to reach the optimum on ORDER at size 40 but fewer on TRAP at sizes 36 and 42.

## Contribution assessment (our opinion)

Many distinct program trees can compute the same function. Where the prototype-tree methods Looks discusses align programs by node position, MOSES models edits to a particular program. The paper’s strongest contribution is to show how to measure the redundancy of those choices directly. Whether less redundant edits improve scaling remains open.

## Quotes

> Representation-building MOSES consists of three basic steps: reduction to normal form, neighborhood enumeration, and neighborhood reduction.
> --- `kb/sources/.snapshots/looks-scalable-estimation-of-distribution-program-evolution.md` @ `sha256:e91527bcadb840ad27a8c2490d26f97233563793765c890d59a0334e3d5f2802` — §2

> in the domain of Boolean formulae, where the semantic distance between two formulae is simply the Hamming distance between their corresponding truth-tables.
> --- `kb/sources/.snapshots/looks-scalable-estimation-of-distribution-program-evolution.md` @ `sha256:e91527bcadb840ad27a8c2490d26f97233563793765c890d59a0334e3d5f2802` — §2.1

> instead of creating two separate binary parameters for the insertion/removal of a subformula and its negation, a single ternary parameter (present / absent / negated) is created. Figure 3 left shows the distribution of behaviors and unique behaviors among the syntactic neighbors of random formulae,2 as a proportion of the total neighborhood size. Only neighbors which are behaviorally diﬀerent from the source formula are shown. The data are based on one thousand random formulae with one hundred literals. Most local perturbations of large random formulae have no eﬀect – 96% of them for arity ﬁve, and 91% for arity ten
> --- `kb/sources/.snapshots/looks-scalable-estimation-of-distribution-program-evolution.md` @ `sha256:e91527bcadb840ad27a8c2490d26f97233563793765c890d59a0334e3d5f2802` — §2.2, Figure 3

> Figure 3 right shows the same computations, using the representation-building process described above to deﬁne the neighborhood. In contrast to the results for syntactic neighborhood structures, only 10% of the perturbations in representation-building neighborhoods have no eﬀect (for both arities ﬁve and ten).
> --- `kb/sources/.snapshots/looks-scalable-estimation-of-distribution-program-evolution.md` @ `sha256:e91527bcadb840ad27a8c2490d26f97233563793765c890d59a0334e3d5f2802` — §2.2, Figure 3

## Connections Found

MOSES illustrates how retention can shape search in a [generate-and-test learning loop](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md): a selected program can become the exemplar for a new deme. That changes which edits the new population can combine. The language and the rules for building neighborhoods stay fixed. A change in local choices need not make any previously unreachable behavior possible over a whole run.

## Learning Claims (our opinion)

Within a deme, MOSES fits a Bayesian network to the edit settings of high-scoring programs. It samples new combinations, scores the programs and replaces less promising members. The univariate variant, uMOSES, updates sampling probabilities but treats settings as independent. Both learn within a run because survivors shape later proposals. Comparing them tests the benefit of modeling dependencies, not of retention itself. The paper shows no carryover across runs or problems.

Does the optimizer act as a [theory builder](../theory/definitions/theory-builder.md), using criticism of stated content to guide the next round? Boolean formulas have identifiable subexpressions, and evaluation executes the mapping each formula states. But a poor score can eliminate a formula without identifying what is wrong with any clause. Simplification applies supplied logical identities. Neither process shows the optimizer stating and reusing a criticism of the formula.

## Extractable Value

1. **Distinguish changed outputs from distinct outputs.** On 1,000 random 100-literal formulas, ordinary local edits left the truth table unchanged 96% of the time with five inputs and 91% with ten. In the constructed neighborhoods, only 10% did so at either input count (§2.2, Fig. 3). Different edits can still produce the same changed truth table. Looks also reports a larger share of distinct neighbors differing from the exemplar on few inputs, not an absolute count per formula. The builder simplifies formulas, filters redundant edits and can replace separate switches for a term and its negation with one present/absent/negated choice. The comparison tests these changes together. [experiment]
2. **Compare evaluations to the same endpoint.** Both JOIN variants reached the optimum in all 50 runs per setting. On ORDER at size 40, independent sampling averaged 24,201 evaluations versus 27,551 with dependencies. On TRAP at size 42, it took 471,155 versus 399,335 (§3.2, Fig. 5). Looks reports both differences as significant. ORDER sums output bits; TRAP scores groups of three bits in a way that can mislead greedy search. The opposite results motivate testing whether interactions matter, but the tasks also differ in size. [experiment]
3. **Check simplification separately.** Looks compared pairs of formulas before and after simplification. Their truth-table distances stayed fixed. After simplification, the plots show a closer association between small tree-edit distances and small truth-table distances (§2.1, Fig. 2). This describes distances between formulas, not the effect of simplification alone on the share of ineffective edits. [just-a-reference]

## Limitations (our opinion)

The share of distinct behaviors among single edits to random formulas does not tell us how often search samples them. MOSES samples combinations around selected exemplars, and even distinct neighbors need not improve the score. As [Learning inside a fixed decomposition inherits its mistakes](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) explains, varying the model does not test the rules held fixed. Neither comparison isolates the benefit of creating new demes or restricting recombination to a deme. Looks suggests that repeatedly starting from good programs helped uMOSES on TRAP but proposes rather than runs the hill-climbing control.

Evaluation counts exclude model fitting, which Looks reports cost about as much as fitness evaluation on five-input parity. Some published JOIN rivals counted near-optimal results. On six-input parity, MOSES succeeded in three of ten runs and uMOSES in one of ten under the eight-million-evaluation cap (§3.1). These comparisons establish neither a runtime advantage nor a comparable measure of behavioral distance for KB revisions.

## Recommended Next Action

Use MOSES to illustrate the open question in [Learning inside a fixed decomposition inherits its mistakes](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): distinguish the edits a new exemplar makes available locally from the fixed rules that generate them, and mark the search benefit of rebuilding neighborhoods as untested.
