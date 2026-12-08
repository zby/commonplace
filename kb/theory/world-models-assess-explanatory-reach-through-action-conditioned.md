---
description: "Learned world models can assess explanatory-reach when action-conditioned predictions are tested across the interventions or shifts a commitment claims"
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [self-improving-systems, theory-builder, learning-theory, discovery]
---

# World models assess explanatory-reach through action-conditioned prediction

[Assessing explanatory-reach](./assessing-explanatory-reach-requires-form-matched-tests-of-mechanism.md) is not limited to natural-language judgment or formal symbolic proof. A learned predictive world model can assess explanatory-reach when a candidate commitment's claimed generality is represented as predicted consequences under actions, interventions, or environment shifts, and those predictions are tested against the class of changes the commitment claims to cover.

This is a distributed-parametric route. The retained artifact is not a theorem, causal graph, or natural-language explanation; it is a learned representation plus predictor. Its explanatory-reach is visible when the predictor continues to support correct anticipation or control outside the exact observations that fitted it.

LeCun's JEPA line is close to this route. Meta's [V-JEPA article](../sources/meta-v-jepa-world-model.ingest.md) frames the predictor as an early physical world model: it predicts masked video regions in an abstract representation space rather than reconstructing pixels. Meta's [V-JEPA 2 release](../sources/meta-v-jepa-2-world-model.ingest.md) makes this assessment shape more explicit: after action-conditioned training, the predictor can imagine consequences of candidate robot actions, score them against a goal, and replan in new environments. The separate [publication abstract](../sources/meta-v-jepa-2-publication.ingest.md) supports the reported action-conditioned post-training and zero-shot deployment conditions, but not those planner details.

That is not the same as [formal symbolic systems assessing explanatory-reach through causal and proof obligations](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md). A formal symbolic route checks consequences inside an explicit causal model, theorem, invariant, or proof obligation. A learned world-model route probes a latent predictor by asking whether its action-conditioned rollouts keep working under specified interventions or shifts.

The [formalization boundary](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md) reappears here in a different [representational form](./definitions/representational-form.md): a world model can assess explanatory-reach only as far as its learned state, action conditioning, training distribution, and evaluation regime cover the intended claim. A model that predicts familiar videos, or succeeds on one robot setting, has not thereby assessed explanatory-reach for arbitrary physical reasoning. The explanatory-reach enters through the counterfactual test surface: what happens when the agent considers an action, shift, or unseen setting the commitment says should still be covered?

So world models belong beside causal/proof obligations, not inside them. If a system's commitment is stored in natural-language form, semantic judgment is still needed. If it is stored as a symbolic causal or proof artifact, formal machinery can carry the assessment. If it is stored as a learned predictive artifact, action-conditioned prediction and shift testing can carry part of the assessment.

## Reach can be assessed, but nothing can be localized

A learned world model and a retained theory are both model-based learning: an internal model stands between evidence and behavior change. Since the predictor can assess explanatory-reach, that capability does not separate them. What separates them is the localization axis of [representational form](./definitions/representational-form.md). A failed rollout says the predictor is wrong somewhere, not which commitment is wrong, and the only repair is more fitting. An [addressable theory](./definitions/addressable-theory.md) instead makes a part available for separate inspection and revision. The choice between retaining such a theory and training a predictor is therefore not a choice about who can judge reach. It is a choice about whether a later correction can revise one commitment while preserving the text of the others. Their consequences may still change when the revised commitment participates in their interpretation or derivation. That selective-revision possibility is the bet the [sample-efficiency conjecture](./revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) makes. An inspectable causal model or simulator program is both a world model and a theory, and sits on the localized side.

---

Relevant Notes:

- [Assessing explanatory-reach requires form-matched tests of mechanism](./assessing-explanatory-reach-requires-form-matched-tests-of-mechanism.md) — grounds: the representational-form dispatch to which this note supplies the distributed-parametric route
- [Representational form](./definitions/representational-form.md) — grounds: the natural-language/symbolic/distributed-parametric split that decides which assessment route is available
- [Causal and proof obligations are two formal routes to assessing explanatory-reach](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md) — contrasts: symbolic route through explicit causal/proof obligations rather than learned latent prediction
- [Addressable theory](./definitions/addressable-theory.md) — contrasts: the model-based case whose object has parts available for separate inspection and revision; a non-addressable world model has none
- [Under structured shifts, revising a theory should take fewer observations than reconstructing it](./revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) — extends: stakes the measurable payoff of reusable structure surviving a shift
- [Selecting theories by explanatory-reach should beat source fit under structured shifts](./selecting-theories-by-explanatory-reach-should-beat-source-fit.md) — extends: states the controlled selector test for whether assessing explanatory-reach chooses better-transferring candidates
- [Meta V-JEPA world-model framing](../sources/meta-v-jepa-world-model.ingest.md) — evidenced-by: LeCun/JEPA framing of latent predictive world models while planning remains future work
- [Meta V-JEPA 2 world model release](../sources/meta-v-jepa-2-world-model.ingest.md) — evidenced-by: action-conditioned prediction used for planning and control
- [Meta V-JEPA 2 publication abstract](../sources/meta-v-jepa-2-publication.ingest.md) — evidenced-by: reported action-conditioned post-training and zero-shot deployment conditions
- [Why AI systems don't learn and what to do about it](../sources/why-ai-systems-dont-learn-and-what-to-do-about-it.ingest.md) — evidenced-by: proposes observation learning and action learning as interacting subsystems, with meta-control deciding when and how the interactions occur; it does not ground this note's explanatory-reach assessment claim
