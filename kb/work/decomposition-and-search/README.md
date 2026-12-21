# What does understanding a system buy in the search for improvements?

**Posed by the operator on 16 December 2026.** A learner observes the result of a whole system but can change its parts. How can it use that result to decide *which* internal change to try? What does reasoning about the parts and their composition add when the learner can already mutate, recombine, evaluate and select alternatives?

The operator singled out the contrast between trying variants and debugging from an explanation of the failure. The examples seem clear; the boundary does not. Preserve the problem even if the answer cuts across the proposed categories.

## Where the inquiry stands

Operator's conclusion, 16 December 2026:

**Techniques for finding a better system are compared by their costs. Each needs something in place before the work, has a cost per step during the work, needs some number of steps, and carries a risk that its proposal is wrong. A technique is good where that total is low. Reasoning from a decomposition is one way to lower it, by trading trials for derivation. It is not what the techniques have in common.**

[Techniques for finding a better system, and what each costs](./techniques-for-finding-a-better-system.md) develops this with a table of known techniques. Read it first.

The answer did cut across the proposed categories.

- **Debugging is a goal, not a technique.** Repairing a failure is the case where "better" means a broken requirement holds again. Trying variants and reasoning from an explanation are both available to a debugger, and to a learner improving a system in which nothing has failed.
- **Understanding buys fewer trials.** It costs a derivation, and it risks a wrong proposal where the rules it reasons from do not hold.
- **Decomposition keeps two roles.** Where a decomposition is evident, a technique can reason from it. And a decomposition is what lets us calculate a cost, for any technique. Where none is evident, the cost has to be measured.
- **Selection does not divide the techniques.** A comparison completes the techniques that only produce candidates. A technique that derives its candidate can step without one, and is justified in doing so only inside its class of problems.

