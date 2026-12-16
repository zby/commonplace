# What does understanding a system buy in the search for improvements?

**Posed by the operator on 16 December 2026.** A learner observes the result of a whole system but can change its parts. How can it use that result to decide *which* internal change to try? What does reasoning about the parts and their composition add when the learner can already mutate, recombine, evaluate and select alternatives?

The operator singled out the contrast between trying variants and debugging from an explanation of the failure. The examples seem clear; the boundary does not. Preserve the problem even if the answer cuts across the proposed categories.

## Start with two investigators who find the same repair

[What does a diagnosis change about search?](./what-does-a-diagnosis-change-about-search.md) gives both investigators the same parts. One can discover by recombination that joining a parser to a source checker works. The other can rule out a family of repairs without trying them: a validator that sees only the shape of an entry cannot distinguish two sources in which the same quotation does and does not occur. What would each investigator try if the parser silently changed the quotation?

[Criticism and debugging](./criticism.md) reconstructs the actual validation failure behind that hypothetical comparison. It asks how to distinguish a broken component from an inference that would fail even if every component kept its promise. It also identifies existing notes that could absorb the supporting material.

## What survives a rejection?

[Fable's proposed answer](./a-reason-for-a-failure-covers-more-than-the-failed-candidate.md) compares learning a constraint from a conflict with rediscovering it in each branch. The operator's bisection example adds a second decomposition: ordinary work creates a history of changes as well as a system of interacting parts. Locating a transition in that history and explaining an interaction answer different questions.

The next comparison gives **both** investigators a rule that prunes the same bad repairs. Does understanding why the rule works help one invent a better candidate? In the [changed parser case](./a-reason-for-a-failure-covers-more-than-the-failed-candidate.md#the-contrasting-case-the-inquiry-asks-for), normalization can aid search even when it destroys the evidence needed for a verdict. This is also a test of [what an explicit distinction lets an agent do](../../theory/llm-agents-may-put-a-definition-to-work-much-like-code.md): can it design a new division of work rather than just classify old designs?

## What the comparison must preserve

- **Variation is not selection.** Mutation changes a candidate. Recombination draws parts from different candidates. Genetic programming can exploit both without diagnosing a failure. Either operation can also be directed by a diagnosis. [Selection-based learning](../../theory/definitions/selection-based-learning.md) requires that a proposed retained change can be rejected, not that only whole systems can be selected.
- **The chain rule supplies a comparison, not a claim of equivalence.** Backpropagation computes how a loss varies locally with internal parameters without trying a separate variant for each. A gradient does not identify a defective part. Can [recursive decomposition](../../theory/definitions/recursive-decomposition.md) make [credit assignment without a chain rule](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) tractable by letting a learner reason backward from a failed conclusion to the assumptions and interfaces on which it depends? When does the work of establishing and checking those dependencies cost more than the search it saves?
- **A diagnosis can itself be wrong.** Compare what changes when it guides a proposal, when another investigator receives it, and when it persists across problems. A good patch alone does not establish a good diagnosis. A rejected patch need not discredit the constraint on repairs that motivated it.

## Scope and stopping point

The [vocabulary cleanup](../theory-building-and-selection-based-learning/README.md) can proceed independently. This workshop owns the open question of what, if anything, deserves a distinct account under “content-directed criticism”. The [targeted rollouts workshop](../targeted-rollouts/README.md) can use the distinction between choosing a move and deciding whether to retain its result. Neither workflow is being changed here.

Close when we can explain, with contrasting cases, what the diagnosis lets a learner infer or do beyond rearranging parts and testing results, or show why the proposed distinction fails. State what remains conjectural about the cost of improvement. Preserve any distinct contribution separately and fold supporting material into existing notes where it belongs. This inquiry does not authorize experiments, changes to registered terms or modifications to the analysis schema.
