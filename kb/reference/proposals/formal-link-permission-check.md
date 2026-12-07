---
description: "Proposal: declare each collection’s permitted link labels in COLLECTION.md frontmatter in place of the body table, have the validator check footer links against it, and roll out in stages."
type: reference/types/design-proposal.md
---

# Formal link permission check

A link can resolve to the right file but use a label the writer was not authorised to use. For example, the [reference contract](../COLLECTION.md) permits `derived-from` for a tracked source, not for a theory note. Changing only the destination should change the permission verdict. Looking up the label in the shared catalogue cannot distinguish the two cases.

**Recommendation:** give `commonplace-validate` one permission check across collections, not one global list of permitted labels. Have it read permissions from a frontmatter declaration in each `COLLECTION.md` that replaces the body label table, so writers and the validator read the same rows. Roll it out in stages, starting with the theory contract and warnings only; do not make existing projects fail merely because they have not migrated their contracts.

**Operator direction (2026-12-07):** the declaration goes in frontmatter, on the condition that it replaces the body table and does not sit beside it. This settles the format comparison the earlier draft left open. It does not adopt the design or authorise any stage below.

## Current state (as of 2026-12-07)

[ADR 019](../adr/019-collection-owned-link-vocabulary.md) reserves shared label meanings but gives the source collection authority over destinations and local labels. The [collection-contract type](../../types/collection-contract.md#authoring-outbound-link-rules) also distinguishes formal labels from unlabeled external citations. The writing skill can interpret tables, per-destination blocks and prose. The [validator](../validation-contract.md) checks link health; it does not certify that a label is permitted for its destination. Some specialised types have their own linking conventions. None of these facts warrants treating an unrecognised declaration as an empty permission set.

Seven contracts declare labels in a body table whose first column holds the label names: instructions, notes, reference, reports, sources, theory and work. The other seven have no such table. One frontmatter field already carries a collection rule that the validator reads: `unquoted-source-limit` ([ADR 122](../adr/122-collections-set-the-unquoted-source-limit.md)).

A rough scan on 2026-12-07 compared each bullet under a `Relevant Notes:` footer with the labels in its collection's table. It checked label names only, not destinations, and used an ad hoc pattern, so the counts indicate scale and are not a baseline.

| Collection | Files with the footer | Files with a missing or undeclared label |
|---|---:|---:|
| theory | 393 | 127 |
| work | 161 | 87 |
| reference | 115 | 51 |
| reports | 23 | 18 |
| sources | 52 | 3 |
| notes | 6 | 1 |
| instructions | 42 | 0 |

In theory, 72 bullets had no label and 323 used an undeclared one; `foundation` alone accounted for 48. Collection-conformance review ([ADR 041](../adr/041-collection-conformance-reviews-use-collection-md-as-the-gate.md)) can report these: on the same day it flagged footer labels in each of four theory notes. That costs one paid review per note, and the footer findings made all four outcomes `warn`, so the outcome no longer separated notes with other contract problems.

## Candidate: one frontmatter declaration for writers and the validator

Put the mechanically checkable permissions in the YAML frontmatter of each `COLLECTION.md` and remove the body label table. Each entry names a formal label, the destinations where it is permitted, and the reader need it serves there, so writers need no parallel table. Leave search guidance, the inline-versus-footer convention and longer explanations in prose. The published contract page renders the entries as a table at build time, so site readers lose nothing and the file still holds the labels once. The constraint is that changing a permission in one place changes both what the writer reads and what the validator accepts. `any` includes `external`; a narrower path such as `reports/retained` does not authorise its siblings.

An illustration, not a binding layout:

```yaml
outbound-links:
  - label: grounds
    destinations: [theory]
    reader-need: wants to verify the premise
  - label: defined-in
    destinations: [theory/definitions, reference/definitions]
    reader-need: reader may not know the term
```

Open choices in the declaration:

- **Field name and row key.** Rows keyed by label map directly from the present tables. Rows keyed by destination match the type spec's per-destination guidance. Either supports the check.
- **Paired labels.** A row such as `part-of` / `contains` becomes two entries or one entry with two names.
- **Long cells.** A few cells carry a rule, not a reader need; theory's `evidenced-by` states the corroboration condition. The rule stays in prose and the entry keeps a one-line reader need.
- **Kind.** Theory's table also records symmetric or asymmetric. The shared catalogue already fixes direction for a reserved name, so the column may be dropped or kept for local labels only.

For each formal use, the validator would resolve the artifact’s source collection, its type, and the target destination. It would apply the collection permission plus any explicitly applicable type-specific rule. A specialised type may govern its own link form; it cannot grant external access that the collection has not authorised. If the rules conflict and no precedence has been declared, report the conflict at the declaration rather than guessing at every link.

Recognise uses by **declared position and syntax**, not by searching for a catalogue word. Start with entries under the `Relevant Notes:` footer. An unknown label in that position must still be checked, and a bullet there with no label is a malformed entry, not prose. A fenced example, quoted example, prose mention, or ordinary unlabeled citation is not a formal use. A distinct formal surface, such as a named lineage footer whose heading supplies the relation, needs its own recognition rule before the checker can claim to cover it.

Return distinct findings:

- **Unauthorised use:** identify the source location, label, resolved destination and governing declaration. The writer can change the link; a collection maintainer can instead change the permission if the use should be allowed.
- **Cannot check:** identify the missing or unreadable declaration, unsupported formal surface, ambiguous type rule or unresolved destination. A collection that explicitly declares no formal links is checkable; a collection without a declaration is not. Show unchecked surfaces inside a declaring collection in the run summary. A collection without a declaration is skipped without a message: the operator removed that line on 2026-12-07 because it repeated one fact about the contract on every artifact.

The declaration warrants a verdict about **permission only**. An authorised `derived-from` link may still point to a source from which the claim cannot be reconstructed. Semantic review must judge that claim, a reversed assertion, or a local gloss that changes a reserved meaning. When registering a new shared name, the catalogue maintainer must also check earlier local uses; finding the spelling is mechanical, deciding compatibility is not.

**Consumers.** The validator consumes the declaration with warning force at first. Writers consume it through `cp-skill-write`, `cp-skill-edit` and `cp-skill-connect`, which today locate an outbound-linking section in the body by its heading; each must be pointed at the field. Collection-conformance review receives the whole `COLLECTION.md` as its criterion input, frontmatter included, so removing the table does not hide the labels from review.

## Alternatives

- **Require a regular Markdown permissions table instead of structured frontmatter.** Writers and the checker could consume the same rows, and reader needs stay visible in rendered contracts. The operator set this aside: it needs its own parsing convention, and a table that only looks regular is not a reliable declaration. Frontmatter already has schema validation and a precedent in `unquoted-source-limit`. The site does not render contract frontmatter today, so the published contract would lose its labels; the candidate therefore includes rendering the field as a table on the published contract page at build time.
- **Declare the labels in frontmatter and keep the table.** No writer-facing change, and the check could ship sooner. The label names would then have two homes that can disagree, which is the condition the operator ruled out.
- **Keep the present formats and use collection-conformance review.** A reviewer can interpret prose and judge whether an assertion fits. This avoids migration and remains useful for meaning, but a clean deterministic run would still say nothing about permission, and the scan above shows the cost: a paid review per note to find what a parser can find. Inferring a permanent permission map from a model’s reading would introduce a second authority unless a maintainer adopted it as the contract itself.
- **Check every label against the global catalogue.** Cheap to implement, but it would reject legitimate local labels and accept registered labels at forbidden destinations. It tests a different rule.

## Staged route

The purpose is a deterministic permission verdict for every formal footer link, with one declaration per collection, reached without breaking validation for notes or projects that have not migrated. Each stage ends in a state that can stand if the next is never taken. The order is fixed only where a later stage reads what an earlier one produces; within a stage the executor chooses the method.

1. **Declaration.** Add the optional field to the collection-contract schema and type spec. Decide the open choices above. Nothing reads the field yet.
2. **Theory contract.** Move theory's label table into the field and remove the table. Before removing it, confirm that the writing skills and collection-conformance review still receive the labels. Theory goes first because it has the most footers and the most undeclared labels.
3. **Warning-level check.** For a collection that declares the field, warn on a `Relevant Notes:` entry whose label is missing, undeclared, or not permitted at its resolved destination. Report other collections and unsupported surfaces as *cannot check*. This stage ships as an ADR, and the shipped part leaves this proposal.
4. **Review the theory findings.** Read the warnings before repairing anything. A frequent undeclared label may show a missing permission, not a writer error. Then write a repair procedure for the remainder: a mapping the operator approves once for frequent labels, and a per-link judgment for unlabeled and rare ones. Choosing a replacement label is a semantic decision and stays outside the validator.
5. **Remaining contracts.** Migrate the six other tables and the scaffold templates for new projects. Contracts with no table need an explicit declaration, including an explicit empty one, to become checkable.
6. **Blocking.** Whether a violation fails validation, and how an existing project adopts that, is a separate decision.

Stages 1 to 3 are reversible at low cost: the field is optional, and one contract changes. A warning does not fail validation, but it is not free: a revise candidate that adds a validation warning is held for operator publication. Stage 5 commits every writer-facing consumer to the field, and stage 6 commits consuming projects. Existing installations own their contracts; refreshing the library must not silently rewrite them, so an unmigrated project stays at *cannot check*.

## Adoption test and requested commitment

Decide whether to authorise stages 1 to 3 on the live theory contract. Nothing beyond the operator direction above is authorised by this proposal: no schema change, contract rewrite, validator check or repair pass.

The stage 3 check must distinguish an allowed label from the same label at a forbidden destination; accept an authorised local-only label; distinguish `external` from an internal destination; and leave prose, examples and unlabeled citations outside the footer alone. Include a malformed footer entry, an unreadable declaration and an unsupported type surface. None may produce a clean bill of health. A permitted but semantically false assertion should pass the permission check: that negative control keeps the checker from claiming review’s job.

Compare the stage 3 findings on theory with the maintainer's reading of the contract. A disagreement reveals a contract decision, not a parser bug to hide. Continue to stage 5 if the findings match that reading and the writing skills produce permitted labels from the field alone. If writers or reviewers work worse without the table, restore it for theory and reconsider the regular-table alternative. Enable failures only after maintainers can account for every in-scope contract and formal surface as checked or explicitly excluded, and have reviewed the violations found.
