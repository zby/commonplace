---
description: "Proposal: admit a Commonplace document type without new required fields or headings when a named consumer needs its whole-document contract."
type: reference/types/design-proposal.md
---

# When to introduce a document type

For a future replacement of ADR 012, admit a `type:` when it tells a named consumer which contract the whole document must satisfy. Ask what that consumer would do differently if the artifact were an ordinary `note`. Creating a type spec and then reviewing documents against it does not, by itself, answer that question.

## Current state (as of 2026-12-08)

[ADR 012](../../reference/adr/012-types-for-structure-traits-for-review.md) requires a structural difference beyond `note`. Yet [`definition`](../../types/definition.md) adds no required fields or headings: the [explication-quality gate](../../instructions/review-gates/semantic/explication-quality.md) selects definitions by type to judge whether they pin down a term. Keeping the structural rule would leave this shipped case needing an exception. The proposed rule admits it without inventing a heading.

- **Not yet:** [standing questions](../../reference/adr/142-questions-are-first-class-objects-in-kb-theory-questions.md) remain notes. Their directory identifies them; no procedure needs a distinct question type today.
- **Separate field, if needed:** an [artifact’s function](../../reference/proposals/artifact-function-as-a-routing-field.md) can cut across existing types. Recording that an article makes a claim should not stop it from being an article.

One case remains open: [ADR 084](../../reference/adr/084-kind-rules-live-in-type-specs-and-operations-in-instructions.md) puts a kind’s rules in its type spec. If nothing else consumes that type, is housing those rules enough, or should they stay in the collection contract?

The operator deferred this choice until ADR 012 is replaced. Adoption would change the [type-spec authoring guidance](../../types/type-spec.md#writing-shape); demoting any existing type and rewriting its `type:` values would be a separate decision.

---

Relevant Notes:

- [Document types state value invariants for procedure parameters](../../theory/document-types-state-value-invariants-for-procedure-parameters.md) — rests-on: what a consumer can require of the document itself
