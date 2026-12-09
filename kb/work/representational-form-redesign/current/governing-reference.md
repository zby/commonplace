---
description: "Definition — the governing reference is the standard that mechanically settles whether a consumer's execution conforms: none, a specification, or an adopted implementation; it decides failure diagnosis."
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Governing reference

The **governing reference** is the standard that mechanically settles whether a consumer's execution of an operation on an artifact conforms. It is what users hold the consumer to. It belongs to the relation between an artifact and a consumer for an operation, so one stored object can sit under different governing references on different paths.

There are three cases:

1. **No governing reference (interpreted).** No mechanical standard fixes the permitted outputs. A human or a model reinterprets the artifact on each use, by the shared conventions of its language. The text can still settle a point: a reader judges that a clause is clear, and violating it is interpreter noncompliance. An unsettled boundary is underspecification.
2. **A specification.** Users hold consumers to an articulated standard, schema or formal semantics, such as the C11 standard, JSON Schema or Python's language reference. A consumer that departs from it is buggy ([implementations do not establish shared semantics](../../../theory/implementations-do-not-establish-shared-semantics.md)).
3. **An adopted implementation.** Users adopt a frozen consumer package as the standard for an operation. Examples are a legacy interpreter with no written specification, and an LLM checkpoint together with its decoding procedure and runtime settings.

In the second and third cases the consumer is **reference-governed**: a mechanical reference fixes the criterion for what conforms, without reader judgment. The criterion can be a single result, a set of admissible outcomes, a distribution, or a result that depends on a declared external choice. Fixing the criterion is separate from the evidence that decides one conformance claim: a single draw cannot show that a sampler implements the required distribution.

Adopting an implementation changes the semantics that governs a text while its syntax stays the same. An English prompt under an adopted model package has an exact, mechanical semantics: what the package does with it. That change is recorded here and not in the [representational form](./representational-form.md). The form stays `natural-language`, because form is syntax only. Authors still write and revise the text by the conventions of English, as an approximation of the package's semantics. The package's semantics supplies no rule for each clause, so adoption alone does not change the [decomposition class](./decomposition-class.md): the same evidence for the same question supports the same class.

*No governing reference* is a fact about practice: users hold the consumer to no mechanical standard. A review that could not find out what users hold the consumer to reports that the reference is not established. That is a fact about the review, not a fourth case.

Pinning a version is a precondition for adopting an implementation and is not the same act. A pinned model whose outputs repeat is still interpreted until users adopt the package as the standard.

## Scope

Use the governing reference to diagnose a failure ([prompting changes failure diagnosis with the semantic reference](../../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md)):

- With **no governing reference**, an unwanted output from a prompt is judged against the text: underspecification or interpreter noncompliance.
- Under **an adopted implementation**, the execution conforms to the package, including its declared sampling variation. Missing the caller's goal is inadequacy of the prompt–package program to the requirement. The author's English reading is a coarse prediction of what the package does.

## Exclusions

- **Not [representational form](./representational-form.md).** The governing reference does not change the notation. Weights executed under a tensor runtime's arithmetic specification stay `distributed-parametric`. A prompt under an adopted model package stays `natural-language`.
- **Not the [decomposition class](./decomposition-class.md).** Holding a consumer to rules decides who is at fault when it departs from them. It does not decide whether departures occur. The same evidence supports the same class before and after a model package is adopted. Adoption also adds no evidence about the consumer: an inspector can prove what a fixed, inspectable decoder can output whether or not users adopted it as the standard.
- **Not what the text permits.** What a text permits and what a consumer actually does are separate questions. The governing reference bears on the second only by saying which executions conform.
- **Not [behavioral authority](../../../theory/definitions/behavioral-authority.md).** Authority records the consumer, the channel and the force of an artifact. The governing reference records what settles conformance on that path.

## Misuse Cases

- Treating an unwanted output under an adopted model package as a defect in the reference, when it is inadequacy of the prompt–package program to the requirement.
- Treating a pinned model version as an adopted implementation because its outputs repeat.
- Concluding that a consumer follows its rules reliably because it is held to them.

---

Relevant Notes:

- [representational form](./representational-form.md) — contrasts: the notation, which the governing reference does not change
- [decomposition class](./decomposition-class.md) — contrasts: which decomposition answers a question, separate from what settles conformance
- [prompting changes failure diagnosis with the semantic reference](../../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — extends: develops the diagnosis split between no reference and an adopted implementation
- [implementations do not establish shared semantics](../../../theory/implementations-do-not-establish-shared-semantics.md) — extends: why a consumer that departs from a specification is the one at fault
