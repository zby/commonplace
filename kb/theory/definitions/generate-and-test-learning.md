---
description: "Definition — generate-and-test learning is learning in which candidate changes are generated, a test can reject them, and accepted changes are retained and affect later work. A direct update is the degenerate case, with a no-operation test"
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

**Generate-and-test learning** is learning in which candidate changes are generated, a test can reject them, and accepted changes are retained and affect later work.

> **Generate:** How does a candidate change come under consideration?
>
> **Test:** What evaluation of the candidate decides whether it is adopted or kept?
>
> **Retain:** What persists, and how does it affect later work?

The term separates learning in which candidate changes face a test, such as an agent keeping a program patch only if a score improves, from learning in which changes are computed and applied directly. The second kind is the degenerate case, described below.

Here, a test is an evaluation of a candidate change that judges whether it makes later work better and whose verdict governs adoption or continued use. Five points fix what counts:

- **It can reject.** The verdict can block the change, discard it, or undo it after trial use. Read "can" over the candidates the test is specified to handle. A compiler that blocks installation on a syntax error counts even if the current generator never produces one. A check that cannot refuse any candidate its input format allows does not count, and neither does a warning that cannot block installation.
- **Rejection is its own event.** Refusing a candidate blocks, discards or reverts it. Moving straight to a new candidate, with no separate refusal, does not count.
- **It judges the candidate.** A comparison with the incumbent's score counts, and so does a ranking from which one winner is taken. Recording scores while installing every candidate does not.
- **A first filter counts.** A check on a necessary condition, such as syntax, viability or feasibility, answers part of the question: it refuses candidates that cannot make later work better. It does not show that the candidates it passes do.
- **It need not establish correctness**, and it need not be a separate stage or actor. A proof check, a unit test, a match and a reviewer's verdict all count. The test asks whether the change makes later work better; passing it does not establish that the change did.

Name the decision that the test governs. Entry and continued use can be governed differently: a change that enters automatically may still face a test that can remove it.

The mechanism that connects the three functions requires [search, reject-capable evaluation and operative retention](../generate-and-test-learning-requires-search-evaluation-and-retention.md). Establishing that it operates requires evidence about how those functions connect. "Loop" is ordinary shorthand for this mechanism and adds no condition: one change that passed a test able to reject it, and that later work uses, is enough.

Plain [generate and test](../generate-and-test-reaches-any-finite-configuration.md) names the search alone and makes no claim about retention. A search that keeps its best candidate and builds on it within one run is generate-and-test learning over that run. If nothing is kept for later tasks, it is not learning across tasks.

## Degenerate cases

A case is degenerate when a change is retained and affects later work but no test can reject it. Either the test is a no-operation, so every candidate is adopted, or rejection is fused with generating the next candidate. A generator may compute just one candidate; that alone does not make a case degenerate. A degenerate case fits the three questions above, but the unqualified term does not mean it. Written without a qualifier, "generate-and-test learning" asserts a test that can reject. Mark a degenerate case as degenerate, or name it as below.

- **Direct updates.** Evidence determines the change and the test is a no-operation. An unconditional gradient step is an example: the optimizer computes the step and always takes it. A direct update is degenerate generate-and-test learning. A gradient step that a line search or a trust region can refuse has a test that can reject, so those steps are not degenerate, even though evidence computes each candidate.
- **Changes written automatically or on a trigger.** A log that stores every interaction has a no-operation test. So does a rule written after a fixed count of reports: the count starts the change and does not judge it.
- **Switching without a separate rejection.** A device that moves to a new random setting whenever a limit is exceeded, as Ashby's Homeostat does, discards one setting and produces the next in a single step. Rejection is fused with generation.

Describing an update as a choice among alternatives, or in terms of variation, selection and retention, fits degenerate cases too. Such a description is therefore not evidence of a test that can reject.

One case is outside altogether. **Output that is only delivered** is not learning: a candidate that is tested, handed over and not kept changes nothing the system retains.

[AlphaGo Zero](https://www.nature.com/articles/nature24270) had a test that could reject. For replacing the best network, each newly trained network played the current best one and replaced it only if it won by a set margin. Its successor, [AlphaZero](../../sources/alphazero-chess-shogi-self-play.ingest.md), dropped that evaluation gate and updated a single network continually by gradient descent without requiring a match to authorize the update, which is the degenerate case.

Both examples concern [learning in Simon's sense](../learning-is-not-only-about-generality.md)—changes that alter what a system can do on later occasions, rather than output that is only delivered. The contrast is whether a match result governs replacement. A single system can use both direct updates and generate-and-test learning for different classes of changes.

Learning names the process, not a successful outcome. Whether a change improved the system is a [separate question](../defining-improvement-for-open-ended-work.md).

## Relation to neighbouring terms

Generate-and-test learning overlaps [self-improving system](./self-improving-system.md). A deployed model whose checkpoint others pick by validation score is generate-and-test learning without self-improvement. A system that improves only through direct updates is self-improving with only the degenerate case. A system that runs the test on its own changes is both.

Its relation to [theory builder](./theory-builder.md) is partly open. A search that keeps the best-scoring prompt and never states or criticizes why it works is generate-and-test learning without theory building. Whether every theory builder uses generate-and-test learning is [undecided](../../reference/vocabulary-unifications/generate-and-test-learning-and-theory-builder.md).

## System boundary, class of changes and horizon

Name the **system** that changes and the **class of changes** the account covers. State the **horizon** when the default does not fit. A wiki may import every page automatically but let editors judge which pages to delete. An account of how editors select deletions does not explain which pages enter the wiki.

The default horizon is the system's whole future, or the time until the system removes the change on purpose, for example to save cost. Most claims need no more. State the horizon, as for an [operative change](./operative-change.md), when readings conflict: the change was lost without being rejected, or it is kept only for part of the system's work, such as the rest of one run. Someone who learned a procedure last year and has since forgotten it learned it over a month and did not over a year. The question whether they learned it has an answer only once the horizon is named.

The boundary decides whether a product of the system's work can be a retained change. A product that is only delivered to a user is outside the system, and producing it changes nothing the system retains. A product that the system stores and its later work consumes is retained for the horizon over which it is consumed, so a change to it can be generate-and-test learning over that horizon. Whether the product is also the system's [behavior-determining organization](./behavior-determining-organization.md), which self-improvement requires, is decided by that definition and not here. A draft that later rounds revise is retained for the run without being organization. A schedule handed to a customer is not learned. A schedule the scheduler keeps and builds on can be.

When a decision does govern retention, the boundary determines whose decision it is. Take a deployed model whose checkpoint is picked by a validation score:

1. **Learning.** Only the deployed model sits inside the boundary; it changes which checkpoint it uses, learning through a test that others perform on it.
2. **Self-improvement by generate-and-test learning.** The selection script sits inside the boundary too; the model and script together form a [self-improving system](./self-improving-system.md).
3. **Double-loop.** The engineers who can revise the validation score also sit inside; the combined system can change what it selects by and is [double-loop](./single-loop-and-double-loop-learning.md).

Candidates may come from outside the boundary; the test is the step that must sit inside for self-improvement by generate-and-test learning.

## Misuse Cases

- Citing the term as evidence that the system improved or corrects itself.
- Restricting the term to readable stores or to prose.
- Applying the term to action selection or replanning whose result is only delivered, so that nothing the system retains changes.
- Citing learning over a short horizon, such as within one task, as evidence of learning across tasks.
- Inferring a test that can reject from a mathematical description of the result as a choice.
- Writing the unqualified term for a direct update or another degenerate case.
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
