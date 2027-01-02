---
description: "Tests tree-guided search over LLM-generated heuristic functions inside fixed solvers, with a worked example of why a low-scoring candidate can be worth revisiting."
source: https://raw.githubusercontent.com/mlresearch/v267/main/assets/zheng25o/zheng25o.pdf
captured: "2026-12-15"
capture: pdftotext
capture_scope: partial-source
genre: scientific-paper
snapshot_sha256: b66c331bef50a99b7a118994d84b80884cd88dda52ea23635a4f9cb596c49a60
ingested: "2026-12-15"
type: types/ingest-report.md
learning_claims: true
tags: [improvement-loop, self-improving-systems, learning-theory, evaluation]
domains: [monte-carlo-tree-search, automatic-heuristic-design, evolutionary-program-search]
---

# Ingest: Monte Carlo Tree Search for LLM-Based Automatic Heuristic Design

## Classification

This [ICML 2025 paper](https://raw.githubusercontent.com/mlresearch/v267/main/assets/zheng25o/zheng25o.pdf) proposes an algorithm and reports benchmark comparisons, repeated runs, and component ablations. Authors: Zhi Zheng, Zhuoliang Xie, Zhenkun Wang, and Bryan Hooi, affiliated with the National University of Singapore and Southern University of Science and Technology.

## Summary

MCTS-AHD uses Monte Carlo tree search to decide which LLM-generated Python heuristics to develop further. It retains candidates in a tree, uses measured performance and visit counts to choose where to branch, and can prompt the model with code, descriptions, and scores from an entire line of descent. With the solver, function interface, and scoring setup specified for each task, the complete method often beats the tested population-based alternatives at roughly comparable numbers of candidate evaluations. The paper reports gains on several combinatorial benchmarks and mixed results on synthetic Bayesian optimization tasks. It tests search for better functions inside supplied solvers, not search for better solver boundaries or scoring rules.

## Contribution assessment (our opinion)

Prematurely discarding candidates is a consequential problem when generating and testing their successors is expensive. The likely contribution here is not tree search itself but a tested way to use candidate lineage both to direct search and to inform new proposals. The population baselines and component ablations make the case for the combined method more persuasive than the illustrative search traces alone. They leave the source of the advantage uncertain, which narrows the claim to a useful design for the tested settings rather than a general advantage of trees over populations.

## Quotes

No source quotes have been retained yet.

## Connections Found

This is a bounded example of [choosing which branches to develop before decisive evaluation is available](../theory/open-ended-improvement-allocates-search-before-evaluation.md). Scores can rank the functions already tested, but they cannot score a descendant that has not been generated. In the paper's traveling-salesman example (Appendix G), search through a candidate outside the top ten led to the run's best next-city function within a fixed step-by-step tour constructor. That illustrates the difference between selecting a function to use and selecting a branch to explore; it does not validate this controller for open-ended KB work.

[FunSearch](mathematical-discoveries-program-search-large-language-models.ingest.md) provides a concrete comparison: both methods score generated functions inside supplied solvers, but FunSearch samples programs from island populations while MCTS-AHD chooses branches and can supply their lineage to the proposer. The benchmark compares complete systems where both are tested, not tree retention against island retention with proposal and initialization held fixed.

## Learning Claims (our opinion)

The paper's *heuristic evolution* changes executable functions, not model weights or the search algorithm. Mutation and crossover prompts propose new function bodies using retained code, descriptions, and scores. The system executes new functions on a design dataset, then propagates the best child values and updates visit counts to steer later expansion. The tree keeps low scorers available without treating them as winners. The runner admits only top scorers to its elite reference set and returns the best observed function. Those two reject-capable decisions resemble [generate-and-test learning](../theory/definitions/generate-and-test-learning.md); logging every candidate in the tree is not itself selection. The effective update space is the behavior that code can express through the supplied function interface. The outer solver, scoring rule, and data used to rank candidates cannot change in response to a failure, an instance of the boundary in [Learning inside a fixed decomposition inherits its mistakes](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md).

Against the [theory builder](../theory/definitions/theory-builder.md) conditions, the evidence is uneven:

- **Localized content:** Strong at function level: each candidate has identifiable executable code and a short description. A recorded lineage separates successive candidates, not independently testable claims within a candidate.
- **Consumption:** Clear in the protocol: the solver executes the stated function and later proposals receive earlier implementations. The separate contribution of the prose descriptions is less clear.
- **Content-directed criticism:** Partial at most. The model is prompted to identify useful design choices, but a function's aggregate score tests the whole candidate. It does not show which stated design choice succeeded or failed, and the paper does not establish a retained, testable record of such diagnoses.
- **Iteration:** Clear for performance feedback within a run: scores change future branch choices and which examples can enter prompts. Iteration on stated criticisms is not established.

Persistence is shown across rounds of a run. Testing the returned function on held-out instances supports improved capacity to solve later instances in some tested settings, relative to the reported baselines and inside the same solver boundary. It does not show that the search system carries lessons into new runs or improves how it searches.

## Extractable Value

1. **Separate a candidate's current score from the value of developing it.** The traveling-salesman trace shows why a fixed solver with an executable scoring rule can still benefit from considering low-ranked parents: one such branch produced the best function of that run. It gives Commonplace a concrete search-allocation example without establishing how often branch retention pays. [quick-win]
2. **Test lineage as proposal context separately from lineage as search state.** Table 5 removes the path-based proposal action inside the existing tree design. With fixed constructive solvers and function interfaces, the reported mean gap worsens on the traveling-salesman and knapsack tasks. That contrast tests omitting the action, not whether ancestry is better context than an equally sized set of non-ancestor examples. This distinction makes a controlled comparison of revision histories possible. [experiment]

## Limitations (our opinion)

The whole-method comparisons change search policy, prompt actions, and in some cases initialization or seed requirements together. A controller comparison with matched proposal rules, starting information, and token or time budgets would help separate the value of revisiting low-ranked branches from the value of different prompts or extra computation. Evaluation counts do not equal compute: Appendix F.3 reports eight hours for the tree method against four for EoH on the ant-colony traveling-salesman setup. The component ablations test variants of the tree method, not alternative solver decompositions. Likewise, the code-to-description step changes how descriptions are produced and adds a model call; its ablation does not verify that those descriptions are faithful.

The benchmarks rely on executable functions with readily measured objective values. An early plateau in a population baseline does not prove that it reached a local optimum, and an example of a successful low-ranked branch does not say how often revisiting one is worthwhile. The partial text capture garbles parts of the plots and layout, so it cannot establish exact curve values or resolve all presentation ambiguities. No implementation was inspected or experiments reproduced for this report.

## Recommended Next Action

Add Appendix G's traveling-salesman lineage example to [Open-ended improvement must allocate search before decisive evaluation is available](../theory/open-ended-improvement-allocates-search-before-evaluation.md) as a bounded illustration of why a candidate's current score need not settle whether to develop it further.
