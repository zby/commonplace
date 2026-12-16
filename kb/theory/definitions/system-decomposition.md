---
description: "System composition specifies component rules and coupling. System decomposition uses such an arrangement to describe a given whole; the fit needs evidence."
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# System decomposition

A **system composition** is an arrangement of components specified by their rules of behavior and their **coupling**: what each takes from the others and how that is determined. State the conditions under which the rules apply, including any external inputs. A **system decomposition** describes a given whole in terms of such an arrangement.

A designer can specify a system composition before building anything. Suppose a generator sends each proposed update to a checker and the installer writes only updates the checker approves. As a decomposition of the running system, this design remains unverified until we establish how proposals reach storage. A second write path could bypass the checker.

An **atom** is a component whose rule the account takes as given. The whole can be one atom with no internal coupling described. One level of components suffices. A decomposition is **recursive** when it describes a component in turn by its own parts, rules and coupling.

Consider a pipeline of sorting stages. Each stage returns a permutation of its input. The pipeline passes each output unchanged to the next stage. No record can disappear. Even exact permutation guarantees leave open whether records with equal keys keep their order.

Knowing that a given pipeline always preserves the records does not establish this decomposition. One stage might set a record aside in a separate buffer and another restore it. Or the pipeline might skip a stage entirely. Check both the data paths and each stage’s guarantee on the inputs it can receive.

The inspector can use each stage’s guarantee without retracing its proof. Opening one sorter to establish its guarantee from the rules for splitting and merging records makes the analysis recursive. Using the guarantee in the pipeline does not.

## Coupling

The term *coupling* here comes from [Ashby’s account of machines (§§4/6–4/10, 4/14)](../../sources/ashby-introduction-to-cybernetics-1956.ingest.md). Knowing each machine’s behavior does not determine the behavior of the whole. To preserve the machines’ own rules, Ashby connects them through their given inputs and outputs. In his example the machines change in step. The coupling sets an input parameter of one machine as a function of the other machine’s variables. Here *parameter* means an input, not a trainable weight.

Coupling can run both ways. Suppose two registers each copy their input on every tick. Connect each register’s output to the other’s input. The registers now exchange values on each tick. This is feedback. Ashby calls a whole *reducible* when its parts are functionally independent. A system decomposition requires no such independence.

Commonplace extends the idea to pipelines and arguments. Neither requires a shared clock. In a proof, each step takes premises from assumptions or earlier conclusions. The coupling says which steps supply which premises to others. Listing the lemmas alone leaves that question open.

## Grade

Grade a decomposition against the whole it describes. The same account can be exact for a specified abstract machine but unverified for its implementation. Two grades are available once evidence establishes how well the component rules and coupling fit that target:

- **Exact.** The component rules and coupling hold throughout the stated domain under the stated semantics. They describe what the mechanism executes or are proved to cover its behavior. Agreement on sampled inputs is not enough.
- **Idealized.** The component rules or coupling approximate the target. The effects of exceptions are bounded.

Until evidence establishes one of these grades, a proposed decomposition—such as routines recovered by a decompiler or features inferred from weights—is unverified.

To earn the idealized grade, a decomposition must pass [idealization assessment](../domain-pricing-routes-an-exception-to-idealization-assessment.md): a stated use, an account of the omitted mechanisms, a bound on the consequences of those omissions when the parts work together, and rules that still explain most of the behavior. Because the same bound can be acceptable for one use and too large for another, a use that tolerates no exceptions cannot rely on an idealized rule.

When a detailed exact decomposition is too costly to work with, there are two ways to simplify it: coarsen the rules while keeping them exact (losing answers on finer questions, as with the permutation guarantee on equal keys), or move to an idealized decomposition that still answers while conceding bounded exceptions ([sound abstractions withhold answers while idealizations accept bounded errors](../sound-abstractions-withhold-answers-while-idealizations-accept-errors.md)).

## Cost of inspection

The inspection budget must cover the work the inspector still needs to do: obtaining the decomposition, establishing its component rules and coupling, and deriving the answer.

Simple component rules need not make their composition cheap to reason about. A neural network’s primitive operations, weights and wiring describe its computation exactly. Following those rules for one input requires the computation of a forward pass. Without a shortcut, establishing a property across an entire class of inputs may require more such computations than the budget permits.

Assess per-step limits wherever a part’s rule must be established or several rules combined. For example, each rule may fit in view on its own while [the rules needed together](../feasibility-is-the-heaviest-forks-net-load.md) do not. Reducing the demand at the hardest step need not reduce [total effort](../pre-inspection-dependency-structure-predicts-accurate-local-reading.md): the inspector may still have to check every part. Whether an available decomposition settles a question within a given budget is the question of [decomposition-based answerability](./decomposition-based-answerability.md).

A designer can [prepare for several questions at once](../rules-can-support-questions-we-have-not-yet-thought-to-ask.md) by choosing intermediate rules that preserve distinctions those questions may share. A sorter that guarantees a permutation preserves record counts and membership. If later stages may rely on the order of ties, a stability guarantee gives them a further premise without exposing the sorting algorithm.

## Where a decomposition comes from

Parts can come from the artifact's own structure, such as named functions in source code, or be recovered or constructed—for example, routines lifted by a decompiler or features proposed by an interpretability method. Origin does not confer warrant: how the parts were found does not establish that their rules hold.

A [checked proof certificate](../an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) can also stand in for reading the whole system. One decomposition derives the result from the certificate's lemmas; another takes the certified rule as a single atom. Even a single-input rule can be exact: if a certificate proves that the system returns *y* on input *x*, its rule has the single input *x* as its entire domain. Merely observing that pair in a run, by contrast, is evidence of what happened once, not by itself a rule for what must happen on *x*.

## Exclusions

- **Runs and tests.** One observed counterexample can refute a universal claim, and a sample can establish a rate for the cases observed. Neither shows how the parts combine or what an edit would change, though instrumenting the parts can suggest candidate rules.
- **Passive probes.** [Decoding a concept from a hidden state](../probe-decodability-does-not-establish-a-causal-part-in-weights.md) shows that the information is present, not how the system uses it.
- **Modularity.** Module boundaries identify parts, not the rules that connect them. Conversely, a proof can supply a decomposition even when a system has no visible modules.

## Misuse Cases

- Confusing recursive task splitting with system decomposition. Dividing work into subtasks, however deeply, need not explain how their results combine.
- Calling a list of components a decomposition when it supplies no local rules or account of how the parts combine.
- Assuming that having an exact decomposition means it answers a particular question, or answers it affordably.
- Using this term for the verdict on what an inspector can establish within a budget; that belongs to [decomposition-based answerability](./decomposition-based-answerability.md).

---

Relevant Notes:

- [decomposition-based answerability](./decomposition-based-answerability.md) — extends: asks what the inspector can establish from the parts within budget
- [sound abstractions withhold answers while idealizations accept bounded errors](../sound-abstractions-withhold-answers-while-idealizations-accept-errors.md) — extends: why sound abstractions withhold answers while idealizations accept bounded errors
- [probe decodability does not establish a causal part in weights](../probe-decodability-does-not-establish-a-causal-part-in-weights.md) — extends: what a constructed decomposition of weights must pass
- [domain pricing routes an exception to idealization assessment but does not decide it](../domain-pricing-routes-an-exception-to-idealization-assessment.md) — grounds: the warrant an idealized decomposition needs
- [symbolic specification does not guarantee affordable inspection](../symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: explains why individually readable rules can still be costly to inspect together
- [an inspector reading less than an artifact needs non-reading warrant for the rest](../an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — grounds: checked proxies as decompositions
