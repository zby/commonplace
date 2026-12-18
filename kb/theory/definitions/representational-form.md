---
description: "Definition — classify the same field differently when a service enforces it and a model interprets it. Adopting a model as the reference changes conformance, not how the model uses a clause."
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Representational form

The **representational form** of an [operative part](./operative-part.md) describes how a particular consumer uses it: which distinctions the part expresses directly and how they take effect on that consumption path. Notation names what is written.

**The classification is deliberately informal.** It helps compare designs [before individual questions are known](../rules-can-support-questions-we-have-not-yet-thought-to-ask.md). For a family of concerns such as refund eligibility, it suggests which rules an inspector can start from and which they may have to recover. The comparison needs the relevant distinctions, not a particular guarantee or inspection budget. It sets no cutoff for how much inference makes a rule count as directly expressed. In a borderline case, describe the inference rather than force a label. If the question is whether a reviewer can complete that inference within budget, assess [decomposition-based answerability](./decomposition-based-answerability.md).

## Refund service example

A refund requires both approval and verification. A Python service reads the JSON setting `{"require_both": true}` and uses it to select the guard `approved and verified`. A language model receives the same setting as an instruction. A third implementation uses a trained network to decide eligibility without an explicit conjunction. All three are meant to apply the same policy. Only the first enforces it by executing the stated guard.

## Applying the labels

For [analysis](../axes-of-artifact-analysis.md#representational-form), start with the distinctions the artifact’s job requires. If the same part serves two jobs that call for different checks, keep both. This guides inspection; it does not add a required field.

- **`formal-symbolic`** (`symbolic` for short): the consumer mechanically applies a rule that states the distinction at issue. A value counts when its role in the applied rule is explicit. In the refund service example, the setting selects the guard. For boolean inputs, Python’s conjunction requires both checks to pass; whether every refund goes through that guard is a separate question.
- **`natural-language`**: the consumer takes a stated instruction or claim as guidance on the distinction at issue, rather than mechanically enforcing it. On the model path in the refund service example, the reviewer can point to the instruction. Cases where just one check passes test whether the model respects the difference between *both* and *either*.
- **`distributed-parametric`** (`parametric` in tables): the consumer uses parameters in combination without a stated unit for the distinction under review. In the refund service example, evaluating the network’s arithmetic gives a decision for a particular request. The arithmetic can also imply that *every* refund requires both checks. If the network tests `approved + verified >= 2` on two bits, the sum reaches two only when both are one. Use that argument rather than defaulting to behavioral tests merely because the implementation is a network. Writing the same arithmetic in Python does not itself make the policy explicit. Conversely, an indexed coefficient can explicitly set a fare per kilometre: when the fare calculation uses the coefficient as that rate, it is `formal-symbolic` for that distinction. The array layout does not decide the case.

The **localized forms** are `formal-symbolic` and `natural-language` taken together. In both, the consumer uses a stated unit for the distinction at issue. It mechanically applies a rule or takes a claim or instruction as guidance. A reviewer can point at that unit and edit it. Localization does not show how the units combine. Whether a [system decomposition](./system-decomposition.md) with established rules and coupling is available is a separate question.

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
