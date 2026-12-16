# What does understanding a system buy in the search for improvements?

**Posed by the operator on 16 December 2026.** A learner observes the result of a whole system but can change its parts. How can it use that result to decide *which* internal change to try? What does reasoning about the parts and their composition add when the learner can already mutate, recombine, evaluate and select alternatives?

The operator singled out the contrast between trying variants and debugging from an explanation of the failure. The examples seem clear; the boundary does not. Preserve the problem even if the answer cuts across the proposed categories.

The [selection-based learning audit](./selection-based-learning-audit.md) recommends holding two choices apart in these comparisons: which candidate wins, and whether the incumbent can stay. Even a perfect ranking forces a bad change if every candidate is worse and replacement is compulsory. The proposed terminology is pending operator decision.

## Selection-based view of learning

The [review](./selection-based-view-result.md) recommended one preparatory edit, applied in `5c23196c9`. The [revised handoff](./selection-based-learning-follow-up.md) superseded the [draft migration plan](./selection-based-view-plan.md). The [audit](./selection-based-learning-audit.md) and [follow-up on refusal](./selection-based-learning-follow-up-result.md) remain background. The workshop will investigate later whether every learner admits such a description, what makes one useful and how it relates to an implemented proposal-selection loop.

## Start with two investigators who find the same repair

[What does a diagnosis change about search?](./what-does-a-diagnosis-change-about-search.md) gives both investigators the same parts. One can discover by recombination that joining a parser to a source checker works. The other can rule out a family of repairs without trying them: a validator that sees only the shape of an entry cannot distinguish two sources in which the same quotation does and does not occur. What would each investigator try if the parser silently changed the quotation?

[Criticism and debugging](./criticism.md) reconstructs the actual validation failure behind that hypothetical comparison. It asks how to distinguish a broken component from an inference that would fail even if every component kept its promise. It also identifies existing notes that could absorb the supporting material.

## What survives a rejection?

