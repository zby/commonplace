# Open comparisons and source leads

Kept on 16 December 2026 from two exploratory drafts, *Which decomposition does a learner use?* and *One space of possible systems, many decompositions*. The rest of those drafts was superseded by the [registered definition](../../theory/definitions/system-decomposition.md) and the [worked examples](./examples/README.md), and was deleted; Git history keeps it. The sections below are unchanged text. They are leads, not findings.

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

These can cooperate in a single learner. The table mixes ways to propose changes, calculate consequences, select and preserve results. They are not competing definitions of learning. [Selection-based learning](../../theory/definitions/generate-and-test-learning.md) asks what varies, what favors one alternative over others and what persists. Neither a gradient calculation nor a successful diagnosis by itself establishes that candidates passed through a reject-capable gate.

**Conjecture:** some gains from understanding come from discovering a way to translate a desired change in behavior into a cheap intervention that preserves other achievements. A successful translation might teach us a reusable move, reveal which proposals cannot work, or show where another capability is needed. Distinguish the cost of discovering, checking and maintaining that translation from what it saves on later searches. Give a rival the same successful move: what is left to gain from retaining the account that generated it?

## Give the rival a general move too

Fable and Neon independently recommended comparing families of changes and charging for discovering the representation. A change of coordinates chosen *after* solving the problem can always put a known winner one step away if arbitrary relabeling is free. Fix the available observations, elementary moves and allowed ways to build new ones before asking what was saved.

Give both learners a general operation: switch every member of a supplied group to any requested common format. Adding more readers or formats no longer distinguishes them. Now let two writers share one reader, and ask to migrate only one writer. With single-format endpoints and both links required, the common reader forces agreement across both links. Switching just the requested pair breaks the other link. A learner that knows only the old group needs a way to discover the new dependency.

Give the rival the dependency graph as well. Following equality links now recovers the whole group. If that solves the task, a general graph operation captured the benefit; no additional advantage of an explicit explanation has been shown. Next let one reader accept both formats. Following every link as equality now needlessly couples the writers. Does retaining *why* we grouped the components help derive where propagation should stop? A predictor may do just as well. Compare unnecessary changes, missed constraints and total effort, not the ability to recite the rationale.

A second direction is weaker than independence: can we order repairs so that later ones preserve earlier achievements? That would also require an available repair at each stage. A triangular pattern of dependencies alone cannot guarantee feasible settings. Test whether this account can explain cases that neither a single joint edit nor independent adjustment handles economically.

The migration is the writer and reader of the [multilinear example](./examples/mutation-and-the-multilinear-extension.md#where-the-correspondence-breaks): two components that must agree on a format, where no single flip improves the score.

## Must the parts be smaller?

The operator asks whether a part must be smaller than the whole, and whether embedding the system in a larger one could help us answer a question. Smaller in number of possible states, description length, number of independently adjustable quantities, or difficulty of one inference? These can come apart.

Take a long computation on an n-bit register made of reversible steps, each flipping one bit conditional on two others. At every stage the register has as many possible states as the input. Indeed each intermediate state determines the *entire* input if we know the preceding steps. None of these variables partitions inputs more coarsely. Yet each step has a short rule and touches only three bits. Here we decompose the **transformation**, not the information carried by the state. Splitting an arbitrary permutation into two arbitrary permutations would give no comparable saving just from having two steps.

Now enlarge the description. Instead of keeping just the input, introduce a register value for every stage and require each adjacent pair to satisfy its step rule. There are far more tuples in the surrounding product, but just one legal trace per input. Given a purported trace and a final discrepancy we can check each transition separately, without constructing a table of the whole permutation. That checks consistency with the specified steps, not whether the specification was right. If no trace was kept, charge for reconstructing it.

A closer example to backpropagation is forward-mode differentiation. For a differentiable scalar step `y = g(x)`, run a larger step on a pair: `(x, v) ↦ (g(x), g′(x)v)`. The first component still performs the old computation. Starting with `v = 1`, the second component ends with the derivative of the composite. The extra quantity is not a new free parameter of the original system. Each step now answers a richer question using a local derivative rule. This is a lift of the computation, not a claim that forward mode has reverse mode's cost for many inputs.

So far there is no reason to require fewer states per part. Nor is enlargement itself a decomposition: carrying an unchanged copy of the input beside the result may help answer a question about the past without explaining any step. A promising criterion for a *useful* decomposition is that some local question can be settled and its answer reused without solving the whole problem at that step. Does a nontrivial decomposition require structural progress of some kind even when it saves no work? Keep that open.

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

Next consider changes that preserve behavior but alter repairability, such as transferring a check from a prompt to code. For source discovery, look at prompt tuning, prefix tuning and low-rank adapters: the position of a prompt and the method of updating a weight need not discriminate the same parts. Causal abstraction and invariance under intervention are other leads. These suggestions are unverified, not ingest requests.
