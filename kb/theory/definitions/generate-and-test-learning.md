---
description: "Definition — selection-based learning is a view of learning systems in terms of variation, selection and retention. Describing alternatives does not establish that the learner evaluated them"
type: types/definition.md
tags: [self-improving-systems, learning-theory, improvement-loop]
---

# Selection-based learning

<!-- Maintenance: [loop checks](./generate-and-test-learning-checks.md)
test mechanism claims, not whether the view can be used.
This term was named "deliberative learning" until 2026-11-22 and
"judgment-governed self-improvement" on that day. -->

**Selection-based learning** is a view of learning systems in terms of variation, selection and retention.

> **Variation:** What alternatives are there, and how do they arise?
>
> **Selection:** What favors some alternatives over others?
>
> **Retention:** What persists, and how does it affect later work?

The alternatives may be changes the learner actually tries or possibilities the analyst uses to describe an update. The learner need not represent the alternatives itself. Comparing accounts can reveal where their predictions differ, for example when an alternative becomes unavailable. The view does not assume that every learner admits a useful description of this kind.

For example, consider an ordinary gradient step with a fixed positive step size. The alternatives in one account are all possible displacements of the weights. The account favors a predicted decrease in loss but penalizes large moves: the chosen displacement minimizes the linear estimate of loss plus the squared length of the displacement divided by twice the step size. The new weights govern later predictions. The optimizer can compute the step directly without testing or rejecting even one alternative.

## Scope

A [proposal-selection improvement loop](../generate-and-test-learning-requires-search-evaluation-and-retention.md) is a particular mechanism. Candidates come under consideration, evaluation can prevent or reverse adoption, and retained changes affect later work. Establishing that a loop operates requires evidence about how those functions connect.

[AlphaGo Zero](https://www.nature.com/articles/nature24270) illustrates the stronger claim. Each newly trained network played the current best one and replaced it only if it won by a margin of 55%. Its successor, [AlphaZero](../../sources/alphazero-chess-shogi-self-play.ingest.md), dropped that evaluation gate and updated a single network continually by gradient descent without requiring a match to authorize the update.

Both examples concern [learning in Simon's sense](../learning-is-not-only-about-generality.md)—changes that alter what a system can do on later occasions, rather than output that is only delivered. The contrast is whether a match result governs replacement. A single system can use both direct updates and a proposal-selection loop for different classes of changes.

Learning names the process, not a successful outcome. Whether a change improved the system is a separate question, answered by comparing the system with and without it.

## System boundary, class of changes and horizon

Name the **system** that changes and the **class of changes** the account covers. State the **horizon** when the default does not fit. A wiki may import every page automatically but let editors judge which pages to delete. An account of how editors select deletions does not explain which pages enter the wiki.

The default horizon is the system's whole future, or the time until the system removes the change on purpose, for example to save cost. Most claims need no more. State the horizon, as for an [operative change](./operative-change.md), when readings conflict: the change was lost without being rejected, or it is kept only for part of the system's work, such as the rest of one run. Someone who learned a procedure last year and has since forgotten it learned it over a month and did not over a year. The question whether they learned it has an answer only once the horizon is named.

The boundary decides whether a product of the system's work can be a retained change. A product that is only delivered to a user is outside the system, and producing it changes nothing the system retains. A product that the system stores and its later work consumes is part of its [behavior-determining organization](./behavior-determining-organization.md) for the horizon over which it is consumed. A schedule handed to a customer is not learned. A schedule the scheduler keeps and builds on can be.

When a decision does govern retention, the boundary determines whose decision it is. Take a deployed model whose checkpoint is picked by a validation score:

1. **Learning.** Only the deployed model sits inside the boundary; it changes which checkpoint it uses, learning by selection that others perform on it.
2. **Self-improvement by selection.** The selection script sits inside the boundary too; the model and script together form a [self-improving system](./self-improving-system.md).
3. **Double-loop.** The engineers who can revise the validation score also sit inside; the combined system can change what it selects by and is [double-loop](./single-loop-and-double-loop-learning.md).

Proposals may come from outside the boundary; selection is the step that must sit inside for self-improvement by selection.

## Misuse Cases

- Citing the term as evidence that the system improved or corrects itself.
- Restricting the term to readable stores or to prose.
- Applying the term to action selection or replanning whose result is only delivered, so that nothing the system retains changes.
- Citing learning over a short horizon, such as within one task, as evidence of learning across tasks.
- Inferring a proposal-selection loop from a mathematical description of the result as a choice.
- Crediting the learner with a decision made outside its boundary.
- Omitting the system or the class of changes, or leaving the horizon unstated when it is shorter than the default.

---

Relevant Notes:

- [A proposal-selection improvement loop requires search, evaluation, and operative retention](../generate-and-test-learning-requires-search-evaluation-and-retention.md) — grounds: the anatomy of the loop and its boundary cases
- [A proposal-selection loop needs only a local comparison](../generate-and-test-learning-needs-only-a-local-comparison.md) — extends: why evaluation needs only a local comparison among reached candidates, with or without a global value function
- [Defining improvement for open-ended work](../defining-improvement-for-open-ended-work.md) — grounds: what a claim of improvement requires when no single score settles the choice
- [Necessary preference can guide improvement without a global measure](../necessary-preference-can-guide-improvement-without-a-global-measure.md) — mechanism: one formal comparison across compatible measures
- [Learning is not only about generality](../learning-is-not-only-about-generality.md) — grounds: the sense of learning the term uses
- [Self-improving system](./self-improving-system.md) — defined-in: the second step of the ladder, where selection lies inside the declared boundary
- [Single-loop and double-loop learning](./single-loop-and-double-loop-learning.md) — defined-in: the third step, where the learner can revise the criterion that decides its changes
