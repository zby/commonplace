# Techniques for finding a better system, and what each costs

Drafted 16 December 2026 by an agent (Claude Fable 5.2) from a discussion with the operator. The framing and the conclusion are the operator's. The table is the agent's and has had no second reader. It replaces the comparison "diagnosis versus search" in the [README](./README.md) with a choice among techniques.

## The statement

Operator's conclusion, 16 December 2026.

**Techniques for finding a better system are compared by their costs. Each needs something in place before the work, has a cost per step during the work, needs some number of steps, and carries a risk that its proposal is wrong. A technique is good where that total is low. Reasoning from a decomposition is one way to lower it, by trading trials for derivation. It is not what the techniques have in common.**

An earlier formulation the same day made [system composition](../../theory/definitions/system-decomposition.md) the unifying idea: each technique is made available by a composition. That is true and too weak to organize the comparison. A technique that uses no internal structure treats the system as one atom, so every technique fits. What differs between techniques, and what binds a learner, is cost.

Decomposition keeps two roles. **Where a decomposition is evident, a technique can reason from it.** And **a decomposition is what lets us calculate a cost**, for any technique. The number of trials depends on the number of units. The number of tests in a bisection depends on the number of stored versions. Whether single comparisons suffice depends on how strongly the parts interact. The [worked examples](./examples/README.md) are calculations of this kind: [how many states a learner must distinguish](./examples/remember-enough-to-choose-or-to-continue.md) under named repairs and under random ones, [how many numbers a backward message needs](./examples/working-backward-to-a-repair.md#how-much-of-the-backward-calculation-can-we-reuse), [how many edits a shared rule saves](./examples/when-does-a-neutral-edit-help.md#one-rule-or-many-copies). Where no decomposition is evident, the cost has to be measured instead.

## The frame

A learner has a system and wants a better one. Repairing a failure is the special case where "better" means a broken requirement holds again. Debugging is that goal, not a technique. A debugger can use any technique below, and so can a learner looking for an improvement when nothing has failed.

The list is open. There is no fixed number of techniques. These are ones we know.

A full step toward a better system has two parts: produce a candidate, and have a reason to prefer it. Some techniques only produce candidates and need a comparison to complete the step. Others derive the candidate and carry their reason with them.

The cost has two parts that do separate.

- **Before the work.** Whatever the technique needs has to be in place: stored versions, a test, a population of candidates, established rules for how the parts combine. This is paid once and reused. Establishing rules and coupling can be assumed done at this stage.
- **During the work.** What binds is the cost of reaching an answer with what is in place. Inside that cost, dividing a question further and inspecting the pieces do not separate cleanly. Only the total is firm.

## Known techniques

| Technique | In place before the work | Cost during the work | Good when | Fails or gets expensive when |
|---|---|---|---|---|
| Try a random edit, then compare | Editable units and a way to compare | One comparison per edit | Comparing is cheap and single edits can improve | A gain needs several coordinated edits, as in the [writer and reader](./examples/mutation-and-the-multilinear-extension.md#where-the-correspondence-breaks). The number of edits to try grows with the number of units. |
| Try every candidate | A small candidate set and a decisive test | One test per candidate | The set is small and the test settles the matter | The set is large, or no candidate in it works |
| Recombine parts, then compare | Several candidates with corresponding parts, and a way to compare | One comparison per offspring | Blocks interact weakly, so the acceptable systems are close to [a product of blocks](./examples/when-is-recombination-safe.md) and few offspring are wasted | Parts that work separately fail together. A change of encoding changes what is exchanged. |
| Vary one thing and measure | A way to switch one unit and measure the result | One trial per unit, repeated under noise | Effects add up | Effects interact, so [single comparisons miss a joint cause](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) |
| Gradient step | Many parameters that take nearly continuous values, combined by differentiable operations | About one extra evaluation per step, for all parameters at once | The function is smooth relative to the step | Curvature or interaction dominates the step. A zero gradient hides a finite change, as at the origin of the [two-factor map](./examples/when-does-a-neutral-edit-help.md#a-neutral-change-that-lets-gradient-descent-start). |
| Bisect retained versions | Earlier versions of the checked part, kept in order, with a repeatable test and one good and one bad endpoint | A number of tests logarithmic in the number of versions | Something used to work and the failure stays once introduced | The versions were not kept. The test is noisy, or an intermediate version does not run. It locates a change and explains nothing. It does not apply when nothing has regressed. |
| Keep the reason for a failure | A failure reason stated in terms that other candidates share | Stating the reason once, then a lookup per candidate | The reason is sound and covers many candidates | The reason is only conjectured, or [not minimal](./examples/derive-exchangeable-blocks-from-conflicts.md#the-same-conflicts-tell-us-which-settings-to-reopen), so it prunes without showing what to reopen |
| Work backward from a requirement | Established rules for the components and their coupling | A derivation, with no trial until the result is checked | The rules hold and the requirement stays compact as it travels backward. It can [rule out a whole family](./examples/which-side-of-an-interface-can-repair-a-failure.md#work-backward-from-a-verdict) and [construct a repair](./examples/working-backward-to-a-repair.md#a-backward-calculation-that-constructs-a-patch) whose first move no score rewards. | The rules are wrong or incomplete. The set of alternatives grows as it travels backward. |
| Ask a predictor for a candidate, then compare | A predictor trained on similar problems, and a way to compare | One query per candidate, plus the comparison | The problem resembles what the predictor has seen | The problem is new to it. A fluent candidate is not a tested one. |
| Reuse an earlier solution | A retained solution and a way to recognize that it applies | Recognition, then applying it | The problem recurs and recognition is cheap | Recognition is unreliable, or the stored solution has gone stale |
| Restructure without changing behavior | An edit that preserves behavior | The edit now; the saving comes later | Later changes will fall along the new units | The expected changes do not come, or [waiting would have cost the same](./examples/when-does-a-neutral-edit-help.md#one-rule-or-many-copies) |

## What the table says

- **Decomposition is one way to lower cost, not the only one.** The gradient step, the kept failure reason and working backward use rules for how parts combine. They trade trials for derivation. Other rows lower cost differently: stored candidates and an order (bisection), a stored solution (reuse), experience compressed into a predictor, or simply cheap trials. The standing question [When do we need decomposability?](../../theory/questions/when-do-we-need-decomposability.md) makes the same point for inspection: decomposition competes with tracking, sampling and learned approximation.
- **Coarse techniques are cheap to set up and expensive in trials.** [Verdicts on whole systems](./examples/derive-exchangeable-blocks-from-conflicts.md#the-hard-part-has-moved) can require testing every combination. Techniques that use internal structure save trials and cost the work of reaching an answer from the parts. Gradient descent is the favorable extreme: everything it needs is supplied by construction, and one step costs about one extra evaluation. A model read as weights is the unfavorable one: the description is exact and using it exceeds any budget. Prompts read as English are cheap to use, and the rules hold only approximately.
- **What is in place before the work is a design choice.** A network is built from many small continuous parameters so that gradient descent can run. A development system keeps earlier versions so that bisection can run. Neither is a fact about numbers or about time. Bisection in particular works on the development system: the program, a store of its earlier versions and the test. A history that nobody retained offers nothing to bisect.
- **A gradient step is a derivation, and so a kind of diagnosis.** It reasons from the parts of the computation to a proposed change. The proposal is guaranteed to help only for a class of functions. Working backward through component rules has the same shape. The gradient is local, and it says how each parameter should move, not which part broke a guarantee.
- **Varying one thing and measuring estimates what a gradient computes.** In the exact case, [paired random edits weighted by their measured margins](./examples/mutations-and-gradient-steps-through-one-binding.md) recover the gradient step in expectation. The price is one trial per unit.
- **Producing a candidate is not yet a step toward a better system.** A random edit, a recombination, a predicted candidate or a reused solution needs a comparison before it counts as an improvement. Even where blocks are exactly exchangeable, recombination guarantees an acceptable offspring, not a better one.
- **A derived candidate carries a reason, valid inside its class.** Fixed-step gradient descent takes its step with no comparison, and for smooth functions with a small enough step that is justified. Outside the class the reason fails, and only a check that can reject the result would notice. Describing a step as a choice among alternatives is always possible and [does not show that anything was tested](./can-every-learner-be-described-as-selecting.md).
- **"Good when" names where the total cost is low.** For a technique that relies on some structure, that is where the structure holds. An idealized decomposition is the case where it holds with exceptions: the derivation stays cheap and the risk of a wrong proposal rises. The open question for each row is how fast that risk grows and what a check costs.

## Limits of "in place before the work"

Treating rules and coupling as already established carries the argument, so its limits matter. The [definition](../../theory/definitions/system-decomposition.md#cost-of-inspection) names them. A rule established for one use may not cover a new question. An edit to the system can call an established rule into question. An idealized rule was established only up to a bound on exceptions. For code and for gradient descent the assumption is safe. For prompts it has to be earned: nobody has measured how often the English reading fails.

## For Commonplace

These are readings, not measurements.

- A random edit is a rewrite of an instruction.
- Recombining is merging clauses from two prompts and comparing the results. It wastes few trials only as far as the [English reading](../../theory/english-can-approximate-a-model-defined-prompt-language.md) of clauses as independent parts holds.
- Varying one thing is running with and without a suspect instruction. The credit-assignment note already recommends it and gives its cost: one replay per entry, more when two entries interact.
- Bisection is available because Git retains each version of an instruction. The test is noisy.
- Asking a predictor is asking the model for a patch. It is cheap, and it is the technique the others have to beat.
- There is no gradient. A model's criticism used as a direction is a backward derivation through rules that hold only approximately.
- Working backward is cheap and rests on those same approximate rules. Recorded rationale is what it works from.

The [side question](./side-questions.md) about what ordinary work should leave behind now has a criterion. Something is worth keeping in place if a technique that needs it costs less in total than the alternatives. The [next step in the README](./README.md#next-measure-the-costs-for-a-store-of-prompts) would measure some of these costs.
