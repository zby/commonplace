# Mathematical relationships between learning processes

These are worked investigations of exact cases. Read them independently. They need not all use the same mathematics. A comparison can succeed by finding the precise point where an analogy fails.

| Comparison | What carries across? | Where does it stop? |
|---|---|---|
| [Mutation, crossover and a gradient](./mutation-and-the-multilinear-extension.md) | The gradient of the multilinear extension at a vertex gives every one-bit gain exactly. | Simultaneous changes introduce interactions. Changing coordinates can change which candidates get sampled together. |
| [Dependency tracing and backpropagation](./shared-parameters-and-paths.md) | Both combine contributions along paths in a computation, including paths from a shared parameter. | A possible influence, a local direction and a feasible repair are different conclusions. |
| [Local comparison and optimization](./direction-without-a-global-score.md) | A change can have a preferred direction without a global score. Some local scores even construct the next move. | Fitting a score to past transitions need neither reproduce open comparisons nor tell us what to try next. |
| [Paired mutations and gradient ascent](./mutations-and-gradient-steps-through-one-binding.md) | The same matrix governs mutation covariance and the gradient step through a linear binding. | For quadratic scores, weighting directions by measured margins recovers the step in expectation. Keeping only winners can change even the direction. |
| [Forgetting implementation details](./when-can-we-forget-the-implementation.md) | A substitution test tells us when we can predict the next recorded outcome from descriptions alone. | Descriptions sufficient for every single flip can fail for crossover. A relation between parents can supply the missing information. |
| [Safe recombination](./when-is-recombination-safe.md) | For fixed positions and acceptable systems there is a unique finest partition into freely exchangeable blocks. | A different encoding changes what is exchanged. Pairwise compatibility can miss the whole constraint. |
| [Repair on either side of an interface](./which-side-of-an-interface-can-repair-a-failure.md) | Working backward gives different tests for upstream, downstream and joint repair. Joint repair with binary verdicts becomes a Boolean constraint problem. | Two successful repairs can undo each other. |

## What the examples share

Every example assumes exact component rules and proves what exists, not what it costs. Much of the mathematics is classical. The [workshop](../README.md#next-measure-the-costs-for-a-store-of-prompts) treats the examples as a baseline for the case where rules hold only approximately.

Two ideas recur. The framework draft that first stated them was deleted on 16 December 2026 because no example used its notation.

**The same system admits several descriptions.** A handbook editor calls the same language model twice, first to propose a rule and then to judge it. A trainer can change the weights. A prompt author can edit the first instruction. A programmer can replace the second call with a test. They start with the same system. Which changes could improve proposals while preserving how a given proposal is judged?

Let `X` be the implementations under comparison. Fix the system boundary, what counts as an identical implementation and the external conditions before comparing learners. Here the deployed artifacts, their arrangement and their retained state identify a point `x`. One shared model and two separately stored copies are different points even if they initially return identical answers. A history leading to `x` is not a component of `x` merely because it produced it.

A common space lets us refer to the same candidate across comparisons. It supplies no preferred coordinates, distance or ranking. One space of systems does not require tasks, settings, populations and histories to be points of that space too.

**Describing an LLM through its weights already presupposes a decomposition.** At the workflow level we can take the behavior of a model call as given. Opening it exposes operations, their parameters and how their results combine. Only with an architecture, layout and execution conventions does a tuple of weight values specify a model. Weight space is not the original space into which we must somehow fit prompts and programs.

**One setting can supply several uses.** A setting can be a weight, a prompt, a program fragment or a choice of connections. In the handbook, one weight tuple supplies both calls. Duplicating the model need not change the path by which a proposal reaches review. It changes which values can be adjusted separately. Runtime coupling is a separate matter: it says what each component receives from the others as they execute.

**What counts as progress.** Try to carry a result from one method to another. Specify which object corresponds to which, what the correspondence preserves and where it first breaks. If a redescription hides the work of finding a solution in the choice of coordinates or objective, identify that cost. An equivalent mathematical description is not evidence that the learner implements the corresponding algorithm.

## Follow the two questions further

1. [Derive exchangeable blocks from conflicts](./derive-exchangeable-blocks-from-conflicts.md). Minimal failure reasons force positions together. Complete component guarantees certify where we may split. When these answers meet, the finest partition is known. A reason excluding just one candidate can settle the whole partition.
2. [Remember enough to choose or to continue](./remember-enough-to-choose-or-to-continue.md). The same pipeline needs exponentially many distinguishable states for prediction under named repairs but only a count for uniform random repair. Choosing an acceptable action need not give a unique coarsest grouping at all.
3. [What is a Gödel machine choosing?](./what-is-a-goedel-machine-choosing.md) Compare proof of a switch, admission to an archive, lineage expansion and editor replacement. One retained fallback can reverse which lineage is worth expanding, even with exact information about both lineages.

## How can a change become easier to discover or carry out?

- [When does a behavior-preserving edit help learning?](./when-does-a-neutral-edit-help.md) Extracting a shared handbook rule and changing the factors of a linear map both preserve present behavior. One can change edit costs; the other can let gradient descent start. Neither automatically justifies paying for the change now.
- [What must an interface preserve for questions asked later?](./derive-an-interface-from-future-questions.md) The set of future questions determines a smallest one-way message alphabet. Move the question upstream and the bound can collapse. Allow some questions to be inapplicable and the smallest design need no longer be unique.
- [What can travel backward from a failed requirement?](./working-backward-to-a-repair.md) An already passing case forces the first move in a repair. In differentiable models, a gradient encodes a joint constraint on possible moves. The number of independent future questions determines how much of a linearized computation must be retained.

## Two questions that connect the examples

**Which distinctions can a learner afford to forget?** The same substitution test decides whether a verifier can recover the right verdict from a message and whether a learner can predict a mutation's recorded outcome from a description. In one case the required output is a verdict; in the other it can be a probability distribution. Even when a learner can compare two trials, forgetting the size of the difference can change its update.

**Can we derive a useful division into parts from what we want to preserve?** The safe partition runs the usual analysis backward. Start with all acceptable systems and derive what can travel independently between them. The lookup and verifier repairs show why a runtime boundary alone does not answer this question.

## Open comparisons

- **Exchange under a budget.** Universal safety can require keeping everything together because of a single bad combination. What division would a learner prefer if it could detect and reject that combination cheaply?
- **Changing the question after a computation.** What information from one failed run lets us work backward under revised requirements without running the system again?
- **Concept formation and changes of coordinates.** When does a newly named distinction merely separate cases, and when does it also supply a way to vary one property while preserving another?

These are leads, not assignments or a list to complete before closing the workshop. Keep the examples as intellectual products; put any later experimental records under the applicable workflow, not here.
