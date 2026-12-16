# Side questions

Moved unchanged from the workshop README on 16 December 2026. Both are the operator's. Neither blocks the [main question](./README.md).

## What decompositions should ordinary work leave behind?

On 16 December the operator asked which decompositions a learning system should construct as a by-product of ordinary work to make future intellectual search more effective. Start with a change whose consequences we cannot yet anticipate. **What will a later investigator want to vary while holding something else fixed?** Compare what ordinary work already preserves with what the investigator would have to reconstruct.

- A functional split lets us replace a component while preserving what its neighbors require. A version history lets us vary a change while keeping a test case fixed. Neither guarantees the alternative will compose or run.
- A design decision can span several components and commits. Can we recover which choices answered the same premise, then vary that premise and reconsider the choices together? [Retained rationale](../../theory/use-tests-a-decomposition-locally-rationale-makes-transfer-testable.md) can help even when the original design worked. Hold the rationale fixed when comparing an ADR with a commit message; either can carry it.
- Try the converse: one change may answer several independent concerns. [ADR 143](../../reference/adr/143-split-authoring-into-write-edit-and-revise-with-connect-marks.md) restores orientation before writing and separates creation, editing and revision. If finding relevant knowledge becomes nearly free, which decisions should we reopen? Would we have to reconstruct the whole debate to tell?

A list of decisions is not yet a decomposition of behavior. Show how the choices combine, which can vary independently and what later work can reuse. Compare the cost of producing and maintaining those distinctions with the cost of reconstructing them when needed.

### Acquiring another way to investigate the same work

[Git history, agent traces and ADRs](../../theory/git-history-agent-traces-and-adrs-divide-work-differently.md) give us a practical comparison. The broader question remains open. A sound functional split need not change for a version history to make bisection possible. What other operations become affordable when a learner acquires a second way to divide the *same* work?

Distinguish boundaries execution already supplies, such as tool calls, from ones people choose deliberately, such as which edits to commit together. A third possibility is to discover a grouping later. We read old exchanges as instances of intellectual moves that nobody needed to label while conversing. Which evidence would have been lost had we kept only the conclusions? Which groupings recur often enough to justify maintaining them rather than deriving them again?

A lead for the main inquiry: look for an investigation that repeatedly has to reconstruct the same units before it can compare alternatives. Try preserving those units. Does it merely save reconstruction, or does it suggest an operation we had not known how to perform? The practical comparison does not establish that more decompositions generally improve understanding.

## Parked: maintaining the producer after bootstrap

Operator direction, 16 December 2026. A deployed KB whose main product is subject knowledge could still investigate and revise the machinery that produces it. An ADR about a product helps its producers change the product. When the decision concerns the producer's own methods, its rationale can also inform changes to how later investigations are conducted. Trace that use rather than inferring [reflection](../../theory/definitions/reflective-system.md) from the existence of an ADR.

“Autopoiesis” prompted the question. The [existing terminology boundary](../../theory/definitions/reflective-system.md#exclusions) distinguishes the term's biological sense from reflection. Leave the analogy open. Separately decide what to distribute: the ability to investigate and propose revisions, the design knowledge that supports it, and authority to adopt local changes need not travel together. Reopen when deciding how local changes should coexist with upstream maintenance. No distribution or terminology decision is required to pursue the search question.
