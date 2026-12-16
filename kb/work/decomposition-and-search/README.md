# What does understanding a system buy in the search for improvements?

**Posed by the operator on 16 December 2026.** A learner observes the result of a whole system but can change its parts. How can it use that result to decide *which* internal change to try? What does reasoning about the parts and their composition add when the learner can already mutate, recombine, evaluate and select alternatives?

The operator singled out the contrast between trying variants and debugging from an explanation of the failure. The examples seem clear; the boundary does not. Preserve the problem even if the answer cuts across the proposed categories.

The [selection-based learning audit](./selection-based-learning-audit.md) separates which candidate wins from whether the incumbent can stay. Even a perfect ranking forces a bad change if every candidate is worse and replacement is compulsory.

## System composition and system decomposition

The [original handoff](./defining-system-composition-and-decomposition-together.md) and [one-note proposal](./one-note-for-system-composition-and-system-decomposition.md) led to the [paired definition](../../theory/definitions/system-decomposition.md). A partition of settings into exchangeable blocks or a grouping of states for prediction need not specify component rules and coupling. Neither is another registered kind of decomposition.

## Selection-based view of learning

[Selection-based learning](../../theory/definitions/selection-based-learning.md) now names a view of learning in terms of variation, selection and retention. The alternatives can belong to the analysis rather than the implementation. A [proposal-selection improvement loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) is a particular mechanism in which evaluation can prevent or reverse adoption. The [preparatory review](./selection-based-view-result.md), [revised handoff](./selection-based-learning-follow-up.md), [draft migration plan](./selection-based-view-plan.md) and [follow-up on refusal](./selection-based-learning-follow-up-result.md) record earlier stages. The open question is which descriptions yield useful predictions.

### Original audit handoff

[What depends on distinguishing selection-based learning from direct updates?](./what-depends-on-selection-based-learning.md) asks which claims need a two-way division and which need only an adoption decision. Use composition to build contrasting learners and decomposition to ask what their implementation warrants. This inquiry does not change the standing definitions or the separate vocabulary commissions.

## A common framework and particular results

[System space, decomposition and learning](./system-space-decomposition-and-learning.md) develops a common mathematical vocabulary, not a promised unified theory. The operator wants to pursue relationships between particular processes. [Worked examples](./examples/README.md) belong in their own directory so that each can stand or fail on its own assumptions. Start with the same polynomial giving both single-mutation gains and expected crossover scores. Hold the learner's capabilities fixed; leave reflection for another pass.

