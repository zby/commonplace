# What is a Gödel machine choosing?

A proof of the value of switching programs, a benchmark score and a record of productive descendants might all be called evidence for self-improvement. Do they concern the same choice? The useful comparison turned out to be about **which alternatives remain available after the choice**. Even exact knowledge of the future results in a lineage can give the wrong ranking for a search that keeps other lineages available.

This is a comparison of the published constructions, not an audit of running code. Hold the outside observer and its questions fixed. Allow the implementation under study to contain its own editor. We need not yet explain how it acquired that decomposition.

## Start with the choice, not the name

[Schmidhuber's Gödel machine](../../../sources/goedel-machines-schmidhuber.ingest.md#quotes) searches for a proof under its current formalization. Its target compares executing a proposed switch program with **continuing the current computation**, including further search for alternative switches. The rewrite can change the proof searcher itself. The [existing theory note](../../../theory/goedel-machines-are-a-proof-governed-case-of-self-modification.md) distinguishes permission to rewrite from obtaining a proof in practice.

Write `V(s, switch)` and `V(s, continue)` for the two utilities in the modeled state `s`. This notation suppresses proof construction. The initial gate requires a proof of the strict inequality, not merely a favorable estimate. A proof that the new solver beats the old solver on every current task may still omit the value of keeping the old search running. Conversely a slower solver could be worth installing if it enables sufficiently valuable subsequent changes. These are implications of the comparison, not reported switches.

The [Darwin Gödel Machine](../../../sources/darwin-godel-machine-open-ended-evolution-self-improving-agents.ingest.md#quotes) separates at least three decisions:

- **Keep the child?** Compilation and retained code-editing ability govern archive admission. A child need not beat its parent.
- **Spend another attempt on which parent?** Performance and the number of viable children affect sampling. Adding a child can change its parent's chance of being chosen again without changing the parent's code or score.
- **What to change?** In the described implementation a separate model receives evaluation logs. A problem description and implementation suggestion go to the coding agent. A score adequate for weighting parents need not supply this diagnosis.

Replacing a proof with a benchmark would leave the original pair of alternatives intact. Branching from a retained archive changes those alternatives. An archived program is part of the current search system when available for reuse, not a component of every descendant.

## Where Huxley's correspondence actually holds

The [Huxley-Gödel Machine paper, §§3.1–3.2 and Appendix A (snapshot required)](../../../sources/huxley-godel-machine-human-level-coding-agent-development.ingest.md) explicitly attempts a mathematical connection. Its clade is an agent together with its descendants. Distinguish three objects:

1. The theoretical quantity evaluates the agent finally selected **within that clade** after expanding a specified node and following a continuation policy. It depends on the state, policy and remaining budget. With selection by true utility this uses the best utility in the final clade.
2. Appendix A restricts the choice to parent or child. The chosen agent becomes the next parent and produces the next child. Final selection is restricted to the final pair. The analysis assumes, among other things, final-agent reward only, repeatable expected task results, known finite budget, unit modification cost and free proofs. The appendix also grants a complete axiomatic system and full knowledge of utility.
3. The practical expansion rule pools observed test successes and failures over a node and its descendants and uses scheduled Thompson sampling. Those counts are not the oracle in the theorem.

The key step in the appendix can be seen without the rest of the machinery. After choosing `a`, both members of the next pair lie in `a`'s clade. Repeating the argument puts the final pair there too. The final selector singles out one member of that pair. Restricting its choice to the clade therefore cannot change the winner. The expected utility of that winner is both the adapted clade value and the action value under the same continuation policy.

That is a real correspondence. It depends on closure of future choices under descent. Evaluating a fixed continuation policy is not by itself a proof that the policy is optimal. And an oracle supplying a comparison is not a procedure for constructing a formal proof in Schmidhuber's machine.

## One retained alternative reverses the ranking

Here is our construction, not a result reported by Huxley's authors. One expansion remains. Two disjoint candidate clades have current utility zero. After expansion we can identify the best agent by its true utility. A third, unrelated agent has known utility `0.6` and remains available for final use.

| Expand | Best result in that clade | Expected clade best | Expected best including the fallback |
|---|---|---:|---:|
| A | `0.7` for certain | 0.70 | 0.70 |
| B | `0.9` or `0`, equally likely | 0.45 | 0.75 |

Restrict the final choice to the expanded clade and A wins. Keep the fallback and B wins. No estimation error, difference in search cost or uncertainty about the fallback was needed. This is not a counterexample to the restricted appendix argument. It shows what breaks when we remove the restriction.

For fixed fallback `b` and random best clade utility `Z`, the archive objective in this one-step problem is

```text
E[max(b,Z)] = b + E[max(0,Z − b)].
```

A clade mean alone does not determine the second term. Even a perfect estimate of that mean discards information useful to the archive. Nor is the clade the only source of missing information: the ranking changes with `b` while both clade distributions stay fixed. In this example the crossover is at `b = 0.5`; above `0.5` and below `0.9`, B wins. At or above `0.9` neither expansion improves the fallback.

This example needs a fallback that can still be selected at the end. [Backtracking](../../../theory/backtracking-keeps-lightweight-search-control-provisional.md) asks for something stronger: restoring an earlier usable state and resuming search from it. Keeping a finished answer available need not preserve the environment that produced it.

What if we want a reusable summary for **any** later fallback? Write `R(b) = E[max(0,Z − b)]`. Its right derivative is `−Pr(Z > b)`: increasing the threshold by a small amount removes that amount from each outcome above it, up to the outcome's remaining excess. For a finite distribution this follows term by term. Knowing the whole response curve thus recovers the distribution. A single number suffices for one specified fallback; being prepared for all thresholds can require retaining the entire distribution. This result concerns exact values, not just picking a winner among a fixed pair.

An archive with costs, noisy final selection, dependent branches or several remaining attempts needs a different calculation. In particular these numbers do not estimate the performance of either empirical system.

## What remains without numerical utility?

Suppose we want a repair that beats the fallback `b` by the applicable [local comparison](./direction-without-a-global-score.md). For each available fallback, record the probability that a branch produces at least one such repair. We need neither a score for every repair nor a best member of the archive. Failure to establish a preference counts as no demonstrated improvement, not as evidence of inferiority.

Even with a consistent strict order `low < modest < good < excellent`, rankings can reverse. A always yields `good`. B yields `low` or `excellent` with equal probability. Against `modest`, A wins with certainty and B half the time. Against `good`, A never wins and B still wins half the time. Only the indicated comparisons matter. This is a different objective from expected utility: it values the occurrence of an improvement, not its size.

If all we kept was whether each trial beat the first fallback, we could not reconstruct the answer for the second. Replace B's `excellent` outcomes with `good` and the old record is identical. This is a concrete reason to keep some rejected or superseded work available for comparison when the thing to beat may change.

## Can we separate the editor from the edited system?

[Hyperagents](../../../sources/hyperagents.ingest.md#quotes) places task and meta agents in one editable program. The meta agent can change how future modifications are generated. In the main DGM-H experiments the outer parent selection and evaluation machinery remain fixed. This is a useful intermediate boundary: put the change generator inside the mutable candidate without putting every rule for choosing among generators there too.

Let `K(e,x,h)` denote the distribution of edits produced by editor `e` on target `x` with evidence `h`. Self-editing gives observations along a diagonal: each version's editor acts on its own target. If performance changes from `K(e₀,x₀,h₀)` to `K(e₁,x₁,h₁)`, what improved? A better editor, a more editable target and easier access to the relevant evidence can all change the result.

[Waiting for Gödel](../../../sources/waiting-for-godel-self-improving-agents.ingest.md#quotes) supplies an actual intervention: both editors attempt the same three archive targets, with three attempts each. The reported editor advantages vary and are not uniformly distinguishable from zero. In a separate Hyperagents comparison, telling the starting editor where to find evaluation logs substantially narrows the reported gap. These results do not establish that editor changes are generally dispensable.

A further question is whether an editor advantage travels between targets. For fixed evidence access and a common evaluation rule let `mᵢⱼ` be mean improvement by editor `i` on target `j`. Then

```text
(m₁₁ − m₀₁) − (m₁₀ − m₀₀)
```

measures how much the editor contrast changes with the target. A zero value permits an additive editor-plus-target description on these four cells; it does not establish transfer to new targets. With nonzero interaction, even the ranking of editors can depend on the target mix. If exchanging editors requires rewriting their interfaces, those adaptations are part of the intervention. A role named in a decomposition is not necessarily a freely exchangeable block.

## What to carry back to the framework

- **A move on what?** Installing a rewrite changes the active program. Adding a child changes the archive. Expanding one node spends budget and changes later choices. An edge between two programs can describe the same code difference in all three cases and omit the consequential distinction.
- **Information for which continuation?** A clade value can answer the restricted question exactly and still misrank investments when alternatives survive. Compare [what a learner must remember](./remember-enough-to-choose-or-to-continue.md).
- **Which parts survive exchange?** The roles of solver and editor can be separated analytically. The [safe exchange question](./when-is-recombination-safe.md) asks what must hold before their independent reuse is warranted.

For [targeted rollouts](../../targeted-rollouts/README.md), the corresponding question is whether we are committing to one investigation or buying another attempt while keeping an existing answer. The calculation does not supply a scalar measure of intellectual value. It shows why even a satisfactory measure of finished work would leave the investment question open.
