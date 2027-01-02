---
type: types/note.md
description: "Separates the sample-efficiency payoff of pooling cases from its causal warrant, contrasts explicit rule omission outside weights with dependency-dropping inside LLM weights, and asks whether weights need more internal structure."
tags: [learning-theory, continual-learning]
---

# Which distinctions can a learner drop?

A learner can use one observation to update several predictions when it has reason to treat the cases alike. Dropping an irrelevant distinction saves observations; dropping a relevant one hides a real effect.

## Stakes

This question bears on Commonplace along two paths:

- **Competition with learning outside weights.** Commonplace adapts outside model weights through [a generate-and-test learning loop](../generate-and-test-learning-requires-search-evaluation-and-retention.md), where candidate changes to retained artifacts are proposed, evaluated, and can be rejected. Those artifacts express [addressable theories](../definitions/addressable-theory.md): rules and claims whose parts and scope conditions can be inspected and revised separately. In prose or code, a rule drops an irrelevant distinction by omitting that condition. Because [the readable-artifact loop has a bounded validation radius](../readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) only where [change is sparse in a matching decomposition](../localized-retention-pays-where-change-is-sparse-in-a-matching.md), direct weight updates remain a live competitor. If weight training learned to drop unnecessary dependencies from few examples and revise one rule without off-target regressions, the regime where [revising a retained theory takes fewer observations than reconstructing it](../revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) would shrink.
- **Dependence on the base LLM.** Even with fixed weights, an autonomous loop still relies on its base model where [a fixed-weight generate-and-test learning loop needs base-model interpretation, diagnosis, and trade-off judgment](../base-llm-competences-for-autonomous-generate-and-test-learning.md). Because [LLM context is composed without scoping](../llm-context-is-composed-without-scoping.md), pretrained computations that stay sensitive to irrelevant surface features pass that sensitivity into candidate edits and review judgments unless outer checks catch it.

This query narrows as experiments clarify how weight-encoded computations drop dependencies and whether doing so from few examples requires architectural constraints beyond a loss penalty.

## Current answer

### When two cases can share an estimate

Imagine a lamp and two switches. One learner estimates four probabilities that the lamp will light, one for each switch configuration. Another estimates two, one for each position of the left switch. When the lamp lights with both switches up, the first learner updates that configuration alone. The second updates the estimate it also uses for *left up, right down*. If the right switch has no effect, the second learner need not learn the same fact twice. If the right switch matters, pooling hides its effect.

When both switches have always moved together, passive observations cannot separate them because [an experiment identifies only the contrast it actually runs](../an-experiment-identifies-only-the-contrast-it-actually-runs.md). Either switch alone fits the observations equally well, so preferring fewer dependencies cannot choose between them. Instead, [competing causal theories can guide distinguishing experiments](../competing-causal-theories-can-guide-distinguishing-experiments.md): hold the left switch fixed and vary the right. Repeated trials can favor pooling across the right switch without proving that its effect is identically zero.

Dropping a distinction from a rule need not erase it from memory. Because [learning inside a fixed decomposition inherits its mistakes](../learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) once a needed input distinction is discarded altogether, a learner can pool estimates—or [abstract an experience into a bounded lesson](../abstract-an-experience-only-when-you-can-state-the-boundary.md)—while [retaining episode evidence so the distilled rule stays open to re-examination](../retaining-episode-evidence-keeps-a-distilled-rule-open-to.md). Keeping both switch settings in the record lets the learner reconsider which observations to pool.

### Why weight penalties miss task-level dependencies

In `distributed-parametric` [representational form](../definitions/representational-form.md), parameters combine without a stated unit for the distinction under review. An LLM could encode one rule about the left switch in its weights and reuse it across both positions of the right switch. Call that computation a *sub-model*; it need not occupy an isolated group of weights. The model could instead compute the two predictions separately and happen to give the same answer. Matching outputs on fixed inputs do not distinguish these accounts.

Because [comparing explanation lengths requires fixing the unit vocabulary first](../comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md), a penalty on individual weights charges parameter coordinates rather than task-variable dependencies. It does not directly charge a learned computation for consulting the right switch.

## Unsettled

- **What counts as a penalizable dependency in a learned computation?** Training might need fewer observations if its objective penalized unnecessary dependencies inside reused sub-models. Writing that objective requires saying what counts as a dependency in the learned computation rather than in our description of its answers. Even across multiple training environments, rich nonlinear learners can satisfy simple invariance penalties on training data while still relying on spurious features outside it, as noted where [causal and proof obligations assess explanatory-reach](../formal-systems-assess-explanatory-reach-through-causal-and-proof.md).
- **How can tests separate a dropped dependency from shared-feature updates?** One behavioral test tracks how predictions *change*: after an update on *both switches up*, does the revision carry over to *left up, right down* without a second example, while leaving lamps where the right switch matters unpooled? In shared weights, however, a gradient step shifts predictions on any input with overlapping internal features, causing transfer or interference even when the forward pass still consults the right switch. Conversely, while [probe decodability does not establish a causal part in weights](../probe-decodability-does-not-establish-a-causal-part-in-weights.md), swapping internal activations across right-switch settings can test whether a forward state ignores the right switch on tested inputs—yet leaves open how subsequent weight updates behave. What test connects forward-pass invariance to training sample efficiency?
- **Does efficient dependency dropping require more internal structure inside LLMs?** If loss penalties over dense weights cannot directly target unnecessary input dependencies, fast causal pooling inside a model may require stronger architectural structure—such as bottlenecked interfaces or routed sub-computations that restrict which variables a computation can read—rather than a different training loss alone. Existing KB notes bound that move from two sides: declared symbolic or algebraic bottlenecks enforce exact independence only at the interface while leaving upstream learned encoders to be verified, and fixing the wrong partition before learning locks in its omissions. How much relevant structure current LLM architectures already supply, and whether stronger internal constraints are needed, remains open pending closer architectural study.

The learning question was prompted by Khai Loong Aw’s [*What Would You Encode in a 1 GB Genome?*](https://x.com/Khai_Loong_Aw/status/2131090781473841633). The sub-model hypothesis is not a finding of that post.

---

Relevant Notes:

- [Generate-and-test learning requires search, evaluation, and operative retention](../generate-and-test-learning-requires-search-evaluation-and-retention.md) — grounds: reject-capable proposal and evaluation loop that Commonplace runs over external artifacts rather than direct weight steps
- [Addressable theory](../definitions/addressable-theory.md) — defined-in: theory whose assumptions and scope conditions can be inspected and revised individually
- [Representational form](../definitions/representational-form.md) — defined-in: distinguishes consumer paths with explicit rule units from distributed-parametric combinations
- [When do we need decomposability?](./when-do-we-need-decomposability.md) — contrasts: asks when bounded agents and inspectors need block-and-interface partitions rather than dense learned approximations
- [Will stronger models dissolve off-weights improvements?](./will-stronger-models-dissolve-off-weights-improvements.md) — contrasts: connects weight-side dependency dropping to the broader standing question on whether stronger models dissolve off-weights advantages
