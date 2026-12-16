# Which decomposition does a learner use?

Working question from the operator, 16 December 2026. Backpropagation exploits a particular decomposition. What is the corresponding object for mutation, recombination, selection and debugging? Dividing the parameters into subsets seems close, but misses something. We want a definition that helps us discover what improvement a decomposition makes affordable, without defining a decomposition by its success.

## Start with a change we cannot make one component at a time

A writer and reader each use format 0 or 1. Each implements its own format perfectly. Both formats work; the new one is cheaper. Suppose we score the four configurations as follows, with larger scores better:

| Writer w | Reader r | Score |
|---|---|---|
| 0 | 0 | 8 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 10 |

Start at 00. A search that flips one component at a time and retains only improvements is stuck. No information is missing. Both local specifications hold. The constraint is on their interaction.

Describe exactly the same configurations by `u = w` and `v = w XOR r`: the writer's format and whether the two disagree. Recover the reader by `r = u XOR v`. Varying `u` while holding `v` fixed now takes 00 straight to 11 in the original coordinates. The system at 00 ceased to be a local optimum **for single-coordinate moves**. The score assigned to each system stayed fixed.

What did the work? Renaming the states while transporting the old moves unchanged would leave the learner stuck. Giving the original learner a joint flip would suffice without changing coordinates. In fact, a learner that just tries every pair will find it quickly here. Why bother discovering a variable? Perhaps because the same relation tells us which changes belong together across many migrations, without trying every pair. Or perhaps the only useful product was one more move.

A further trap: describing the endpoints does not implement the transition. If we must keep serving traffic, can deploy only one component at a time and cannot tolerate a mismatch, the new coordinates offer no safe path. A dual-format reader would enlarge the space of systems; atomic deployment would change the moves. Neither follows from the change of variables. This concerns [what can actually be changed](../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), not just what we call one change.

## A candidate definition and two different uses

**System decomposition** describes a system as a composition of component systems. It specifies how each component behaves under given conditions and how the components are coupled. Together the component rules and the coupling account for the behavior of the whole within the stated scope.

