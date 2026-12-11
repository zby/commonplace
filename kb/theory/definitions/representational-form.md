---
description: "Definition — classify the same field differently when a service enforces it and a model interprets it. Adopting a model as the reference changes conformance, not how the model uses a clause."
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Representational form

The **representational form** of an [operative part](./operative-part.md) describes how a particular consumer uses it: which distinctions the part expresses directly and how they take effect on that consumption path. Notation names what is written. Form distinguishes, for example, a JSON field that a service uses to select a refund guard from the same field supplied to a model as an instruction. Parsing the JSON alone does not enforce the refund policy.

## Applying the labels

For [analysis](../axes-of-artifact-analysis.md#representational-form), start with the distinctions the artifact’s job requires. If the same part serves two jobs that call for different checks, keep both. This guides inspection; it does not add a required field.

- **`formal-symbolic`** (`symbolic` for short): the consumer mechanically applies a rule that states the distinction at issue. A value counts when its role in the applied rule is explicit. The service’s refund flag qualifies: its value selects the guard. With boolean inputs, Python’s `approved and verified` requires both checks to pass. That consequence is exact under the language rules, assuming interpreter conformance. Whether this guard implements the intended policy on every refund path is a separate check.
- **`natural-language`**: the consumer takes a stated instruction or claim as guidance on the distinction at issue, rather than mechanically enforcing it. A model can read “refund only if both checks pass,” or read code expressing that condition as guidance rather than executing it. A reviewer can point to the clause. To rely on this refund instruction, check how the consumer applies it when just one check passes.
- **`distributed-parametric`** (`parametric` in tables): the consumer uses parameters in combination without a stated unit for the distinction under review. A network implemented in Python can compute eligibility without a clause stating the refund condition. Exact multiplication does not supply that clause. Conversely, an indexed coefficient can explicitly set a fare per kilometre: when the fare calculation uses the coefficient as that rate, it is `formal-symbolic` for that distinction. The array layout does not decide the case.

Name the operative part and its consumer where either is unclear. Split parts when they need different review evidence, invalidation, or rollback. The labels describe use, not notation: name JSON, Python or English separately when that matters. They are not an exhaustive taxonomy. If the consumer or its use is unknown, describe what is observable rather than inferring a form from the storage layout. Prompt names the role of supplying model input, not a fourth form.

## What the form tells you

Both a guard and an instruction can faithfully express the wrong policy. First check what the rule says. For a guard, check that it governs every relevant path; for an instruction, check that the consumer acts on it in context. Where the computation states no such rule, look for evidence from behavior or a warranted account of the parts. Form identifies where to start, not which checks pass.

## Exclusions

- **Not the [governing reference](./governing-reference.md).** Changing the reference alone does not change form. Adopting a frozen model package sets the standard for conformance. It neither [codifies](./codification.md) a prompt clause as an enforced guard nor shows how reliably the model follows it. A response can conform to the package and still fail the stated requirement.
- **Not [decomposition-based answerability](./decomposition-based-answerability.md).** That verdict concerns a particular consumer, question, evidence and budget. A program executing a stated rule may still be too costly to inspect. A proof can establish a property of a network without adding any statement of that property to the network.
- **Not [storage substrate](./storage-substrate.md) or [behavioral authority](./behavioral-authority.md).** Storage says where the artifact persists. Authority identifies the consumer, channel, and kind of force. The same executed predicate can block a refund or merely flag it for audit: its authority changes, not its form.
- **Not [addressable theory](./addressable-theory.md).** Addressability concerns whether a theory states commitments a reviewer can identify and revise. Pointing to such a commitment does not tell us whether this consumer interprets or enforces it.

## Misuse cases

Do not infer that a free-text rule is [codified](./codification.md) because its JSON envelope is schema-checked. Identify what the validator actually enforces. Do not silently use historical form labels as evidence about consumption: establish both the original recording rule and the consumption path before treating labels from different revisions as equivalent.
