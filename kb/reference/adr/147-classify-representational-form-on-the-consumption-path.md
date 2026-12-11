---
description: "Classify a part by how its consumer uses it. Form guides the first inspection; adopting a frozen package changes conformance without changing the prompt’s form."
type: reference/types/adr.md
status: accepted
tags: []
---

# 147 — Classify representational form on the consumption path

**Status:** accepted
**Date:** 2026-12-11

## Context

A refund service and a language model both receive `{"require_both": true}`. The service uses the flag to select an eligibility guard. The model reads the field as an instruction. Calling both artifacts JSON identifies what an author edits, but not what a reviewer should check. In the service, does the flag control every refund path? In the model, does the consumer follow *both* rather than *either*, especially when just one check passes?

## Decision

Classify [representational form](../../theory/definitions/representational-form.md) for a behavior-shaping part **on its consumption path**: identify what distinctions the part expresses and how its consumer uses them. The classification is deliberately informal: it suggests what to inspect first, not how much inference counts as direct. In a borderline case describe the inference rather than force a label. Keep the existing labels. Use `formal-symbolic` where the consumer executes a stated rule; `natural-language` where it interprets a stated instruction; and `distributed-parametric` where it uses parameters in combination without a stated unit for the distinction at issue. In the refund example the enforced flag is formal-symbolic; the same field supplied as an instruction is natural-language. Parsing JSON alone does not enforce the refund policy.

A [governing reference](../../theory/definitions/governing-reference.md) fixes what counts as conforming execution. **Adopting a frozen model package as that reference does not change the prompt’s form.** The model still interprets the same clause. Its response can conform to the package and fail the refund requirement. Adoption neither establishes instruction-following reliability nor [codifies](../../theory/definitions/codification.md) the instruction as an enforced guard.

For analysis, **start in the terms of the artifact’s job**. Name another level when it changes what must be checked; if two jobs matter, keep both checks. This is guidance for choosing evidence, not a third input field for form. A form label does not grade the evidence: [decomposition-based answerability](../../theory/definitions/decomposition-based-answerability.md) still asks whether an inspector can settle a particular question from the parts within budget.

## Considered alternatives

**Keep ADR 146’s syntax-only rule.** It gives stable inventory labels, but treats the refund field alike whether interpreted or enforced. Name the notation directly when it is what matters.

**Restore the earlier consumption-path test unchanged.** It distinguishes the two uses of JSON, but lets adoption of a governing reference relabel an unchanged prompt. Keep the distinction between consumers without treating a change of standard as a change of use.

**Classify by what the reviewer can prove.** A checked analysis can make an eligibility property provable without changing what the consumer executes. Conversely, an interpreter can enforce a conjunction exactly while a reviewer cannot establish that every refund reaches it. Inspection verdicts and form therefore stay separate.

## Consequences

Authors and reviewers apply the definition through the KB vocabulary; analysts apply it through the [artifact-analysis guidance](../../theory/axes-of-artifact-analysis.md) and [record instructions](../../agentic-system-analyses/instructions/agentic-analysis-records.md). State the consumer where it is not apparent. The same three field values remain available; their names no longer suffice to tell a reader the notation. Historical records retain the meaning assigned by their method revision. A cross-revision comparison must establish the consumption path before treating labels as equivalent.

**Scope.** The job default guides the first check, not the result. In [SQLite Graph Memory](../../agentic-system-analyses/retained/tonydzi--sqlite-graph-memory/synthesis.md#select-and-bound-what-reaches-the-host), a reviewer can reproduce the score calculation and still need to check whether the returned snippet contains the relevant sentence. Those are different checks on the same retrieval path. Nothing here guarantees a unique job, reliable interpretation, or affordable proof from a label.

---

Relevant Notes:

- [ADR 146](./superseded/146-distinguish-notation-from-decomposition-based-answerability.md) — supersedes: replaces the notation-only membership test while retaining separate judgments of conformance and answerability.
