---
description: "Proposal: restore form as a property of an artifact on a consumption path. Package adoption changes conformance, not form; the artifact’s job guides analysis rather than defining a new field."
type: theory/types/theory-proposal.md
---

# Representational form should name which correspondence needs evidence

This proposal would restore [representational form](../definitions/representational-form.md) as a property of an artifact **on a consumption path**: which distinctions does the artifact express directly, and how does its consumer use those expressions? The definition before [ADR 146](../../reference/adr/superseded/146-distinguish-notation-from-decomposition-based-answerability.md) already distinguished the same artifact under different consumers. Restore that distinction, with one difference from the older rule: adopting an implementation as the standard of correct execution does not, by itself, change form. For analysis, start in the terms of the job the artifact is used to do. That is a reading convention, not a third field in the definition.

## What changes form

Consider the JSON field `"require_both": true`. A refund program reads the flag and selects a guard that requires two checks. A language model receives the same field as an instruction about refunds. The bytes, the JSON grammar and the intended policy are unchanged. What changes is the use of the field: the program executes a rule that gives the flag its effect; the model interprets what the field requests. Merely parsing the JSON would establish neither result.

Keep the three labels as conventions for describing the part on the path in question:

| Label | How the part is used | Where review starts |
|---|---|---|
| `formal-symbolic` | The consumer executes a stated rule. | Check that the rule expresses the intended choice and applies where required. Its specified consequences are exact under the assumed executor conformance. |
| `natural-language` | The consumer interprets a stated instruction. | Check what the instruction says, then how reliably the consumer follows it in context. |
| `distributed-parametric` | The consumer uses numerical parameters in combination without a stated unit for the distinction under review. | Check behavior, or establish and [warrant a decomposition](../probe-decodability-does-not-establish-a-causal-part-in-weights.md) that supports the inference. |

These are starting points, not verdicts. For example, an instruction to issue a refund *only if both checks pass* gives a reviewer the word *both* to inspect and revise. That does not establish compliance. An instruction-following test that rejects a refund after just one check passes fixes the expected reading in advance. Results on representative cases can warrant that reading as an idealization without identifying how the model implements conjunction. An overall score that omits one-check cases misses the distinction between *both* and *either*.

Conversely, an interpreter enforces the conjunction in `if approved and verified:` for boolean inputs. What needs evidence is that the booleans mean what the reviewer takes them to mean and that all refunds pass through the guard. Python could instead implement the forward computation of a trained model. Even with the weights and computation present, no expression need state the conjunction as a policy rule. Exact arithmetic does not supply that missing correspondence. Nor does an array layout prove its absence: a named coefficient can directly express the price per unit of distance in a fare rule.

The distinction is between [intent and meaning, and meaning and behavior](../traditional-software-can-bracket-executor-conformance-llm-systems.md). A form label suggests which correspondence to check. [Decomposition-based answerability](../definitions/decomposition-based-answerability.md) asks whether the evidence available for a particular question lets the reviewer settle it from the parts within budget.

## What does not change form

Adopting a frozen model package as the [governing reference](../definitions/governing-reference.md) makes that package the standard for conforming execution. It does not change how the model consumes the refund clause. A response can conform to the package and still violate the instruction. The prompt stays on the same consumption path, and the evidence needed to trust *both* is unchanged. This is the departure from the pre-ADR 146 definition: changing the standard is not changing the consumer’s use of the artifact.

## How analysts should choose a level

Start with the terms of the artifact’s job, not the lowest level at which its execution can be described. The [SQLite Graph Memory analysis](../../agentic-system-analyses/retained/tonydzi--sqlite-graph-memory/synthesis.md#select-and-bound-what-reaches-the-host) gives a practical test. For a score audit, inspect the numerical calculation. For the recall job, ask whether the returned snippet contains the material that makes it relevant: a correctly scored chunk can still have its supporting sentence clipped. The scorer and its consumer have not changed. The job tells the reviewer why the arithmetic alone does not answer the second question.

Name the level explicitly when another plausible reading changes what to check. If two jobs matter, keep both checks rather than inventing a unique default. The retained cases support this guidance for analysis; they do not establish that a different review question changes form or that a form label establishes fitness.

## Adoption decision

The reason to supersede ADR 146 is to distinguish different uses of the same expression where notation alone cannot direct a reviewer to the right evidence, as in the JSON case. The reason to retain its separation of form from conformance is the unchanged prompt under an adopted package. Together these cases bound the proposed change; a survey of label frequency would not decide it.

Adoption requires a superseding ADR, a revised definition, and aligned [artifact-analysis guidance](../axes-of-artifact-analysis.md) and record instructions. Keep the existing label names and fields. Leave historical records under the rule that produced them; do not silently read old notation labels as evidence about a consumption path. No definition or record changes with this proposal.
