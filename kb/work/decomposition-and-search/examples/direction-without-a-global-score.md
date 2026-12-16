# Which directions of improvement need a global score?

A reviewer prefers handbook `B` to `A` because it catches a missed bug without new false alarms on the cases examined. `C` catches more bugs but flags more correct code. The reviewer leaves both comparisons involving `C` open. Can we describe this learner as moving uphill?

## Two different demands on a score

Draw an arrow from the incumbent to the preferred alternative. Fix the purpose and evidence throughout. First ask only for a score that **increases along every recorded arrow**. On a finite set such a score exists exactly when there is no directed cycle. A cycle would demand a strict increase back to the starting value. Conversely, in an acyclic graph assign each point the length of the longest directed path ending there. Appending an edge to a longest path shows that the score increases along that edge.

The example has just `A → B`. Many scores respect it. Now require that **a proposed move is preferred if and only if its score increases** on all the considered pairs. To reproduce neither direction being preferred between `A` and `C` we need equal scores. Likewise for `B` and `C`. That contradicts `B` scoring higher than `A`. This is the [local comparison counterexample](../../../theory/selection-based-learning-needs-only-a-local-comparison.md). No cycle was needed.

An unexamined pair is different from a considered pair left open. If nobody has compared `C`, the record imposes no condition on its score. And if the evidence changes tomorrow, a reversal need not contradict today's judgment.

## Compare a gradient step

A learner given a differentiable loss, its gradient `g` at `x` and a positive step size `η` can construct an update by minimizing a score on *changes*:

```text
g · δ + ‖δ‖²/(2η) = ‖δ + ηg‖²/(2η) − η‖g‖²/2.
```

Over unrestricted Euclidean changes the unique minimizer is `δ = −ηg`. The derivative supplies directional information. The penalty makes a particular step preferable. Holding the linear term fixed and restricting edits to one coordinate instead gives a step on a coordinate with largest absolute gradient, with ties possible. The rule for comparing changes has consequences for an alternative edit set. Neither formulation guarantees that the full loss falls for an arbitrary step size.

For *any* deterministic update `T(x)` we could instead minimize `‖x + δ − T(x)‖²`. That puts the answer into the score. It tells us nothing about how to obtain `T(x)` and gives no independent reason to prefer its output. Neither minimization identity establishes that an implementation enumerates candidates or runs a reject-capable gate.

## What the comparison separates

A retrospective score can summarize observed choices. A local judgment can direct a choice without settling other trade-offs. A local model plus an edit constraint can construct a candidate without first listing alternatives. These differ in what has to be known *before* taking the step. Which information would let us work out what to do if the previous winner were unavailable?

This comparison does not decide how to classify learners or change the registered definition.

[Other comparisons](./README.md) · [Common framework](../system-space-decomposition-and-learning.md)
