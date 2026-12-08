---
description: "Judging whether claimed explanatory-reach is genuine tests whether the mechanism holds beyond local fit, via a route matched to representational form"
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [self-improving-systems, theory-builder, evaluation, learning-theory]
---

# Assessing explanatory-reach requires form-matched tests of mechanism

Judging whether a candidate commitment's claimed
[explanatory-reach](./first-principles-reasoning-selects-for-explanatory-reach-over.md)
is genuine — rather than adaptive fit presented as explanation — evaluates
whether its proposed mechanism or invariant supports the generality claimed.
Checking that a new case matches the commitment's stated condition checks only
the condition, not whether that condition names the real boundary. Empirical
success on the fitting cases, metadata checks, and reported confidence likewise
do not establish that the mechanism holds beyond them.

For example, retaining “route prompts under 500 tokens to a cheaper model”
after several successes does not establish that length explains task
difficulty, and lowering the threshold from 500 to 400 tokens after failures
adjusts the condition without testing that explanation. Assessing
explanatory-reach must distinguish the proposed mechanism from a correlation in
the fitting cases, such as by varying task complexity while holding length
fixed.

## Assessment routes follow representational form

The test that can evaluate a commitment's mechanism depends on the
[representational form](./definitions/representational-form.md) carrying the
commitment:

- **Natural-language** commitments require semantic judgment of their
  mechanism, rival accounts, scope, and observed fit, such as the
  [four-part explanatory-reach test](./first-principles-reasoning-selects-for-explanatory-reach-over.md).
- **Symbolic** commitments can be assessed through intervention, invariance, or
  proof obligations once the relevant causal structure or domain has been
  formalized, since
  [causal and proof obligations are two formal routes to assessing explanatory-reach](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md).
- **Distributed-parametric** commitments can be assessed through
  action-conditioned predictions tested over the interventions or shifts the
  commitment claims to cover, as when
  [world models assess explanatory-reach through action-conditioned prediction](./world-models-assess-explanatory-reach-through-action-conditioned.md).

Mixed artifacts may compose these routes, but an assessment in one form does
not automatically warrant the others. Proof warrants only its axiomatized
domain; causal inference warrants generalizations only under its identification
or discovery assumptions; and predictive rollouts warrant only the tested
intervention or shift class. Carrying causal vocabulary, a proof engine, or a
learned world model does not assess explanatory-reach unless the evaluation
process exercises the corresponding causal, proof, intervention, or shift test.

## Scope representation and edit authority do not supply assessment

Judging a commitment's scope is separate from both structural reflection and
write authority. A [reflective system](./definitions/reflective-system.md) uses
a causally connected representation of selected aspects of itself. If those
aspects include a rule’s stated scope, the system can consult that scope
without being able to change it. Conversely, an evaluator can judge whether a
rule’s scope is warranted without having permission to edit the rule, and a
system that can rewrite the scope need not be able to judge whether the rule’s
mechanism supports the new boundary.

## Scope

- The causal, proof, and predictive-world-model routes rely on established
  external machinery; this note groups them by the role they play when an
  improvement pathway evaluates a candidate commitment's generality.
- Observational causal discovery is not assumption-free; its warrant remains
  conditional on its discovery assumptions.
- The natural-language route names an observed capability rather than an
  explained mechanism: human and LLM-mediated evaluators appear able to judge
  prose generalizations with some reliability, and this note does not supply a
  theory of how semantic judgment does so.

## Open Questions

- What mechanism lets LLM-mediated evaluators judge the explanatory-reach of
  natural-language claims before formalization, and where does that judgment
  predictably fail?

---

Relevant Notes:

- [Reflective system](./definitions/reflective-system.md) — contrasts: using a representation of a rule’s scope does not entail being able to revise it or judge whether it is warranted
- [Representational form](./definitions/representational-form.md) — grounds: the form carrying the commitment determines which assessment route is available
- [Causal and proof obligations are two formal routes to assessing explanatory-reach](./formal-systems-assess-explanatory-reach-through-causal-and-proof.md) — extends: develops the symbolic causal and proof routes and their formalization boundary
- [World models assess explanatory-reach through action-conditioned prediction](./world-models-assess-explanatory-reach-through-action-conditioned.md) — extends: develops the distributed-parametric route and its shift boundary
- [First-principles reasoning selects for explanatory-reach over adaptive fit](./first-principles-reasoning-selects-for-explanatory-reach-over.md) — grounds: supplies the four-part negative test for natural-language commitments
- [Abstract an experience into a lesson only when you can state where the lesson stops](./abstract-an-experience-only-when-you-can-state-the-boundary.md) — grounds: identifies boundary selection as judgment rather than mechanical derivation
- [Retained theories may improve sample efficiency under structured shifts](./retained-theories-may-improve-sample-efficiency.md) — extends: separates the reuse benefit of a supplied useful theory from the selector conjecture that evaluating explanatory-reach can find such theories efficiently
