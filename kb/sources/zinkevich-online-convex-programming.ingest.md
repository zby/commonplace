---
description: "Zinkevich's online convex-programming regret bounds provide a technical basis for direct, gateless evidence-responsive updates and their assumptions."
source: https://www.cs.cmu.edu/~maz/publications/techconvex.pdf
captured: "2026-07-21"
capture: pdf-read
genre: scientific-paper
snapshot_sha256: b830b36d362f2c173740eb28cb6e09f13b329d5343b2b9f7837b8eaeb8f869b8
ingested: "2026-07-21"
type: types/ingest-report.md
tags: [learning-theory, self-improving-systems, improvement-loop, continual-learning]
domains: [online-learning, regret, self-improving-systems, optimization]
---

# Ingest: Online Convex Programming and Generalized Infinitesimal Gradient Ascent

## Classification

A Carnegie Mellon technical report that defines an online optimization model, proves regret bounds, and applies the algorithm to repeated games. The author signal is strong for the mathematical claims, but this is a theoretical result rather than a report on an implemented Commonplace-like system.
Author: Martin Zinkevich, Carnegie Mellon University; CMU-CS-03-110 (February 2003).

## Summary

The paper defines online convex programming as choosing each feasible point before seeing that round's convex cost function. Its Greedy Projection update takes a gradient step on the revealed cost and projects back into the feasible set; with a square-root-decaying learning rate, average regret against the best fixed feasible point tends to zero under boundedness, differentiability, bounded gradients, gradient access, and projection access. It also gives dynamic-regret and lazy-projection bounds, then shows that repeated games are online linear programs and that generalized infinitesimal gradient ascent (GIGA) is universally consistent. The important Commonplace-facing result is architectural: the gradient/error signal directly determines an adopted update, without a separately represented candidate or reject-capable gate.

## Quotes

> Algorithm 1 Greedy Projection Select an arbitrary x1  F and a sequence of learning rates 1, 2, . . .  R+. In time step t, after receiving a cost function, select the next vector xt+1 according to: xt+1 = P xt - tct(xt) .
> --- `kb/sources/.snapshots/zinkevich-online-convex-programming.md` @ `sha256:b830b36d362f2c173740eb28cb6e09f13b329d5343b2b9f7837b8eaeb8f869b8` — Section 2, Algorithm 1 (Greedy Projection)

## Connections Found

Repo-local discovery read `kb/sources/COLLECTION.md`, the connect-report type, the notes titles/descriptions, and the complete `self-improving-systems` tag head. Scoped body searches for `regret`, `gradient`, `online convex`, `universal consistency`, `projection`, and `oracle` followed [A proposal-selection improvement loop requires search, evaluation, and operative retention](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md), [Self-improving system](../theory/definitions/self-improving-system.md), [Evidence bearing on an improvement objective](../theory/definitions/evidence-bearing-on-an-improvement-objective.md), and [Real self-improving systems occupy combinations no single rung captures](../theory/evidence/real-self-improving-systems-occupy-combinations-no-rung-captures.md). The source is a technical basis/evidence anchor for those notes: it supplies the concrete direct-determination case that the notes distinguish from proposal-selection, and it makes the cumulative-but-opaque gradient example mathematically precise. No durable source-to-source connection was strong enough to retain.

## Extractable Value

1. **Direct determination is a complete improvement architecture without a gate.** The update consumes the revealed gradient and is always adopted; this grounds the architecture-neutral definition's claim that evidence-responsiveness does not require reject-capable evaluation. [quick-win]
2. **Regret gives a precise improvement objective and horizon.** Comparing cumulative online cost with the best fixed feasible comparator, and showing sublinear regret, supplies a reusable objective for distinguishing evidence-responsive adaptation from mere reaction. [quick-win]
3. **Projection is an explicit feasibility-preservation operation.** The update separates unconstrained evidence-driven movement from the mechanism that keeps the retained state inside the admissible organization, a useful pattern when mapping gradient-like updates onto bounded artifact or policy spaces. [experiment]
4. **Cumulativity can be opaque yet real.** Each next gradient is evaluated at and applied to the retained parameter state, supporting the pathway-profile example that cumulative improvement does not imply reflective, readable self-representation. [quick-win]
5. **The guarantee depends on strong mathematical assumptions.** Bounded closed feasible sets, bounded gradients, differentiability (or a computable subgradient), and algorithmic gradient/projection access define the regime in which the guarantee holds; these assumptions identify what an operational analogue would need to make explicit. [deep-dive]

## Limitations (our opinion)

This is a theoretical adversarial-sequence result, not evidence that an agent or knowledge base improves its own behavior. The feasible set, convex costs, gradients, and projection oracle are supplied by the problem designer; the paper does not address how a real system discovers an objective, validates a proxy, chooses a boundary, or prevents a bad objective from being optimized consistently. The static comparator and dynamic path-length bounds are informative but do not establish generalization to non-convex, non-stationary, discrete, or human-judged artifact changes. A simpler account of the Commonplace relevance is therefore enough: the paper formalizes one direct update mechanism, while the KB's governance and oracle questions remain outside its scope.

## Recommended Next Action

Update [A proposal-selection improvement loop requires search, evaluation, and operative retention](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md) with a source link to this snapshot and one sentence naming Zinkevich's Greedy Projection/GIGA result as the canonical direct-determination counterexample to a required acceptance gate; preserve the existing online-gradient citation as the conceptual pointer and use this ingest as the technical anchor.
