# Exact bookkeeping and the limits of gradient-based learning

**Parked by the Commonplace operator on 2026-12-21.** Other research takes priority. This records a question, not a finding or an assignment to survey the literature or run experiments.

## What might explain bookkeeping errors?

The operator asked whether LLMs struggle with bookkeeping because some values must be exact. Consider a review that approves one version of a document. The approval must not carry over to a version that differs by a single byte. A rule that accepts sufficiently similar versions could pass every example in training and still fail precisely when the check matters.

**Conjecture:** Does gradient-based training systematically favor increasingly accurate approximations over rules that preserve an exact condition on every valid input, even when the model can implement both?

The practical question is whether better models will remove the reason to [give bookkeeping to a scheduler](../../theory/scheduler-llm-separation-exploits-an-error-correction-asymmetry.md). The existing case for [executing a check independently of the model](../../theory/code-complements-weight-prompt-with-symbolic-operations.md) does not depend on a fundamental limit of training.

## Where the analogy could fail

[Topological Invariance and Breakdown in Learning (snapshot required)](../../sources/topological-invariance-and-breakdown-in-learning.ingest.md) prompted the question. Under the paper’s symmetry and step-size conditions, initially distinct neuron states can get closer without ever becoming identical in finitely many updates. That result concerns neuron states during training. It does not show that a trained model must merge neuron states to compare two identifiers correctly.

The strongest objection is that **logical exactness need not require numerical exactness**. A range of activations can encode the same bit. An operation that restores a valid encoding at each step could prevent small deviations from accumulating. A training constraint would have to obstruct such robust implementations too, not just one implementation that requires exact equality of weights.

Keep three questions separate when returning:

- **Representability:** Can the architecture implement the rule over a specified range of inputs and sequence lengths?
- **Reachability:** Can the training rule get from initialization to any such implementation?
- **Discoverability:** Would the available examples, feedback and compute lead training to find it? If the examples never distinguish a heuristic from the rule, failure alone says little about reachability.

## When to return

Reconsider when higher-priority work eases, a result on learning exact algorithms bears on the conjecture, ordinary workflow failures distinguish competing explanations, or a design decision turns on whether external bookkeeping is temporary. None of these requires monitoring now.

Close when we can say what, if anything, the training argument adds to the decision about who enforces a bookkeeping rule, or when the operator drops the question. Preserve any durable conclusion separately, then remove this directory and its index entry.
