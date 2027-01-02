---
description: "Two families of small decision trees test whether local choices reproduce whole-tree choices. A three-option counterexample separates this guarantee from the ability to compare revisions locally."
source: https://arxiv.org/abs/1208.1154
captured: "2026-12-24"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 475c13b1ca055aa2a6657e477ebb8207b5021abd2990f6c5cb4c8717c402ed50
ingested: "2026-12-24"
type: types/ingest-report.md
domains: [subtree perfectness, conditional choice functions, imprecise probability, E-admissibility]
tags: [evaluation, robust-comparison]
---

# Ingest: Identifying Subtree Perfectness in Decision Trees

## Classification

Nathan Huntley and Matthias C. M. Troffaes present a decision-theory theorem and worked counterexamples in this [2012 preprint](https://arxiv.org/abs/1208.1154). They refer readers to their earlier formal treatment for the general proof.

## Summary

Suppose a single decision maker chooses complete contingent plans in advance. At each node included in at least one selected plan, subtree perfectness requires exact agreement between two sets: the continuations of selected plans through that node and the plans selected by solving the subtree alone, conditional on the events leading there. For rules that choose among gambles (rewards specified for every state), Theorem 2 reduces the test for all finite trees to two families. One puts a menu of options on one chance branch with a fixed gamble on the other; the other lets the decision maker choose between two menus. The rule must pass for every admissible conditioning event and every instance of both families. Expected utility passes with strictly positive chance probabilities. A complete, transitive ranking alone is insufficient: under maximin, a shared worst outcome on the other chance branch can erase a strict local preference.

## Contribution assessment (our opinion)

Knowing when a decision can be reconsidered locally matters when several plans remain defensible. Relative to the authors’ earlier characterization, the main advance appears to be making failures easy to locate: the two tree shapes separate the effect of an outside option from the effect of a shared contingency. The worked examples demonstrate that diagnostic value even though checking a rule in general still requires an argument over entire families of trees.

## Quotes

> Let a decision tree T , a node N in T , and a choice function be given. Carry out the operations of restricting the solution of T to N , and solving the restriction of T to N . The choice function is called subtree perfect for T at N if either • the restriction of the solution is empty (that is, N is not part of any strategy in the solution of T ); or • the restriction of the solution equals the solution of the restriction.
> --- `kb/sources/.snapshots/identifying-subtree-perfectness-in-decision-trees.md:1026-1031` @ `sha256:475c13b1ca055aa2a6657e477ebb8207b5021abd2990f6c5cb4c8717c402ed50`

## Connections Found

The paper gives a second use for the three alternatives in [Generate-and-test learning needs only a local comparison](../theory/generate-and-test-learning-needs-only-a-local-comparison.md). B beats A, while C is incomparable with both. The note uses this pattern to rule out a single score that reproduces the comparisons. Section 3.2.2 shows what happens if a selector keeps every undominated option: it keeps A and C locally, but B and C overall. Only C survives when the overall choice is restricted to the local menu. The comparison never cycles, yet the sets disagree. This limits what one can infer from local selection without disputing that it suffices to run the loop.

## Extractable Value

1. **Test both directions of agreement.** An outside rival can eliminate a local survivor, as above. Conversely, in Example 9 a common payoff of 0 on the other chance branch makes plans yielding 1 and 2 locally tie under maximin. A check that merely finds one shared winner misses both failures. [quick-win]
2. **Keep track of which model supports each choice.** E-admissibility retains a plan if it maximizes expectation under at least one plausible probability model. In Example 6 both options at each of two nodes survive locally, and the whole-tree solution reproduces both local sets. Yet only two of four combinations survive: each model supports a different pair. Combining local winners freely loses the requirement that one model support the entire plan. [just-a-reference]

## Limitations (our opinion)

The theorem treats strategies with identical rewards in every state alike. It cannot certify a revision procedure that also judges how a result was obtained unless those distinctions enter the model. Nor does a pairwise rule for accepting a change specify which set of plans to retain when comparisons stay open. Finally, failure of exact agreement does not by itself rule out efficient pruning: the authors describe backward induction schemes that recover the whole-tree solution even when some local winners drop out.

## Recommended Next Action

Add the A–B–C menu example to the scope section of [Generate-and-test learning needs only a local comparison](../theory/generate-and-test-learning-needs-only-a-local-comparison.md) to distinguish absence of cycles from preservation of the full set of local choices.
