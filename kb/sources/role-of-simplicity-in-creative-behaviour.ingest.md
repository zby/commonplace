---
description: "Tests unexpected simplicity as a guide to choosing reachable grid patterns, distinct from rewarding improvement in a learned compressor."
source: https://arxiv.org/abs/1612.08657
captured: "2026-12-15"
capture: pdftotext
capture_scope: partial-source
doi: "10.48550/arXiv.1612.08657"
genre: scientific-paper
snapshot_sha256: a50e26b8d0ed61c3c22cfaa5d6bc4bc77992c9f50340c8045be66d76ef073ce8
ingested: "2026-12-15"
occasion: "Can unexpected simplicity guide open-ended creative search, and how does that relate to compression progress?"
type: types/ingest-report.md
tags: [goal-prioritization]
domains: [simplicity-theory, poietic-generator, unexpected-simplicity, compression-progress]
---

# Ingest: Role of Simplicity in Creative Behaviour: The Case of the Poietic Generator

## Classification

This [arXiv paper](https://arxiv.org/abs/1612.08657) derives a decision rule from Simplicity Theory and evaluates it in a simulation as a proof of principle. Authors: Antoine Saillenfest and Jean-Louis Dessalles (Télécom ParisTech/LTCI), and Olivier Auber (ECCO/VUB and the Global Brain Institute), who created the original Poietic Generator.

## Summary

Can a system keep finding new goals without a predetermined final picture? In a simplified Poietic Generator, each agent controls one cell of a shared grid. The agents score a target by subtracting its description length and its cost to reach from the current grid from its cost to reach from a reference grid. They consider only nearby targets, reset the shared reference when a target is reached, and make random moves when no target is desirable. With identical one-cell agents, a fixed catalog of shapes, and costs based on differing cells and a fixed shape code, the two-color 5×5 simulation sought a wider range of patterns at an intermediate search radius than at either extreme: a small radius exposed no desirable targets, while a large one favored uniform grids. The rule guides successive goal choices within a supplied catalog; it neither invents new shapes nor learns a better compressor.

## Contribution assessment (our opinion)

Choosing what to pursue without a fixed endpoint is an important problem for computational creativity. The paper's clearest contribution is a testable rule that separates a target's simplicity and initial difficulty from its current reachability. The small simulation shows that this rule, combined with random moves and reference resets, can sustain visits to varied predefined patterns. That is a useful existence result. Without comparisons against simpler ways of ranking or switching targets, it does not show that unexpected simplicity is what produces the variety, much less that it explains human creative choices.

## Quotes

> He also defines interest as the time-derivative of the best compression an observer can achieve from the situation (Schmidhuber 2009).
> --- `kb/sources/.snapshots/role-of-simplicity-in-creative-behaviour.md:71-73` @ `sha256:a50e26b8d0ed61c3c22cfaa5d6bc4bc77992c9f50340c8045be66d76ef073ce8`

> In our simplified version of the Poietic Generator (SPG), each cell of the matrix consists in one pixel.
> --- `kb/sources/.snapshots/role-of-simplicity-in-creative-behaviour.md:156-157` @ `sha256:a50e26b8d0ed61c3c22cfaa5d6bc4bc77992c9f50340c8045be66d76ef073ce8`

> We showed that a simple strategy, the “principle of maximum unexpectedness”, leads to seemingly creative actions. From the definition of unexpectedness as complexity drop between generation and description (formula (2)), we derived the strategy of maximum of desirability (rules (6) and (7)) that continually looks for simple patterns within reach.
> --- `kb/sources/.snapshots/role-of-simplicity-in-creative-behaviour.md:529-533` @ `sha256:a50e26b8d0ed61c3c22cfaa5d6bc4bc77992c9f50340c8045be66d76ef073ce8`

## Connections Found

This paper offers an action-selection counterpart to [Conversational interest favors cases likelier to shorten explanations](../theory/conversational-interest-favors-cases-likelier-to-shorten-explanations.md). The game uses a generation–description gap to *produce* a striking state from a fixed catalog under a fixed code and move model. The note uses the gap in an *observed* case as a reason to investigate whether a rival causal account explains the evidence more economically. The grid result does not test that conjecture.

The main contrast is with [Schmidhuber's compression-progress account](./schmidhuber-formal-theory-creativity.ingest.md). Both offer criteria for choosing what to pursue without a fixed final product, but they score different changes. The grid rule compares costs from two states using the same code and move model; resetting the reference changes what is desirable without improving either model. Compression progress compares old and improved predictors on the same observations and favors actions expected to yield such gains. Reaching a state that is cheap to describe is not evidence that the observer has learned to describe anything better.

## Extractable Value

1. **Separate what looks promising from what is now cheap to check.** The grid rule separates the generation–description gap from the remaining work to reach a target. For a KB investigation, this suggests ranking compact candidate explanations not just by how striking the motivating case is, but also by the cost of the next discriminating check. Judge any resulting compression separately by comparing the old and revised accounts on the same observations, including what each leaves unexplained. This is a proposed transfer, not a result of the grid experiment. [experiment]
2. **Specify what happens when no candidate is worth pursuing.** With the fixed pattern catalog, cell-distance metric, and one-cell moves, a narrow search radius left the random fallback to do the work, while a wide one favored uniform patterns. An intermediate radius gave more variety in that setup. For KB search, this suggests making both the candidate boundary and the fallback explicit: widening the search and generating different candidates change different parts of the procedure. [quick-win]

## Limitations (our opinion)

The horizon sweep varies the maximum cell distance at which a target is considered. It does not compare alternative representations, move sets, or scoring rules. A matched comparison with a rule that uses only description cost and current distance, holding the catalog, reset and fallback fixed, could test whether reference-relative difficulty adds anything. The reported transition frequencies come from a single run, and the same catalog supplies both the targets and the description measure. Visits to its shapes are not an independent measure of creativity. As in the [conversational-interest conjecture](../theory/conversational-interest-favors-cases-likelier-to-shorten-explanations.md), a separate outcome measure is needed to tell whether a promising cue paid off. No human judgments or KB search outcomes are tested. The text capture includes captions but omits graphics and original layout, so the plotted trajectories and figure examples cannot be independently inspected from it.

## Recommended Next Action

Draft a pilot test for [Conversational interest favors cases likelier to shorten explanations](../theory/conversational-interest-favors-cases-likelier-to-shorten-explanations.md) that compares ranking KB anomalies by unexpected simplicity alone versus also accounting for the cost of the next discriminating check, using the same cases and investigation budget and measuring realized joint explanation savings on the same observations.
