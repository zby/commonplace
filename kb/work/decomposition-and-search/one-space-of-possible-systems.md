# One space of possible systems, many decompositions

The operator asks whether the [different learning operations](./which-decomposition-does-a-learner-use.md) can be understood on one space. Take a system made of an LLM, prompts and perhaps code. **Describing the LLM in terms of its weights is already a choice of decomposition.** We need not grant weights the status of the original coordinates and then ask where the prompts fit among them.

## First choose what counts as the same system

Let `X` contain the possible implementations under consideration. A point `x` specifies enough to run one system under the stated conditions. Keep the task, external environment and evaluation protocol fixed for a comparison, or name how they vary. Do not equate implementations merely because they give the same answers today. Two implementations of the same behavior can admit different repairs tomorrow.

For the examples below, keep distinct artifact configurations distinct, even if they differ only by a permutation of hidden units. If a relabeling preserves both behavior and the available moves and their costs, we can ask a coarser question that ignores it. Preserving outputs alone is not enough for that step.

One description of `x` is a model, prompts, executable code, retained knowledge and a rule for arranging calls. That list is neither compulsory nor a free product: a prompt might be embedded in the code, a routing decision in the prompt. Another description follows who proposes, tests, accepts and retains a change. The same script might carry out two of those operations. One operation might depend on both model and script.

### Opening the model

At the level of the workflow, a call to a model can be an [atom](../../theory/definitions/system-decomposition.md). We take its response distribution as given. Open that atom. For a fixed architecture, parameter layout and execution conventions, a compatible tuple of weight values specifies a model. The forward computation tells us how those values combine to determine the output distribution. A list of numbers stripped of that interpretation does not. Across architectures even the number and meaning of the coordinates can change. One space need not mean one rectangular array.

This gives two different ways to open the *same* call. We can expose the adjustable parameters, or expose the intermediate operations through which a result depends on them. A shared parameter is one choice but can enter the computation repeatedly. Backpropagation uses the latter decomposition to accumulate contributions to a derivative with respect to the former. It does not require each operation to own a disjoint group of weights.

Holding `W(x) = W₀` fixed within that architecture restricts the comparison to a subset of `X`. The [fixed-weight research programme](../../articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md) asks what improvements remain possible there. Freezing the weights need not prevent reasoning about their effects. Conversely, describing a hosted model in terms of weights does not give the surrounding agent access to read or change them.

## What lives on the space?

- A variable `p: U → V` has a domain `U` within `X`. Weight 733 of a specified layer can be present but inaccessible to a learner. In another architecture that layer might not exist at all. Distinguish an unknown value from an inapplicable question.

- Given task `t`, `B_t(x)` can denote a distribution over executions. For a specified run with all external choices fixed, intermediate results can also be viewed as functions of `x`. The computational graph adds the local rules relating these functions. For stochastic calls, separate marginal distributions need not determine how results vary together.
- Each learner has its own moves and costs on the same points. A trainer may change weights a hosted-model customer can only replace as a unit. A proposal may depend on several parents, a history or random choices. A move available at one point may be unavailable at another.
- A history is a path or branching record *over* `X`. Two histories can end with identical deployed artifacts but leave the investigators with different knowledge. When studying the learner too, include its retained state in the full system. Projecting back to the deployed artifacts hides that difference. If the deployed learner itself consults the retained criticism, a comparison of the full learners must count that difference. [Git, traces and ADRs](../../theory/git-history-agent-traces-and-adrs-divide-work-differently.md) preserve different evidence, not the whole path.

One common domain of candidates is compatible with many spaces of values, behaviors and paths. It lets us ask which trajectories reach the same implementation or preserve the same property. It does not by itself tell us how to compute an activation, derive a conflict or select a repair.

## A comparison that crosses the model boundary

Suppose a reviewer proposes handbook rules. A script appends every proposal it receives. The designer wants bad rules stopped. Consider training the model to stop proposing bad rules, prompting it to withhold doubtful proposals, or allowing a script to reject a proposed rule after replay. These are candidate changes in the same `X`. On a familiar set of tasks they might produce identical handbooks.

Now hold a particular bad proposal fixed at the handoff. Which change can still prevent its admission? The first two altered what reached the handoff. Under the stipulated append rule neither changed what happens once the proposal arrives. The third can stop this proposal if the replay exposes its defect. This does not show that downstream filtering produces better handbooks. It distinguishes effects of interventions that final outputs alone may not separate.