[Fable's proposed answer](./a-reason-for-a-failure-covers-more-than-the-failed-candidate.md) compares learning a constraint from a conflict with rediscovering it in each branch. The operator's bisection example adds a second decomposition: ordinary work creates a history of changes as well as a system of interacting parts. Locating a transition in that history and explaining an interaction answer different questions.

The next comparison gives **both** investigators a rule that prunes the same bad repairs. Does understanding why the rule works help one invent a better candidate? In the [changed parser case](./a-reason-for-a-failure-covers-more-than-the-failed-candidate.md#the-contrasting-case-the-inquiry-asks-for), normalization can aid search even when it destroys the evidence needed for a verdict. This is also a test of [what an explicit distinction lets an agent do](../../theory/llm-agents-may-put-a-definition-to-work-much-like-code.md): can it design a new division of work rather than just classify old designs?

## What the comparison must preserve

- **Variation is not selection.** Mutation changes a candidate. Recombination draws parts from different candidates. Genetic programming can exploit both without diagnosing a failure. Either operation can also be directed by a diagnosis. [Selection-based learning](../../theory/definitions/selection-based-learning.md) requires that a proposed retained change can be rejected, not that only whole systems can be selected.
- **The chain rule supplies a comparison, not a claim of equivalence.** Backpropagation computes how a loss varies locally with internal parameters without trying a separate variant for each. A gradient does not identify a defective part. Can [recursive decomposition](../../theory/definitions/system-decomposition.md) make [credit assignment without a chain rule](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) tractable by letting a learner reason backward from a failed conclusion to the assumptions and interfaces on which it depends? When does the work of establishing and checking those dependencies cost more than the search it saves?
- **A diagnosis can itself be wrong.** Compare what changes when it guides a proposal, when another investigator receives it, and when it persists across problems. A good patch alone does not establish a good diagnosis. A rejected patch need not discredit the constraint on repairs that motivated it.

## What decompositions should ordinary work leave behind?

On 16 December the operator asked which decompositions a learning system should construct as a by-product of ordinary work to make future intellectual search more effective. Start with a change whose consequences we cannot yet anticipate. **What will a later investigator want to vary while holding something else fixed?** Compare what ordinary work already preserves with what the investigator would have to reconstruct.

- A functional split lets us replace a component while preserving what its neighbors require. A version history lets us vary a change while keeping a test case fixed. Neither guarantees the alternative will compose or run.
- A design decision can span several components and commits. Can we recover which choices answered the same premise, then vary that premise and reconsider the choices together? [Retained rationale](../../theory/use-tests-a-decomposition-locally-rationale-makes-transfer-testable.md) can help even when the original design worked. Hold the rationale fixed when comparing an ADR with a commit message; either can carry it.
- Try the converse: one change may answer several independent concerns. [ADR 143](../../reference/adr/143-split-authoring-into-write-edit-and-revise-with-connect-marks.md) restores orientation before writing and separates creation, editing and revision. If finding relevant knowledge becomes nearly free, which decisions should we reopen? Would we have to reconstruct the whole debate to tell?

A list of decisions is not yet a decomposition of behavior. Show how the choices combine, which can vary independently and what later work can reuse. Compare the cost of producing and maintaining those distinctions with the cost of reconstructing them when needed.

### Acquiring another decomposition without correcting the first

[Git history, agent traces and ADRs](../../theory/git-history-agent-traces-and-adrs-divide-work-differently.md) give us a practical comparison. The broader question remains open. A sound functional split need not change for a version history to make bisection possible. What other operations become affordable when a learner acquires a second way to divide the *same* work?

Distinguish boundaries execution already supplies, such as tool calls, from ones people choose deliberately, such as which edits to commit together. A third possibility is to discover a grouping later. We [read old exchanges as instances of intellectual moves](../conversation-as-research/three-earlier-conversations.md) that nobody needed to label while conversing. Which evidence would have been lost had we kept only the conclusions? Which groupings recur often enough to justify maintaining them rather than deriving them again?

A lead for the main inquiry: look for an investigation that repeatedly has to reconstruct the same units before it can compare alternatives. Try preserving those units. Does it merely save reconstruction, or does it suggest an operation we had not known how to perform? The practical comparison does not establish that more decompositions generally improve understanding.

## Parked: maintaining the producer after bootstrap

Operator direction, 16 December 2026. A deployed KB whose main product is subject knowledge could still investigate and revise the machinery that produces it. An ADR about a product helps its producers change the product. When the decision concerns the producer's own methods, its rationale can also inform changes to how later investigations are conducted. Trace that use rather than inferring [reflection](../../theory/definitions/reflective-system.md) from the existence of an ADR.

“Autopoiesis” prompted the question. The [existing terminology boundary](../../theory/definitions/reflective-system.md#exclusions) distinguishes the term's biological sense from reflection. Leave the analogy open. Separately decide what to distribute: the ability to investigate and propose revisions, the design knowledge that supports it, and authority to adopt local changes need not travel together. Reopen when deciding how local changes should coexist with upstream maintenance. No distribution or terminology decision is required to pursue the search question.

## Scope and stopping point

The [vocabulary cleanup](../theory-building-and-selection-based-learning/README.md) can proceed independently. This workshop owns the open question of what, if anything, deserves a distinct account under “content-directed criticism”. The [targeted rollouts workshop](../targeted-rollouts/README.md) can use the distinction between choosing a move and deciding whether to retain its result. Neither workflow is being changed here.

Close when we can explain, with contrasting cases, what the diagnosis lets a learner infer or do beyond rearranging parts and testing results, or show why the proposed distinction fails. State what remains conjectural about the cost of improvement. Preserve any distinct contribution separately and fold supporting material into existing notes where it belongs. This inquiry does not authorize experiments, changes to registered terms or modifications to the analysis schema.
