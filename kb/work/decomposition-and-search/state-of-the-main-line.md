# State of the main line

Moved unchanged from the workshop README on 16 December 2026. It summarizes where the three main files stand and what any comparison must keep apart. The [README](./README.md) states the question these serve.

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