This wording adapts [Ashby's account of machines and coupling](../../sources/ashby-introduction-to-cybernetics-1956.ingest.md) (snapshot required, §§4/6–4/9, 4/14). Coupling specifies how components supply inputs to one another while their local rules remain applicable. Feedback is allowed; independence is a special case. Adding a measuring instrument may reveal how a machine works. Describing the coupling between machine and instrument decomposes the enlarged system, not the machine itself.

A system decomposition is **recursive** when the same analysis is applied to components. An **atom** is a component whose behavior the account takes as given. Bare *decomposition* remains ordinary language unless it clearly abbreviates the compound. A configuration, a computation, a requirement and a history need not have the same parts; whether a given division of any one of them supplies a system decomposition is a question, not a stipulation.

For a *family of configurations*, also ask what alternatives each part admits, which combinations are possible and how to realize them. Projecting onto a subset of existing parameters is one way to describe a part, not the general case. A learner might discover a useful decomposition of the computation while leaving its editable parameters alone.

Try this mathematics before deciding what belongs in a definition. Let `X` be the systems being compared, `p_i(x)` a description of aspect `i`, and `D(x)` their tuple. The aspects may share parameters. They can also be new quantities computed from several parameters. A list of observations is not yet an account of composition.

- **Describing behavior.** To account for a property `F`, exhibit a rule `C` such that `F(x) = C(D(x))` on the stated domain. If two systems have the same description but different `F`, no such rule suffices. Passing that test still need not yield an affordable rule. Our [quotation example](./what-does-a-diagnosis-change-about-search.md#give-both-investigators-the-repair) asks for different `F`s: occurrence anywhere and occurrence at the cited location.
- **Constructing alternatives.** If the parts reconstruct the system, a composition `B` on admissible tuples satisfies `B(D(x)) = x`. Many useful descriptions discard detail. Instead ask for an operation that, given `x` and a requested change, constructs a system with that change while preserving named other properties. Which combinations are possible, which are reachable from here, and what does the operation cost? [Reading a property](../../theory/probe-decodability-does-not-establish-a-causal-part-in-weights.md) need not supply this operation.

The equations alone admit a lookup table or putting the answer in one variable. They test sufficiency, not whether we have explained anything. Do we need component rules that remain usable under substitutions? If so, which substitutions? A decomposition into records and a permutation guarantee settles preservation of record count while leaving stability of equal keys open. We should not reject useful partial knowledge for failing to reconstruct the whole system.

## What can be distinguished, and what can be changed?

Each aspect partitions the systems into groups with the same value. These are partitions of **systems**, not of the parameter list. For the migration, agreement groups 00 with 11, and disagreement groups 01 with 10. The full tuple determines a property exactly when that property is constant within each group of systems sharing the tuple. This says nothing about the cost of computing it.

Separately, draw a directed edge for each available elementary move and charge its cost. Fix what the learner can observe and what that costs, too. To change one aspect while preserving another at every step, look for a path **inside the group where the preserved aspect has its current value**. Under single-component deployment, 00 and 11 are in the same agreement group but disconnected within it. This holds even though *every* combination of format and disagreement is representable. Independent choice on paper does not imply independent control.

For live service, distinguish literal format equality from successful communication. A reader accepting both formats preserves communication through a staged rollout without preserving equality. That alternative comes from questioning which property the choice of coordinates was supposed to protect. By contrast, in offline search a proposal may be assembled through broken intermediate drafts if only its endpoint will run. Do not silently charge one problem for the other's constraints.

## Which parts, for which operation?

| Operation | Object divided up | What the learner exploits | What does not follow |
|---|---|---|---|
| Mutation | Candidate | Editable units and alternatives | That an edit preserves anything of interest |
| Recombination | Parent candidates | Corresponding parts and a way to assemble offspring | That individually successful parts work together |
| Selection | No internal division required | A comparison can reject a whole candidate | That it tells the proposer what to vary next |
| Retaining partial successes | Goal and available changes | Recognizable subgoals and moves that protect earlier gains | That disjoint parameters suffice |
| Backpropagation | Evaluation computation | Local derivatives and accumulation along shared paths, even when one weight occurs at many nodes | A unique allocation of fault or a choice of optimizer |
| Bisection | Version history | Ordered reproducible variants and a repeatable test with opposite endpoint verdicts | That a located transition is the first or explains the failure |
| Conflict analysis | Constraints and their implications | Dependencies sufficient to exclude a combination in other branches | A sound exclusion when premises are only conjectured |
| Explanation-directed debugging | An argument for the expected behavior | How component guarantees jointly support a conclusion | That the account is correct, cheap or needed to find this repair |

These can cooperate in a single learner. The table mixes ways to propose changes, calculate consequences, select and preserve results. They are not competing definitions of learning. [Selection-based learning](../../theory/definitions/selection-based-learning.md) asks what varies, what favors one alternative over others and what persists. Neither a gradient calculation nor a successful diagnosis by itself establishes that candidates passed through a reject-capable gate.

## Relating the component rules to changes and goals

Distinguish what we can change, how the system computes, what it does, what we want, and how the search itself proceeds. They need not divide into corresponding parts. A shared weight can influence many operations. Backpropagation uses a decomposition of the computation to calculate how a loss depends locally on the adjustable parameters. In the migration, the requirement of agreement couples two separately deployable components. In [version history](../../theory/git-history-agent-traces-and-adrs-divide-work-differently.md), one change may implement several independent decisions.

**Conjecture:** some gains from understanding come from discovering a way to translate a desired change in behavior into a cheap intervention that preserves other achievements. A successful translation might teach us a reusable move, reveal which proposals cannot work, or show where another capability is needed. Distinguish the cost of discovering, checking and maintaining that translation from what it saves on later searches. Give a rival the same successful move: what is left to gain from retaining the account that generated it?

## The next comparison: give the rival a general move too

Fable and Neon independently recommended comparing families of changes and charging for discovering the representation. A change of coordinates chosen *after* solving the problem can always put a known winner one step away if arbitrary relabeling is free. Fix the available observations, elementary moves and allowed ways to build new ones before asking what was saved.

Give both learners a general operation: switch every member of a supplied group to any requested common format. Adding more readers or formats no longer distinguishes them. Now let two writers share one reader, and ask to migrate only one writer. With single-format endpoints and both links required, the common reader forces agreement across both links. Switching just the requested pair breaks the other link. A learner that knows only the old group needs a way to discover the new dependency.

Give the rival the dependency graph as well. Following equality links now recovers the whole group. If that solves the task, a general graph operation captured the benefit; no additional advantage of an explicit explanation has been shown. Next let one reader accept both formats. Following every link as equality now needlessly couples the writers. Does retaining *why* we grouped the components help derive where propagation should stop? A predictor may do just as well. Compare unnecessary changes, missed constraints and total effort, not the ability to recite the rationale.

A second direction is weaker than independence: can we order repairs so that later ones preserve earlier achievements? That would also require an available repair at each stage. A triangular pattern of dependencies alone cannot guarantee feasible settings. Test whether this account can explain cases that neither a single joint edit nor independent adjustment handles economically.

## Cybernetic precedents and possible ingests

Already in the KB; check the cited passages in the pinned snapshots before promotion. No need to ingest these books again.

- [Ashby, *An Introduction to Cybernetics*](../../sources/ashby-introduction-to-cybernetics-1956.ingest.md) (snapshot required for §6/11): changing from `x,y` to difference and sum changes the diagram of immediate effects in his example. §13/21 separately relates reducibility and separately accessible inputs to faster selection. Does the learner discover the transformation, or is it supplied? Independent dynamics need not give independent controls.
- [Ashby, *Design for a Brain*](../../sources/ashby-design-for-a-brain-1960.ingest.md) (snapshot required, §§11/5, 19/15): independent wheels with success probability `p` take `p^(-N)` expected rounds if all are respun on failure, versus `N/p` if solved sequentially and successes protected. Count rounds separately from wheel spins. Which analogue of protection survives interacting requirements?
- [Simon on complexity](../../sources/herbert-simon-architecture-of-complexity.ingest.md): distinguish stable intermediate assemblies from approximate dynamical independence. Do not import the latter without [its conditions](../../theory/a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md). [Dijkstra](../../sources/ewd472-guarded-commands.ingest.md) and [Morgan](../../sources/morgan-the-specification-statement.ingest.md) offer a check on working backward from a desired result: deriving a condition on an input is not yet synthesizing an edit.

Fable 5.2 and Neon (Gemini 4, high) reviewed the same draft independently, from the text and memory only. Their advice informed the revision above. The following are **unverified search leads**, not findings attributed to the papers, nor authorization to ingest them. Check bibliographic details and actual coverage first.

| Priority for this inquiry | Candidate source | What would make it worth ingesting? |
|---|---|---|
| First: requirements versus moves | Suh, *Axiomatic Design Theory for Systems* (Neon; Fable also suggested Suh) | Which conditions allow a sequence of adjustments to preserve previous gains? Does the account cover discrete compatibility or only local sensitivity? |
| First: a strong learner without a supplied explanation | Thierens & Bosman, *Optimal Mixing Evolutionary Algorithms* (Neon) | How are groups learned, proposed and evaluated? Separate discovering linkage from knowing how to exploit it. |
| First: a view versus an edit | Foster et al., *Combinators for Bidirectional Tree Transformations* (Neon) | What do the update laws preserve when a description omits details? What must we add to constrain intermediate states? |
| If the coordinate claim survives | Liepins & Vose, *Representational Issues in Genetic Optimization* (Fable) | Which changes of representation are allowed, and how much knowledge of the solution do they presuppose? |
| If scaling the migration | Watson, Hornby & Pollack, *Modeling Building-Block Interdependency*, or Watson's *Compositional Evolution* (Fable) | Can a recursive agreement problem distinguish learning which variables interact from reusing a fixed grouping? |
| If pricing inference over known dependencies | Dechter, *Bucket Elimination: A Unifying Framework for Reasoning* (Fable) | Which structural quantity bounds the cost of exploiting a known decomposition, as distinct from discovering it? |

Keep geometric crossover, observation versus control, and changes of basis in Boolean functions in reserve. The immediate question is not how many formalisms describe the four states. It is which one predicts what happens when the same learner confronts a changed dependency.