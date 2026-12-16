# Describing Commonplace from registered terms

Working draft, 2026-12-16. The [operator’s commitments](./README.md#fixed-by-the-operator) govern the description. The wording below is proposed for readers, not a new registered system kind. See also the [naming consultation](./naming-consultation.md).

## The description

Commonplace is a framework for agent-operated knowledge bases. Its research programme investigates how such systems can learn from their work, including how to improve the methods by which they acquire and evaluate knowledge.

An installation can serve as a knowledge base without doing its own learning. In the system we aim to build, proposed changes to retained knowledge and working procedures are evaluated and can be rejected. Because much of that knowledge is explicitly stated, investigators can challenge particular claims, test their consequences and use the results of criticism in later work.

A reflective installation can apply that same process to its own methods. Today we use Commonplace to develop Commonplace, with the operator participating in proposing, criticizing and selecting changes. Whether an installation working on other problems can sustain improvement without an operator making those judgments is an open question.

## The short phrase

"Reflective selection-based learner" is withdrawn. [Selection-based learning](../../theory/definitions/selection-based-learning.md) now names a view of learning systems, so nothing can be a selection-based learner.

The [main article](../../articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md#what-closes-the-loop) already has a phrase built from current terms. It calls the process **reflective self-improvement by selection**, which makes the system "a [self-improving system](../../theory/definitions/self-improving-system.md) for this class of updates". Proposed, not adopted: use that phrase for the process, and say of the system that it is a reflective system that improves itself through a [proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md).

Each part of the phrase carries one claim.

| Part | Claim | Term |
|---|---|---|
| self-improvement | The system changes its own instructions, notes and procedures in response to evidence, and later work uses the change. Success is not implied. | [Self-improving system](../../theory/definitions/self-improving-system.md) |
| by selection | A proposed change is evaluated and can be rejected. This holds for named classes of changes, not for every change the system makes. | [Proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) |
| reflective | The change passes through a representation of the system's own methods that governs its later work. | [Reflective system](../../theory/definitions/reflective-system.md) |

Two limits. The phrase says nothing about criticism of what a claim says, which is the commitment the selection-based view leaves unnamed. And "self-improvement" reads as an outcome to an outside reader, although the definition excludes that reading.

## What the description commits us to

**Name what changes.** In a [proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md), a proposed change can be rejected and an accepted change affects later work. [Selection-based learning](../../theory/definitions/selection-based-learning.md) is the view under which we describe such a loop, not a kind of system. Fixed procedures do not rule out learning. Consider three questions about a deployed installation:

- **Subject:** Can it reject or revise an explanation of its subject and use the result in later answers, even if its research procedures never change?
- **Method:** Can it change how it investigates such explanations? For example, can it replace a check after finding a class of errors that the check missed?
- **Criterion:** Can it revise what counts as an acceptable explanation, so that a different standard governs subsequent decisions? For changes it selects itself, that capacity is [double-loop learning](../../theory/definitions/single-loop-and-double-loop-learning.md). Making a check enforce the same standard more reliably is not enough.

These are questions about particular changes, not deployment tiers. A system that merely delivers findings to an external editor has not thereby learned them. If a team adopts a finding and later relies on it, the team may be part of the learner. Say who makes the selection and who uses the result. A procedure used only through the end of one run does not establish learning across runs.

**Name what is criticized.** A score can select a winning prompt without identifying a mistaken assumption. An [addressable theory](../../theory/definitions/addressable-theory.md) states commitments that can be challenged separately. A failed test can inform either kind of evaluation. What matters for [content-directed criticism](../decomposition-and-search/criticism.md) is what the evaluator concludes about the claim, the test or its assumptions. The result can guide the next test even if the theory survives unchanged.

**Name the reflective path.** A [reflective system](../../theory/definitions/reflective-system.md) can use a representation of some aspect of itself that tracks and can affect its operation. For example, an installation might inspect the actual instructions that govern its reviews, criticize the stated reason for a check, and select revised instructions that later reviews load. A retrospective essay about the check, disconnected from review practice, would not establish this path. This illustrates the [proposed connection to theory building](./hypotheses.md#working-hypotheses-agent-proposals-not-adopted), not a finding about every installation.

The [main article](../../articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md) makes the stronger empirical bet: sustained autonomous improvement with fixed model weights, without a single scalar score, eventually outgrowing the initial human-designed machinery. Describing the system as reflective and as running a proposal-selection loop does not establish that result.

## Learning by doing

The operator wants every piece of work done on the assumption that the system may later need to learn from it. Improvement with practice is the aim, not a consequence of the phrase. **Where the experience comes from and when the system learns from it are separate questions.** An investigator might revise a procedure during a real task, or a later inquiry might compare hundreds of such tasks before proposing a change. Dedicated trials can supplement either. Some real tasks can be replayed; a separate training phase guarantees neither replay nor a reliable measure of success.

For later criticism it can matter which evidence was available, why a choice was made and which rules actually governed it. A delivered answer alone may not preserve those facts. We have not established how far existing records suffice.

## Open

- Where should the shared description live so the root README and article can use it? Neither requires a new name for the whole system.
- If an installation discovers a better method while working on another project, what stays local and what returns to the shared framework?
- Which results from developing the framework with an operator transfer to deployments where the product is something else?
