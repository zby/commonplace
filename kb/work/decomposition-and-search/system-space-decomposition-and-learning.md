# System space, decomposition and learning

**Which mathematical relationships hold between particular learning processes, and what do they owe to the decompositions those processes exploit?**

Use a common language where it helps us state a relationship precisely. Do not expect a unified theory of learning. A correspondence between two operations, a counterexample to a proposed equivalence or a distinction needed to describe a third method can stand on its own. We need not explain differences in learning efficiency before we can describe the methods.

This draft holds the learner's capabilities fixed and treats it as external to the system it changes. The [worked examples](./examples/README.md) develop the comparisons separately. They are mathematical constructions, not observations of learning performance or claims of novelty.

## Start with the same system

A handbook editor calls the same language model twice, first to propose a rule and then to judge it. A trainer can change the weights. A prompt author can edit the first instruction. A programmer can replace the second call with a test. They start with the same system. Which changes could improve proposals while preserving how a given proposal is judged?

Let `X` be the implementations under comparison. Fix the system boundary, what counts as an identical implementation and the external conditions before comparing learners. Here the deployed artifacts, their arrangement and their retained state identify a point `x`. One shared model and two separately stored copies are different points even if they initially return identical answers. A history leading to `x` is not a component of `x` merely because it produced it.

A common space lets us refer to the same candidate across comparisons. It supplies no preferred coordinates, distance or ranking. One space of systems does not require tasks, settings, populations and histories to be points of that space too.

## Connect settings to behavior

A [system decomposition](../../theory/definitions/system-decomposition.md) describes the present system by component rules and their coupling. A **parameterization** `P: Θ → X` specifies implementations by admissible settings. It need cover only a family of systems. A setting can be a weight, a prompt, a program fragment or a choice of connections.

**Describing an LLM through its weights already presupposes a decomposition.** At the workflow level we can take the behavior of a model call as given. Opening it exposes operations, their parameters and how their results combine. Only with an architecture, layout and execution conventions does a tuple of weight values specify a model. Weight space is not the original space into which we must somehow fit prompts and programs.

To relate the two descriptions, fix a family with the same arrangement of component calls. Let `U` describe the settings used at each component. The **binding** `τ: Θ → U` says which values reach which components. A single adjustable parameter can supply several values. Separately, runtime coupling says what each component receives from the others as they execute.

For a property `q` that this account determines, write

```text
                  P
settings Θ ─────────────► systems X
    │                         │
  τ │                         │ q
    ▼                         ▼
local settings U ───────► property values
                  H
```

The claim to check is `q(P(θ)) = H(τ(θ))`. Here `H` derives the property from the component rules and their runtime coupling under specified conditions. It might give a distribution. Different questions can require different conditions: judging a supplied proposal is not the same as observing decisions on whatever the generator produces. If the component description omits something that changes the answer, this factorization fails. Merely putting a lookup table of answers in `H` would supply no decomposition.

In the handbook, one weight tuple supplies two calls: `τ(W,p,r) = (W,p,W,r)`. Duplicating the model need not change the path by which a proposal reaches review. It changes which values can be adjusted separately. The [shared-model example](./examples/shared-parameters-and-paths.md) uses this distinction twice: to trace possible interference and to calculate a derivative. Changing the runtime arrangement itself may require a new diagram for another family in `X`.

## Connect alternatives to available changes

Let `M_L` record the single-step transitions an external learner `L` can make under the stated conditions. If edits are defined on settings, an allowed edit `θ → θ′` induces `P(θ) → P(θ′)`, subject to deployment restrictions. Conversely, specifying two valid endpoints does not supply an operation for moving between them.

For a property to be preserved, ask whether the move stays within a set of systems sharing the same `q`. One sufficient condition is that `H` needs only some of the local settings and the edit leaves those unchanged. A different possibility is a coordinated edit that changes several relevant values while preserving their relation. The [format migration](./examples/mutation-and-the-multilinear-extension.md) does the latter. If preservation is required throughout a transition, the entire path must qualify, not just its endpoints.

A move graph forgets how candidates are produced. For mutation, the probability of each edit may matter. Recombination needs the other parents and a correspondence between parts. Selecting among a population needs the alternatives and evidence available to the decision maker. A gradient update requires a differentiable objective in its chosen parameters and a rule for turning derivatives into a step. Keep that extra structure where it does work rather than requiring it of every method.

## Direction without a universal score

Distinguish a property we can observe, a reason to prefer a change and a way to construct one. A [local comparison](../../theory/selection-based-learning-needs-only-a-local-comparison.md) can favor one reached alternative over another without assigning every system a value. Even a decisive comparison does not tell us how to originate a candidate worth comparing. A diagnosis may suggest a family of repairs without ordering its members.

Where there is a differentiable loss, its differential assigns a signed first-order change to each direction. With a Euclidean step bound the negative gradient gives a direction of steepest first-order decrease when the gradient is nonzero. Backpropagation computes derivatives; the optimizer chooses a step. The [local comparison example](./examples/direction-without-a-global-score.md) asks what survives when we have only judgments about particular moves.

A bug report usually names one desired change and leaves other achievements implicit. There may be no admissible way to obtain them together. Distinguish an empty goal region, an unreachable region, an affordable path nobody has found and a trade-off nobody has settled. Failure to find a patch establishes none of these by itself.

## What counts as progress here?

Try to carry a result from one method to another. Specify which object corresponds to which, what the correspondence preserves and where it first breaks. If a redescription hides the work of finding a solution in the choice of coordinates or objective, identify that cost. An equivalent mathematical description is not evidence that the learner implements the corresponding algorithm.

The wider [workshop](./README.md) asks what understanding buys in search. Here an exact correspondence can be useful even if neither method becomes cheaper. Keep open the possibility that the next example needs different mathematics. Reflection and the separate selection terminology work are outside this draft.