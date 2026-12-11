---
description: "Definition — decomposition class says whether an inspector can derive an answer to a stated question from a decomposition within budget: exactly, within a warranted bound on exceptions, or neither."
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Decomposition class

The **decomposition class** says what an inspector can derive from a [recursive decomposition](./recursive-decomposition.md)—from the parts and how they combine—to answer a stated question about an artifact under a given consumer and budget. The class belongs to the case, not to the artifact.

## Assigning the class

First fix the case: name the artifact (or operative part), the consumer that executes or interprets it, and the question (the property asked about, its input domain, and any tolerance for exceptions—plus the input stream if the tolerance is a rate). State the budget and what the inspector already holds (source code, proofs, tools, or knowledge of the notation). A decomposition counts only if the inspector can obtain it and use it to settle the question within the stated limits. Each required step must fit its applicable limits, including steps that combine results from several parts. The inspection as a whole must also fit any limit on total effort.

- **Exact** if an exact decomposition settles the question under the stated semantics.
- **Idealized** if no exact decomposition settles it, but an idealized decomposition answers it within the stated exception tolerance (with the parts composed).
- **Opaque** if neither holds.

If an idealized answer is established but an affordable exact route has not yet been checked, note both facts and leave the final class open until that route is assessed.

Suppose a model answers *yes* to a prompt, and its decoder enforces a grammar permitting only *yes* and *no*. Running the prompt tells us which response occurred. The decoder's rule tells us which responses are possible: it settles *"can it emit maybe?"* exactly—even if the prompt is reworded, as long as the grammar stays enforced—while leaving *"which of the two will it emit?"* unanswered. The second question's class depends on what else the inspector can derive within budget.

## Scope

[Representational form](./representational-form.md) names the notation and suggests where to look for parts, but neither form nor consumer alone determines the class. Predicting what an edit will do is a question about behavior, so it belongs to the decomposition class, not to the form.

The [governing reference](./governing-reference.md) determines what counts as correct execution. Adopting a model package as that reference does not by itself change the decomposition class, because it adds no new evidence about how the model behaves. By contrast, [checking that a source listing corresponds to a binary](../symbolic-specification-does-not-guarantee-affordable-inspection.md#checked-source-for-a-stripped-binary) can make a proof about the listing applicable to the binary.

## Misuse Cases

- **Opaque does not mean unanswerable.** Running the system can still settle some questions—for instance, one observed counterexample refutes a universal claim—without deriving the answer from parts.
- **Opaque does not mean closed.** An artifact's internals can be completely open to view and still be opaque if tracing them exceeds the budget.
- **Not assessed does not mean opaque.** Opaque means the case has been assessed and no warranted decomposition answers within budget; an unexamined case or an unchecked proposal simply has no class yet.

---

Relevant Notes:

- [recursive decomposition](./recursive-decomposition.md) — defined-in: the structure and grades of the decompositions considered for a case
- [representational form](./representational-form.md) — contrasts: the notation, which suggests a usual class and does not settle it
- [governing reference](./governing-reference.md) — contrasts: what settles conformance and fault, separate from the class
- [sound abstractions withhold answers while idealizations accept bounded errors](../sound-abstractions-withhold-answers-while-idealizations-accept-errors.md) — extends: why an inconclusive exact analysis does not count toward the class
- [probe decodability does not establish a causal part in weights](../probe-decodability-does-not-establish-a-causal-part-in-weights.md) — extends: what a constructed decomposition of weights must pass before the class leaves opaque
- [addressable theory](./addressable-theory.md) — contrasts: having a unit to point at and revise, separate from predicting what the revision does
- [prompting changes failure diagnosis with the semantic reference](../prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — contrasts: the governing reference decides fault, not the decomposition class
- [symbolic specification does not guarantee affordable inspection](../symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: develops the causes of the opaque class
- [English can approximate a model-defined prompt language](../english-can-approximate-a-model-defined-prompt-language.md) — extends: offers the conventional reading of an English prompt as a candidate and states the test it must pass to be idealized
