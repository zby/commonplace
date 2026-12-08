---
description: "Supersedes ADR 012: admit a document type when a procedure, validator, or conformance review needs a portable checkable value contract, rather than requiring deterministic schema differences beyond note"
type: reference/types/adr.md
tags: []
status: accepted
---

# 144 — Types carry portable value contracts for procedures

**Status:** accepted  
**Date:** 2026-12-08  
**Supersedes:** [ADR 012 — types for structure, traits for review](./superseded/012-types-for-structure-traits-for-review.md)

## Context

[ADR 012](./superseded/012-types-for-structure-traits-for-review.md) drew the type boundary around deterministic structure: a distinction earned a type only if it changed required structure beyond `note`, while semantic expectations lived in `traits:`. Subsequent shipped decisions broke both halves of that boundary and left ADR 012's `Decision` section unreadable on its own:

- **Type specs already enforce natural-language contracts.** [ADR 038](./038-type-conformance-reviews-use-the-type-spec-as-the-gate.md) reviews every typed artifact against its type spec's prose contract as a conformance gate, and [ADR 084](./084-kind-rules-live-in-type-specs-and-operations-in-instructions.md) requires sub-collection kind rules to live in type specs rather than subdirectory READMEs. Shipped [`types/definition.md`](../../types/definition.md) adds no required fields or headings in [`definition.schema.yaml`](../../types/definition.schema.yaml) beyond `note.schema.yaml`, yet binds cross-collection explication authoring, its ADR 038 conformance cohort, and `requires_type: types/definition.md` on [`explication-quality.md`](../../instructions/review-gates/semantic/explication-quality.md). Under a strict structural-only rule, `definition` was an undocumented violation and ADR 084 sub-collection types such as [`theory-proposal.md`](../../theory/types/theory-proposal.md) looked justified only by thin schema deltas.
- **Traits did not become the general semantic carrier.** In shipped Commonplace, `title-as-claim` is the only trait consumed by `requires_trait` review gates; other documented traits (`has-comparison`, `has-external-sources`, `has-implementation`) carry no gate enforcement and do not supply a write-time authoring contract.
- **ADR 012's body conflicted with shipped type mechanics.** Its `Decision` text still stated bare type names and two-file `{type}.template.md` + `{type}.instructions.md` bundles under an `Amended by` notice, whereas shipped Commonplace uses single-file path-valued type specs with JSON Schema sidecars ([ADR 015](./015-standardize-authored-type-definitions-on-json-schema.md), [ADR 018](./superseded/018-types-are-path-references-to-instruction-docs.md), [ADR 086](./086-projects-read-the-library-from-the-installed-package.md)).

## Decision

**Admit a document type for a portable, mutually exclusive whole-artifact contract.** A document type states a checkable invariant on a document value—combining optional symbolic schema or validator rules with natural-language authoring and conformance obligations—that travels with the artifact across procedure parameters, outputs, staging trees, and collections ([document types state value invariants for procedure parameters](../../theory/document-types-state-value-invariants-for-procedure-parameters.md)). Adopting the design in the proposal *Type admission by consumer binding*, admit a new type only when a named consumer—deterministic validation, a review gate's `requires_type`, a procedure parameter or output (such as [`connect-report`](../../types/connect-report.md) or [`edit-result`](../../types/edit-result.md)), or write-time contract loading paired with [ADR 038](./038-type-conformance-reviews-use-the-type-spec-as-the-gate.md) conformance review for a sub-collection kind whose rules would otherwise bloat `COLLECTION.md` ([ADR 084](./084-kind-rules-live-in-type-specs-and-operations-in-instructions.md))—relies on an intrinsic, checkable, mutually exclusive whole-artifact contract that replaces `types/note.md`. State that consumer and what it requires beyond the nearest existing type in the type spec. Deterministic schema differences beyond `note` are common and useful, not a mandatory prerequisite.

**Keep four neighboring concerns out of `type:`:**

- **Location and neighborhood rules** stay in `COLLECTION.md` and directories ([ADR 041](./041-collection-conformance-reviews-use-collection-md-as-the-gate.md), [ADR 084](./084-kind-rules-live-in-type-specs-and-operations-in-instructions.md)), including unentrenched sub-collection conventions that still author as `note` (such as `kb/theory/questions/` under [ADR 142](./142-questions-are-first-class-objects-in-kb-theory-questions.md)).
- **Topical subject matter** stays in `tags:` ([ADR 089](./089-tags-are-one-namespace-per-kb-with-heads-in-kb-tags.md)); subject labels such as `design` do not become types.
- **Target- and state-dependent call checks** stay in the consuming procedure or controller code (such as comparing `source_sha256` against `commonplace-note-hash` on the target during connect-report application, or checking `answers` provenance in [ADR 133](./133-edit-operations-run-alone-through-one-typed-route.md)).
- **Cross-cutting axes that compose across existing types** do not become a family of types; orthogonal catalog-gate selectors stay in `traits:` where a gate actually declares `requires_trait` (such as `title-as-claim`), and unresolved whole-artifact routing axes (such as `artifact_function`) stay outside `type:`.

**Retained boundaries from ADR 012, restated so this record stands alone:**

