---
description: "Definition — a specification or adopted implementation can serve as the governing reference: it fixes the criterion for correct execution without relying on a reader's interpretation."
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Governing reference

A **governing reference** fixes the criterion for correct execution without relying on a reader's interpretation. It is what users hold the consumer to on a given operation, so one stored artifact can sit under different governing references on different paths.

There are three cases:

1. **No governing reference (interpreted).** No mechanical standard fixes the permitted outputs. A human or model interprets the artifact on each use by the shared conventions of its language. Clear clauses can still settle a point (violating one is interpreter noncompliance), while unsettled boundaries are underspecification.
2. **A specification.** Users hold consumers to an articulated standard, schema or formal semantics, such as the C11 standard, JSON Schema or Python's language reference. A consumer that departs from it is buggy ([implementations do not establish shared semantics](../implementations-do-not-establish-shared-semantics.md)).
3. **An adopted implementation.** Users adopt a frozen consumer package as the standard for an operation—for example, a legacy interpreter with no written specification, or an LLM checkpoint together with its decoding procedure and runtime settings.

In the second and third cases the consumer is **reference-governed**: a mechanical reference fixes what conforms. The criterion can be a single result, a set of admissible outcomes, a distribution, or a result that depends on a declared external choice. Fixing the criterion is separate from testing conformance—a single draw cannot show that a sampler implements the required distribution.

Adopting an implementation changes what governs execution while leaving the artifact's syntax unchanged. An English prompt under an adopted model package has a mechanical semantics (what the package does with it), yet authors still write and revise the prompt using English conventions as an approximation of that package. Pinning a version is a precondition for adoption, not the same act: a pinned model whose outputs repeat is still interpreted until users adopt the package as the standard.

## Scope

Use the governing reference to diagnose failures ([prompting changes failure diagnosis with the semantic reference](../prompting-changes-failure-diagnosis-with-the-semantic-reference.md)):

- **No governing reference:** an unwanted output from a prompt is judged against the text as underspecification or interpreter noncompliance.
- **Specification:** an execution that departs from the standard is a bug in the consumer.
- **Adopted implementation:** the execution conforms to the package, including its declared sampling variation. Missing the caller's goal is inadequacy of the prompt–package program to the requirement, not a defect in the reference.

## Exclusions

- **Not [representational form](../../work/representational-form-redesign/current/representational-form.md).** What a consumer is held to does not change the notation. Weights executed under a tensor runtime's arithmetic specification stay `distributed-parametric`, and a prompt under an adopted model package stays `natural-language`.
- **Not [decomposition class](../../work/representational-form-redesign/current/decomposition-class.md).** Holding a consumer to rules decides who is at fault when it departs from them; it does not tell you whether departures occur or add new evidence about behavior. The same evidence supports the same class before and after adoption, and an inspector can prove what a fixed, inspectable decoder can output whether or not users adopted it as the standard.
- **Not what the text permits.** What a text permits and what a consumer actually does are separate questions; the governing reference bears on the second only by fixing which executions conform.
- **Not [behavioral authority](./behavioral-authority.md).** Authority records the consumer, the channel and the force of an artifact; the governing reference records what settles conformance on that path.

## Misuse Cases

- Treating an unwanted output under an adopted model package as a defect in the reference rather than inadequacy of the prompt–package program to the requirement.
- Treating a pinned model version as an adopted implementation merely because its outputs repeat.
- Concluding that a consumer follows rules reliably because users hold it to them.
- Recording *no governing reference* when a review simply could not determine what users hold the consumer to; that is an unestablished reference, not a fourth case.

---

Relevant Notes:

- [representational form](../../work/representational-form-redesign/current/representational-form.md) — contrasts: the notation, which the governing reference does not change
- [decomposition class](../../work/representational-form-redesign/current/decomposition-class.md) — contrasts: what kind of answer warranted rules support within budget, separate from what settles conformance
- [prompting changes failure diagnosis with the semantic reference](../prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — extends: develops the diagnosis split between no reference and an adopted implementation
- [implementations do not establish shared semantics](../implementations-do-not-establish-shared-semantics.md) — extends: why a consumer that departs from a specification is the one at fault