The useful decomposition here cuts across the model–prompt–code distinction: generation versus admission. Now replace the script's admission decision with a second call to the **same model**, using a separate prompt. Compare two changes both intended to improve proposals. Inject the same candidate into the admission call, holding its entire context, runtime and sampling policy fixed.

- An edit confined to the proposer prompt has no route to change the admission distribution under these assumptions. If the call sees the earlier conversation, the assumption needs checking.
- Fine-tuning the shared weights on proposer examples changes a dependency of both calls. The old admission distribution might survive, but the separation into calls no longer warrants assuming it. A useful diagnosis need not predict spillover to tell us which change requires a new check.
- If the model directly edits the handbook, there may be no independent handoff at which to inject a proposal. Adding one to the test harness may change the very mechanism at issue.

The workflow decomposition tells us where to ask the question. The parameter decomposition tells us why two interventions on the same apparent role differ. Neither alone settles what to retest. This is a thought experiment, not a reported comparison.

## Must the parts be smaller?

The operator asks whether a part must be smaller than the whole, and whether embedding the system in a larger one could help us answer a question. Smaller in number of possible states, description length, number of independently adjustable quantities, or difficulty of one inference? These can come apart.

Take a long computation on an n-bit register made of reversible steps, each flipping one bit conditional on two others. At every stage the register has as many possible states as the input. Indeed each intermediate state determines the *entire* input if we know the preceding steps. None of these variables partitions inputs more coarsely. Yet each step has a short rule and touches only three bits. Here we decompose the **transformation**, not the information carried by the state. Splitting an arbitrary permutation into two arbitrary permutations would give no comparable saving just from having two steps.

Now enlarge the description. Instead of keeping just the input, introduce a register value for every stage and require each adjacent pair to satisfy its step rule. There are far more tuples in the surrounding product, but just one legal trace per input. Given a purported trace and a final discrepancy we can check each transition separately, without constructing a table of the whole permutation. That checks consistency with the specified steps, not whether the specification was right. If no trace was kept, charge for reconstructing it.

A closer example to backpropagation is forward-mode differentiation. For a differentiable scalar step `y = g(x)`, run a larger step on a pair: `(x, v) ↦ (g(x), g′(x)v)`. The first component still performs the old computation. Starting with `v = 1`, the second component ends with the derivative of the composite. The extra quantity is not a new free parameter of the original system. Each step now answers a richer question using a local derivative rule. This is a lift of the computation, not a claim that forward mode has reverse mode's cost for many inputs.

So far there is no reason to require fewer states per part. Nor is enlargement itself a decomposition: carrying an unchanged copy of the input beside the result may help answer a question about the past without explaining any step. A promising criterion for a *useful* decomposition is that some local question can be settled and its answer reused without solving the whole problem at that step. Does a nontrivial decomposition require structural progress of some kind even when it saves no work? Keep that open.

## Where does the conjecture go beyond notation?

A list of variables and true relations can encode a lookup table. What makes it a useful decomposition for improvement? Try requiring the investigator to say which local account remains reusable when another part changes. For example, the append rule predicts admission under any new proposer that uses the same handoff and cannot write elsewhere. If the proposer can now write directly to the handbook, recheck the boundary before reusing the argument.

For reflection the knowledge describing dependencies can itself be part of `x`. Adding the account changes the learner, but does it change which intervention the learner can find or reject on a later problem? Compare a learner given a successful patch with one also given the dependency it exploited. Charge for discovering, transporting, checking and revising the account. The proposed advantage is a reduction in the work of finding subsequent improvements, not a consequence of writing all variables over one space.

## Advice and leads

Neon and Fable 5.2 independently read the same initial draft. Both emphasized that a common set of points alone explains little. Neon's overlapping local descriptions need no assumption of invertible coordinate charts. Fable's shared-model example turns a proposed separation of roles into a test of dependence. Keep distinct the reusable local derivative *rule* and the numerical gradient at one point. Neither model reviewed the later question about size.

Next consider changes that preserve behavior but alter repairability, such as transferring a check from a prompt to code. For source discovery, look at prompt tuning, prefix tuning and low-rank adapters: the position of a prompt and the method of updating a weight need not discriminate the same parts. Causal abstraction and invariance under intervention are other leads. These suggestions are unverified, not ingest requests.