- **Frontmatter `type:` is authoritative for typed artifact identity.** Moving a file between directories does not silently change its type. Path-valued spelling, two-root resolution, and collection eligibility follow [collections and types](../collections-and-types.md) ([ADR 018](./superseded/018-types-are-path-references-to-instruction-docs.md), [ADR 068](./068-collection-contracts-stop-enumerating-available-types.md), [ADR 086](./086-projects-read-the-library-from-the-installed-package.md)).
- **Deterministic validation and semantic review stay separated.** `commonplace-validate` checks only symbolic schema, base, and registered type rules; natural-language clauses in the type spec are checked by type-conformance review ([ADR 038](./038-type-conformance-reviews-use-the-type-spec-as-the-gate.md)) and applicable catalog gates.
- **Traits remain explicit opt-in markers for gate routing.** Authors declare traits explicitly in frontmatter; types do not imply traits automatically.
- **Scope follows reuse.** Artifact kinds shared across collections live under global `types/`; kinds specific to one collection live under `<collection>/types/` ([ADR 084](./084-kind-rules-live-in-type-specs-and-operations-in-instructions.md)).

## Considered alternatives

**Keep strict structural-only ADR 012 and require schema deltas beyond `note`.** Preserves a mechanical brake against type proliferation. Rejected because it contradicts shipped [`types/definition.md`](../../types/definition.md) and encourages adding token schema constraints solely to pass an admission rule when the real contract is an authoring and ADR 038 conformance obligation.

**Admit any procedure-parameter semantic distinction as a document type.** Aligns every procedure requirement directly with `type:`. Rejected because it forces cross-cutting whole-artifact jobs (such as those examined in [artifact-function-as-a-routing-field.md](../proposals/artifact-function-as-a-routing-field.md)) and call-time target relations into a single-valued `type:` field, recreating single-inheritance collisions.

**Retire `traits:` in the same decision.** Simplifies frontmatter given that only `title-as-claim` is currently consumed by `requires_trait`. Deferred: `title-as-claim` still routes seven active review gates, so retiring or replacing `traits:` needs its own gate-routing decision.

**Free choices left open.** Whether [`definition.schema.yaml`](../../types/definition.schema.yaml) later adds mechanical heading checks; whether `kb/theory/questions/` ([ADR 142](./142-questions-are-first-class-objects-in-kb-theory-questions.md)) promotes to a dedicated `question` type once its sections stabilize; whether unconsumed traits (`has-comparison`, `has-external-sources`, `has-implementation`) are retired in a separate sweep; and how `artifact_function` routing is resolved if adopted.

## Consequences

**Easier.** Type admission matches shipped practice (`definition`, `theory-proposal`, `connect-report`, `edit-result`) without artificial schema deltas or an `Amended by` banner over contradicted `Decision` text. Maintainers have one carrier boundary separating `type:`, `COLLECTION.md`, `tags:`, `traits:`, and procedure preconditions.

**Harder or riskier.** Removing the bright-line "must change required schema beyond `note`" test lowers the mechanical barrier against semantic-only types. Preventing type proliferation now depends on checking the real-consumer, checkability, and mutual-exclusivity criteria during authoring and ADR review.

**Operativity path.** Validation, path-valued type resolution, ADR 038 type-conformance review, and `requires_type` / `requires_trait` gate filtering already implement this split, so no code or schema change is needed. Maintainers and authoring agents consume this admission boundary through this ADR alongside [collections and types](../collections-and-types.md) and [type-spec.md](../../types/type-spec.md#writing-shape) when deciding whether a distinction warrants a new type spec, with design-review force rather than automated enforcement.

**Limits.** This decision governs Commonplace's admission boundary for document types and its division of labor with `COLLECTION.md`, `tags:`, `traits:`, and procedure preconditions. It does not add machine-readable signature syntax to skills, modify `commonplace-validate` or `commonplace-review`, add or retire any existing type spec or trait, or adopt [artifact-function-as-a-routing-field.md](../proposals/artifact-function-as-a-routing-field.md).

---

Relevant Notes:

- [ADR 012 — types for structure, traits for review](./superseded/012-types-for-structure-traits-for-review.md) — supersedes: replaces the structural-only type admission rule and outdated bare-name and two-file definition rules while restating surviving identity and validation boundaries
- [Document types state value invariants for procedure parameters](../../theory/document-types-state-value-invariants-for-procedure-parameters.md) — rests-on: supplies the theoretical separation between portable value invariants (`type:`), location containers, subject tags, and invocation-time call checks
- [ADR 038 — Type-conformance reviews use the type spec as the gate](./038-type-conformance-reviews-use-the-type-spec-as-the-gate.md) — part-of: makes a type spec's natural-language authoring contract reviewable as a conformance gate
- [ADR 084 — Kind rules live in type specs and operations in instructions](./084-kind-rules-live-in-type-specs-and-operations-in-instructions.md) — part-of: assigns kind rules to type specs and placement rules to `COLLECTION.md`
- [Collections and types](../collections-and-types.md) — implemented-by: documents the shipped path-valued type resolution, validation, and authoring composition that realize this boundary
- [ADR 142 — Questions are first-class objects in kb/theory/questions](./142-questions-are-first-class-objects-in-kb-theory-questions.md) — compares-with: shows an unentrenched sub-collection kind staying on `types/note.md` with a `COLLECTION.md` rule until its contract stabilizes
- [Artifact function as a routing field](../proposals/artifact-function-as-a-routing-field.md) — compares-with: illustrates a cross-cutting whole-artifact routing axis kept outside single-valued `type:`
