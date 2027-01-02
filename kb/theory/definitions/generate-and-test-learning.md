---
description: "Definition — generate-and-test learning is learning in which candidate changes are generated, a test can reject them, and the changes that pass are retained. A direct update such as a gradient step is outside it"
type: types/definition.md
tags: [self-improving-systems, learning-theory, improvement-loop]
---

# Generate-and-test learning

<!-- Maintenance: [loop checks](./generate-and-test-learning-checks.md)
test whether this mechanism governs a class of changes.
Earlier names: "deliberative learning" until 2026-11-22;
"judgment-governed self-improvement" on that day; then "selection-based
learning" for a view and "proposal-selection improvement loop" for the
mechanism until 2027-01-02. -->

**Generate-and-test learning** is learning in which candidate changes are generated, a test can reject them, and the changes that pass are retained and affect later work.

> **Generate:** How does a candidate change come under consideration?
>
> **Test:** What evaluation can prevent or reverse its adoption?
>
> **Retain:** What persists, and how does it affect later work?

A test is any evaluation that can reject a candidate: a proof check, a unit test, a score comparison, a match, a reviewer's verdict. It need not establish that the candidate is correct.

A **generate-and-test learning loop** is the mechanism that connects the three functions. Its requirements are [search, reject-capable evaluation and operative retention](../generate-and-test-learning-requires-search-evaluation-and-retention.md). Establishing that a loop operates requires evidence about how those functions connect. Plain [generate and test](../generate-and-test-reaches-any-finite-configuration.md) names the search alone: candidates are generated and tested, and nothing need be retained.

## Direct updates are outside

In a **direct update**, evidence determines the change and no candidate faces rejection. An ordinary gradient step with a fixed positive step size is an example. The optimizer computes the step directly without testing or rejecting even one alternative.

An analyst can still describe that step as a choice among alternatives. The alternatives are all possible displacements of the weights. The description favors a predicted decrease in loss but penalizes large moves: the chosen displacement minimizes the linear estimate of loss plus the squared length of the displacement divided by twice the step size. A description of this kind is available for many update rules, and the learner need not represent the alternatives itself. It does not show that anything was tested. Describing an update in terms of variation, selection and retention is therefore not evidence of generate-and-test learning.

[AlphaGo Zero](https://www.nature.com/articles/nature24270) is inside. Each newly trained network played the current best one and replaced it only if it won by a margin of 55%. Its successor, [AlphaZero](../../sources/alphazero-chess-shogi-self-play.ingest.md), dropped that evaluation gate and updated a single network continually by gradient descent without requiring a match to authorize the update.

Both examples concern [learning in Simon's sense](../learning-is-not-only-about-generality.md)—changes that alter what a system can do on later occasions, rather than output that is only delivered. The contrast is whether a match result governs replacement. A single system can use both direct updates and a generate-and-test learning loop for different classes of changes.

Learning names the process, not a successful outcome. Whether a change improved the system is a separate question, answered by comparing the system with and without it.

## System boundary, class of changes and horizon

Name the **system** that changes and the **class of changes** the account covers. State the **horizon** when the default does not fit. A wiki may import every page automatically but let editors judge which pages to delete. An account of how editors select deletions does not explain which pages enter the wiki.

The default horizon is the system's whole future, or the time until the system removes the change on purpose, for example to save cost. Most claims need no more. State the horizon, as for an [operative change](./operative-change.md), when readings conflict: the change was lost without being rejected, or it is kept only for part of the system's work, such as the rest of one run. Someone who learned a procedure last year and has since forgotten it learned it over a month and did not over a year. The question whether they learned it has an answer only once the horizon is named.

The boundary decides whether a product of the system's work can be a retained change. A product that is only delivered to a user is outside the system, and producing it changes nothing the system retains. A product that the system stores and its later work consumes is part of its [behavior-determining organization](./behavior-determining-organization.md) for the horizon over which it is consumed. A schedule handed to a customer is not learned. A schedule the scheduler keeps and builds on can be.

When a decision does govern retention, the boundary determines whose decision it is. Take a deployed model whose checkpoint is picked by a validation score:

1. **Learning.** Only the deployed model sits inside the boundary; it changes which checkpoint it uses, learning through a test that others perform on it.
2. **Self-improvement by generate and test.** The selection script sits inside the boundary too; the model and script together form a [self-improving system](./self-improving-system.md).
3. **Double-loop.** The engineers who can revise the validation score also sit inside; the combined system can change what it selects by and is [double-loop](./single-loop-and-double-loop-learning.md).

Candidates may come from outside the boundary; the test is the step that must sit inside for self-improvement by generate and test.

## Misuse Cases

- Citing the term as evidence that the system improved or corrects itself.
- Restricting the term to readable stores or to prose.
- Applying the term to action selection or replanning whose result is only delivered, so that nothing the system retains changes.
- Citing learning over a short horizon, such as within one task, as evidence of learning across tasks.
- Inferring generate-and-test learning from a mathematical description of the result as a choice.
- Crediting the learner with a decision made outside its boundary.
- Omitting the system or the class of changes, or leaving the horizon unstated when it is shorter than the default.

---

Relevant Notes:

- [Generate-and-test learning requires search, evaluation, and operative retention](../generate-and-test-learning-requires-search-evaluation-and-retention.md) — grounds: the anatomy of the loop and its boundary cases
- [Generate-and-test learning needs only a local comparison](../generate-and-test-learning-needs-only-a-local-comparison.md) — extends: why evaluation needs only a local comparison among reached candidates, with or without a global value function
- [Defining improvement for open-ended work](../defining-improvement-for-open-ended-work.md) — grounds: what a claim of improvement requires when no single score settles the choice
- [Necessary preference can guide improvement without a global measure](../necessary-preference-can-guide-improvement-without-a-global-measure.md) — mechanism: one formal comparison across compatible measures
- [Learning is not only about generality](../learning-is-not-only-about-generality.md) — grounds: the sense of learning the term uses
- [Self-improving system](./self-improving-system.md) — defined-in: the second step of the ladder, where the test lies inside the declared boundary
- [Single-loop and double-loop learning](./single-loop-and-double-loop-learning.md) — defined-in: the third step, where the learner can revise the criterion that decides its changes