The library claim this serves is the criticism conjecture in [the article on retaining a theory](../../articles/what-does-a-learning-system-gain-by-retaining-a-theory.md#bet-one-a-formulated-diagnosis-directs-the-next-attempt): a formulated reason for a failure, supplied to later steps, may yield more than variants selected by score. In the present terms, the conjecture says that one technique costs less in total than another for some class of problems. That note is due for rewriting.

## What is distinctive in Commonplace's setting

Operator direction, 16 December 2026. At the level of abstraction of the [worked examples](./examples/README.md), the analysis mostly repeats results from the 1950s and 1960s. What is distinctive about the systems Commonplace studies is the budget. Three cases differ in what reasoning from the parts costs:

| Case | Description by parts | Cost to reason from it |
|---|---|---|
| Code | Exact | Affordable |
| LLM as weights and operations | Exact | Exceeds the budget |
| Prompts read by ordinary English semantics | [Idealized](../../theory/definitions/system-decomposition.md#grade): a candidate that must earn a bound on exceptions | Cheap, with a risk of wrong proposals that nobody has measured |

The library already states this setting. Do not rebuild it here.

- [English can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md): English is a candidate coarse account of what a prompt does. Interactions between clauses must stay within tolerance. The note proposes a clause-variation trial and reports none.
- [Credit assignment without a chain rule](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md): softer traces, implicit coupling and noisier failures make a store of prose harder to debug than code. It already prices one technique: one replay per suspect entry.
- [Decomposition-based answerability](../../theory/definitions/decomposition-based-answerability.md) and [affordable inspection](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md): the budget.
- [When do we need decomposability?](../../theory/questions/when-do-we-need-decomposability.md): decomposition competes with tracking, sampling and learned approximation when a budget binds.

The unknown part is mostly the coupling. Each prompt may be followed well alone, while the bound on exceptions has to hold with the parts composed. [One setting that supplies several uses](./examples/README.md#what-the-examples-share), such as one model serving two prompts, is the idea from the examples that applies directly.

## Next: measure the costs for a store of prompts

For code and for gradient descent the costs can be calculated from an evident decomposition. For prompts they have to be measured. The exact examples say what to measure:

| Exact calculation | What to measure for prompts |
|---|---|
| Interaction term in the [multilinear example](./examples/mutation-and-the-multilinear-extension.md#where-the-correspondence-breaks) | How much does a paired edit differ from the sum of two single edits? This decides whether running with and without one suspect is enough. |
| [Product test](./examples/when-is-recombination-safe.md) for exchangeable parts | What fraction of merged prompts break? This is the waste when recombining clauses. |
| [Substitution test](./examples/when-can-we-forget-the-implementation.md) | How fast does a nearly sufficient description drift over repeated edits? |
| [Working backward](./examples/working-backward-to-a-repair.md) | How often is a repair derived from the English reading wrong? At what rate does it stop beating trials? |

The baseline for every comparison is the cheapest technique: ask the model for a patch and compare.

Do not redo the toy models with a tolerance added. Simon's 1962 result already treats approximate decomposition, and its measure [does not transfer to static artifacts](../../theory/a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md). Two steps are proposed:

1. One short derivation that fixes what to measure: the cost per step of each technique, the number of steps, and the cost of a wrong proposal against the cost of the trials a derivation saves.
2. One worked case on real prompts. Take a Commonplace instruction with several clauses and read it as English. Record the predicted effect of each single and paired edit before running anything. Then measure where the predictions fail.

Step 2 is an experiment with paid model calls. The operator has not authorized it.

## What the exact case established

These are cost calculations from an evident decomposition.

- Verdicts on whole systems cannot certify which parts are exchangeable without querying every tuple. A reasoned account of the component rules [changes the information available](./examples/derive-exchangeable-blocks-from-conflicts.md#the-hard-part-has-moved), not just the order of trials.
- A requirement on a case that already passes can [force the first move of a repair](./examples/working-backward-to-a-repair.md#a-backward-calculation-that-constructs-a-patch). That move does not improve the score, so a strict hill climber cannot begin.
- Even an exact description that predicts every unrestricted update [need not predict the update under a restriction](./can-every-learner-be-described-as-selecting.md#what-survives-when-an-edit-becomes-impossible).

## Files

- [Techniques for finding a better system, and what each costs](./techniques-for-finding-a-better-system.md) holds the conclusion and the table.
- [State of the main line](./state-of-the-main-line.md) summarizes the three files below, the source findings and what a comparison must preserve. It was written before the conclusion and still speaks of diagnosis against search.
- [What does a diagnosis change about search?](./what-does-a-diagnosis-change-about-search.md), [Criticism and debugging](./criticism.md) and [What a reason for failure tells us beyond the verdict](./a-reason-for-a-failure-covers-more-than-the-failed-candidate.md) carry the earlier main line. Six source ingests link to the last two.
- [examples/](./examples/README.md) holds thirteen worked exact cases. [Can every learner be described as selecting?](./can-every-learner-be-described-as-selecting.md) belongs with them.
- [Open comparisons and source leads](./open-comparisons-and-source-leads.md) keeps the unsuperseded parts of two deleted drafts. Its table of operations is superseded by the techniques table.
- [Side questions](./side-questions.md) holds two operator questions that do not block the main one: which decompositions ordinary work should leave behind, and maintaining the producer after bootstrap. The first now has a criterion: something is worth keeping in place if a technique that needs it costs less in total than the alternatives.

Landed and deleted on 16 December 2026: the handoffs and plans behind the [paired definition](../../theory/definitions/system-decomposition.md) and the [selection-based view](../../theory/definitions/selection-based-learning.md), the framework draft with its notation, and the audit of selection-based learning. Git history keeps them; the last commit that contains them all is `865226242`. The audit's unapplied wording fixes went to the [vocabulary workshop](../theory-building-and-selection-based-learning/residual-wording-fixes-from-the-selection-audit.md).

## Provisional destinations

Keep ordinary language for now. Formulating a criticism, using it to direct a change and retaining it for another occasion remain distinct whether or not they acquire a name. The [proposed edits to existing notes](./criticism.md#where-the-material-could-go-after-the-inquiry) cover localization, reverse reasoning and the difference between evidence and its use. The [existing treatment of conflict-directed search](../../theory/cost-sensitive-formalisms-for-tentative-theory-search.md) already covers retaining constraints across branches.

The candidate for separate treatment is **how to derive alternative repairs by working backward from what a particular conclusion requires**. The [three-switch example](./examples/working-backward-to-a-repair.md) goes beyond information loss. Preserving an already correct verdict forces the first move, which does not improve the immediate score. Next ask what information from the first repair survives a change of requirement, and what a predictor given the same evidence can recover. The [comparison of Git, traces and ADRs](../../theory/git-history-agent-traces-and-adrs-divide-work-differently.md) does not settle this question.

A second candidate is the conclusion itself: techniques compared by cost, with decomposition as one way to lower it and as the means of calculating it. Hold it in the workshop until a worked case shows that it changes a design decision. Check it first against neighbouring ideas outside the KB, such as evolvability and design for testability, which this workshop has not read.

## Scope and stopping point

The [vocabulary cleanup](../theory-building-and-selection-based-learning/README.md) can proceed independently. This workshop owns the open question of what, if anything, deserves a distinct account under “content-directed criticism”. The [targeted rollouts workshop](../targeted-rollouts/README.md) can use the distinction between choosing a move and deciding whether to retain its result. Neither workflow is being changed here.

Close when we can explain, with contrasting cases, what the diagnosis lets a learner infer or do beyond rearranging parts and testing results, or show why the proposed distinction fails. State what remains conjectural about the cost of improvement. Preserve any distinct contribution separately and fold supporting material into existing notes where it belongs. This inquiry does not authorize experiments, changes to registered terms or modifications to the analysis schema. The worked case proposed above needs the operator's authorization first.

Under the conclusion of 16 December, the closing condition reads: say for which problems reasoning from the parts costs less in total than the alternatives, with contrasting cases, and state what remains unmeasured.
