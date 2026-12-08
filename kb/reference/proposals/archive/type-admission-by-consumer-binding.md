---
description: "Proposal: admit a Commonplace document type without new required fields or headings when a named consumer needs its whole-document contract."
type: reference/types/design-proposal.md
tags: [type-system]
---

# Type admission by consumer binding

> **Archived** (see [archive README](./README.md)). Adopted by [ADR 144](../../adr/144-types-carry-portable-value-contracts-for-procedures.md): the consumer-binding type admission rule now lives in ADR 144 and [type-spec authoring guidance](../../../types/type-spec.md#writing-shape). The 2026-12-08 case-sorting sketch and pre-adoption deferral note remain here — design texture only.

When proposing a new `type:`, name a consumer and ask: **what does it require of this kind of document that it does not require of the nearest existing kind?** If the distinction can apply across existing kinds without replacing their contracts, record it separately.

## Current state (as of 2026-12-08)

[ADR 012](../../adr/superseded/012-types-for-structure-traits-for-review.md) requires a structural difference beyond `note`. Yet [`definition`](../../../types/definition.md) adds no required fields or headings. [ADR 142](../../adr/142-questions-are-first-class-objects-in-kb-theory-questions.md) keeps standing questions as notes until enough examples exist to judge whether their structure warrants a type.

## How the proposed rule sorts the cases

- **Admit `definition`:** the [explication-quality gate](../../../instructions/review-gates/semantic/explication-quality.md) selects definitions by type. A note can recount a term’s history; a definition that does not pin down its meaning fails that check. No extra heading is needed.
- **Not yet for `question`:** the directory already identifies standing questions. No procedure currently needs to accept a question by type rather than an ordinary note.
- **Separate field, if needed:** an [artifact’s function](../artifact-function-as-a-routing-field.md) cuts across existing types. Recording that an article makes a claim should not stop it from being an article.

One case remains open: [ADR 084](../../adr/084-kind-rules-live-in-type-specs-and-operations-in-instructions.md) puts a kind’s rules in its type spec. If only authors need that contract, is that use enough to justify a type?

ADR 012 remains in force. The operator deferred the admission rule until that ADR is replaced. Adoption would change the [type-spec authoring guidance](../../../types/type-spec.md#writing-shape); demoting any existing type and rewriting its `type:` values would be a separate decision.

---

Relevant Notes:

- [Document types state value invariants for procedure parameters](../../../theory/document-types-state-value-invariants-for-procedure-parameters.md) — rests-on: what a consumer can require of the document itself
