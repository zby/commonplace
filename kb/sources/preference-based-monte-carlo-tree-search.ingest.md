---
description: "Pairwise rollout comparisons can guide puzzle search without score magnitudes. For Commonplace’s judge tests, preferences derived from scores offer a control for changes to selection."
source: https://arxiv.org/abs/1807.06286
captured: "2026-12-24"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 075aa33c98741c397115944b3e6dca14d55433b3774f319ed2de29d3769411d7
ingested: "2026-12-24"
type: types/ingest-report.md
domains: [preference-based Monte Carlo tree search, dueling bandits, relative UCB, 8-puzzle]
tags: [evaluation]
learning_claims: true
---

# Ingest: Preference-Based Monte Carlo Tree Search

## Classification

Tobias Joppen, Christian Wirth and Johannes Fürnkranz of TU Darmstadt present an algorithm, pseudocode and a controlled puzzle comparison in a [2018 arXiv preprint](https://arxiv.org/abs/1807.06286).

## Summary

Can tree search choose moves when it can tell which simulated outcome is better but not by how much? Preference-based Monte Carlo tree search (PB-MCTS) explores pairs of moves at each node, records how often one beats the other and passes just one outcome up to the parent. On the 8-puzzle, the authors gave conventional heuristic search numerical scores and PB-MCTS only comparisons derived from the same scores. At matched numbers of simulated transitions per move, the best settings produced similar win rates overall. Conventional search had an edge at 1,000 samples or fewer, where both usually lost. PB-MCTS was less sensitive to some departures from the best settings, but its branching can make a single iteration exponentially expensive in tree depth.

## Contribution assessment (our opinion)

The main advance over the single-decision dueling bandits discussed in the paper is a workable way to compare sequences of decisions. Returning one outcome per subtree keeps a large, noisy iteration from flooding the root with comparisons. The puzzle results make this a credible feasibility demonstration for tasks where only order is available. The cost of generating those outcomes leaves the method’s practical reach in deeper searches uncertain.

## Quotes

> Since two actions per node are selected, one simulation for each action is conducted in each node. Hence, the algorithm traverses a binary subtree of the already explored state space tree before selecting multiple nodes to expand. As a result, the number of rollouts is not constant in each iteration but increases exponential with the tree depth. The preference-based feedback is obtained from a pairwise comparison of the performed rollouts. In the backpropagation phase, the obtained comparisons are propagated up towards the root of the tree.
> --- `kb/sources/.snapshots/preference-based-monte-carlo-tree-search.md:421-428` @ `sha256:075aa33c98741c397115944b3e6dca14d55433b3774f319ed2de29d3769411d7`

> For the purpose of comparability, both algorithms use the same heuristic for evaluating non-terminal states, but PB-MCTS does not observe the exact values but only preferences that are derived from the returned values.
> --- `kb/sources/.snapshots/preference-based-monte-carlo-tree-search.md:548-551` @ `sha256:075aa33c98741c397115944b3e6dca14d55433b3774f319ed2de29d3769411d7`

## Connections Found

The paper supplies a control for the optimization-loop test in [Can pairwise comparison harden soft oracles?](../theory/questions/can-pairwise-comparison-harden-soft-oracles.md#test-3-optimization-loop-value). A search procedure can use pairwise feedback even when nobody makes a new judgment. Deriving preferences from existing scores lets us ask what changes when the selector uses only order before asking whether a judge does better when shown two candidates together.

## Learning Claims (our opinion)

At each node, relative upper confidence bounds on pairwise win rates guide the choice of a possible winner and its strongest plausible challenger. A tie credits each move half a win. When the same move fills both roles, the search records a visit but gets no new preference.

Under the [theory builder criteria](../theory/definitions/theory-builder.md), the counts localize observations to a state and move pair, not a stated explanation of why a move should win. Consumption is explicit: the counts affect which moves compete next. A loss can dislodge a favorite, but the algorithm states no criticism of the heuristic or of an assumption behind the choice. Iteration retains outcomes for later visits within the search, not a record of such criticism. This is learning within a search; the paper shows no transfer across puzzles. Win rates measure the resulting system’s performance, not the gain from retaining counts versus resetting them.

The [fixed update boundary](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) matters here: the search can revise which moves it favors, but not how the heuristic orders unfinished positions. Discarding magnitudes preserves every mistaken ordering of a given pair.

## Extractable Value

1. **Separate judgment from selection.** Feed the same pairwise selector either comparisons derived from independent scores or direct pairwise judgments. Only the latter gives the judge a new opportunity to discriminate between candidates. [experiment]
2. **Count work below the root.** Passing the preferred outcome upward limits each visited node to at most one comparison per iteration. It does not limit the number of simulations needed to produce that outcome. Compare search budgets in generated continuations and judgment calls, not just rounds. [quick-win]

## Limitations (our opinion)

The experiment changes the feedback, branching policy and rule for passing results up the tree together. It cannot attribute tuning sensitivity to the loss of score magnitudes alone. Both methods use Manhattan distance with linear conflicts for unfinished puzzles. The authors vary rollout length and exploration settings, not heuristic error or judge reliability. The smaller gap between best and 80th-percentile win rates therefore concerns the tested parameter grid, not robustness to noisy human or LLM preferences. Matching transition samples also leaves the cost of obtaining those preferences untested.

## Recommended Next Action

Add a third arm to [Test 3 of the pairwise-oracle plan](../theory/questions/can-pairwise-comparison-harden-soft-oracles.md#test-3-optimization-loop-value) that runs the same tournament as the direct pairwise arm but derives wins and ties from the scalar judge’s scores.