This draft takes precedence over earlier exploratory language about a historical decomposition of the current program. A history describes a path. Stored versions can be components of a larger development system. The [side investigation](#what-decompositions-should-ordinary-work-leave-behind) concerns that larger system.

## Which decomposition does a learner use?

[System decomposition](../../theory/definitions/system-decomposition.md) is now the registered term. Reserve *recursive* for applying the same analysis inside a component. The [earlier proposal](./which-decomposition-does-a-learner-use.md#a-candidate-definition-and-two-different-uses) records how the reader–writer example led to this distinction.

[Working definition and mathematical directions](./which-decomposition-does-a-learner-use.md) starts with the operator's question about parameter subsets. The reader–writer migration has no missing information. Which relationships between adjustable parts, computation and requirements make a previously coordinated change cheap? Distinguish discovering a description, acquiring a move and learning to carry out that move safely. The file also records cybernetic precedents and possible source searches.

[One space of possible systems, many decompositions](./one-space-of-possible-systems.md) takes the operator's observation that describing an LLM by its weights is itself a decomposition. A shared model used twice shows why separate roles need not be separately adjustable. [Must the parts be smaller?](./one-space-of-possible-systems.md#must-the-parts-be-smaller) tests reversible computations and asks what enlarging a computation lets us establish.

## Start with two investigators who find the same repair

[What does a diagnosis change about search?](./what-does-a-diagnosis-change-about-search.md) gives both investigators the same parts. One can discover by recombination that joining a parser to a source checker works. The other can rule out a family of repairs without trying them: a validator that sees only the shape of an entry cannot distinguish two sources in which the same quotation does and does not occur. What would each investigator try if the parser silently changed the quotation?

[Criticism and debugging](./criticism.md) reconstructs the actual validation failure behind that hypothetical comparison. It asks how to distinguish a broken component from an inference that would fail even if every component kept its promise. It also identifies existing notes that could absorb the supporting material.

## What survives a rejection?

[Fable’s investigation](./a-reason-for-a-failure-covers-more-than-the-failed-candidate.md) compares learning a constraint from a conflict with rediscovering it in each branch. The operator’s bisection example uses a different resource: stored versions and a repeatable test. Locating a transition in a history and explaining an interaction in the current program answer different questions.

The comparison gives **both** investigators a rule that prunes the same bad repairs. Does understanding why the rule works help one invent a better candidate? In the [changed parser case](./a-reason-for-a-failure-covers-more-than-the-failed-candidate.md#the-contrasting-case-the-inquiry-asks-for), normalization can aid search even when it destroys the evidence needed for a verdict. This is also a test of [what an explicit distinction lets an agent do](../../theory/llm-agents-may-put-a-definition-to-work-much-like-code.md): can it design a new division of work rather than just classify old designs?

### What if every component kept its promise?

First ask whether the outcome contradicts a prediction, or merely disappoints us. The [source investigation](./a-reason-for-a-failure-covers-more-than-the-failed-candidate.md#status-of-the-outside-claims) suggests different next moves, not a common verdict.

- **Check the inference.** In [Lakatos I](../../sources/lakatos-proofs-and-refutations-i.ingest.md#quotes) the Teacher gains targets for criticism by stating lemmas. In [Part III](../../sources/lakatos-proofs-and-refutations-iii.ingest.md#quotes) Gamma offers a cylinder that satisfies both stated lemmas but refutes the theorem. Grant that reading and the lemmas do not suffice. What step relied on more? The format checker likewise never established that the quotation occurred.
- **Check the account and the observation.** [Reiter’s Propositions 3.1–3.2](../../sources/reiter-theory-of-diagnosis-from-first-principles.ingest.md#quotes) separate an empty diagnosis (normal operation fits) from no diagnosis (the description and observation are inconsistent even without assuming normality). [Duhem’s watchmaker and doctor](../../sources/duhem-la-theorie-physique-1906.ingest.md#quotes) raise a practical question: can we isolate the suspected parts for independent tests, or must we infer from the whole?
- **Check feasibility.** A correct account can predict the failure. If [two outputs equal the same setting](./examples/shared-parameters-and-paths.md#a-conflict-that-no-step-size-repairs), they cannot meet different exact targets. The proof points to the binding or the requirements, not a missing fact. Failure to find a repair is not that proof.

A second use of [Reiter’s hitting sets](./examples/derive-exchangeable-blocks-from-conflicts.md#the-same-conflicts-tell-us-which-settings-to-reopen) connects diagnosis to repair. Three stages must agree. From `010` we can reopen the middle setting or both outside settings. Yet exchanging parts freely between correct systems requires keeping all three together. The same conflicts answer different questions about what can change.

[Give both investigators the repair](./what-does-a-diagnosis-change-about-search.md#give-both-investigators-the-repair) goes one step further. Even checking an original span exactly can leave the wrong verdict intact. Work backward separately from *present*, *absent* and *correctly cited*. Which upstream guarantee would make each conclusion follow? The candidate advantage is being able to examine and replace one dependency without comparing whole systems again. Whether this saves work against a strong predictor remains open.

## What the comparison must preserve

- **Variation is not selection.** Mutation changes a candidate. Recombination draws parts from different candidates. Genetic programming can exploit both without diagnosing a failure. Either operation can also be directed by a diagnosis. An account of which variation is favored need not imply that the learner tested alternatives.
- **The chain rule supplies a comparison, not a claim of equivalence.** Backpropagation computes how a loss varies locally with internal parameters without trying a separate variant for each. A gradient does not identify a defective part. Can [system decomposition](../../theory/definitions/system-decomposition.md) make [credit assignment without a chain rule](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) tractable by letting a learner reason backward from a failed conclusion to the assumptions and interfaces on which it depends? When does the work of establishing and checking those dependencies cost more than the search it saves?
- **A diagnosis can itself be wrong.** Compare what changes when it guides a proposal, when another investigator receives it, and when it persists across problems. A good patch alone does not establish a good diagnosis. A rejected patch need not discredit the constraint on repairs that motivated it.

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

## Provisional destinations

Keep ordinary language for now. Formulating a criticism, using it to direct a change and retaining it for another occasion remain distinct whether or not they acquire a name. The [proposed edits to existing notes](./criticism.md#where-the-material-could-go-after-the-inquiry) cover localization, reverse reasoning and the difference between evidence and its use. The [existing treatment of conflict-directed search](../../theory/cost-sensitive-formalisms-for-tentative-theory-search.md) already covers retaining constraints across branches.

The candidate for separate treatment is **how to derive alternative repairs by working backward from what a particular conclusion requires**. The [three-switch example](./examples/working-backward-to-a-repair.md) goes beyond information loss. Preserving an already correct verdict forces the first move, which does not improve the immediate score. Next ask what information from the first repair survives a change of requirement, and what a predictor given the same evidence can recover. The [comparison of Git, traces and ADRs](../../theory/git-history-agent-traces-and-adrs-divide-work-differently.md) does not settle this question.

## Scope and stopping point

The [vocabulary cleanup](../theory-building-and-selection-based-learning/README.md) can proceed independently. This workshop owns the open question of what, if anything, deserves a distinct account under “content-directed criticism”. The [targeted rollouts workshop](../targeted-rollouts/README.md) can use the distinction between choosing a move and deciding whether to retain its result. Neither workflow is being changed here.

Close when we can explain, with contrasting cases, what the diagnosis lets a learner infer or do beyond rearranging parts and testing results, or show why the proposed distinction fails. State what remains conjectural about the cost of improvement. Preserve any distinct contribution separately and fold supporting material into existing notes where it belongs. This inquiry does not authorize experiments, changes to registered terms or modifications to the analysis schema.
