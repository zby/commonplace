---
type: types/type-spec.md
name: collection-contract
description: "A collection's COLLECTION.md: the binding local contract that sets the collection's goals, quality standards and linking rules for every artifact under it"
schema: ./collection-contract.schema.yaml
---

# Collection contract

A collection contract is the `COLLECTION.md` at the root of a
[collection](../reference/definitions/collection.md). It is the one binding
local contract for every artifact in that collection
([ADR 071](../reference/adr/071-text-contract-is-part-of-the-collection-definition.md)).
Every `COLLECTION.md` declares this type, and only a `COLLECTION.md` may;
validation fails otherwise.

A contract states rules for its collection; it is not one of the collection's
artifacts. Validating a collection checks that its `COLLECTION.md` declares
this type but does not validate it as one of the artifacts, and tags never
count it as a member.

## What a contract does

A contract plays three roles. Authors read it before writing in the
collection; collection-conformance reviews judge each artifact against it
([ADR 041](../reference/adr/041-collection-conformance-reviews-use-collection-md-as-the-gate.md)).

1. **Goals.** It says what the collection is for: what kind of contribution
   belongs here, what its scope is, and where nearby content goes instead. A
   reader should be able to decide from this alone whether an artifact
   belongs in the collection.
2. **Quality standards.** It names the quality goal artifacts aim at and the
   tests for it, such as explanatory reach for theory or fidelity and economy
   for reference. It also sets the title and description conventions and any
   attribution or evidence requirements.
3. **Linking.** It defines how artifacts in the collection link out: which
   link labels they may use, to which collections, and for what reader need.
   Search guidance and conventions sit in the body under an "Outbound links"
   heading. Formal footer labels sit in the `outbound-links` frontmatter field
   where the contract declares it (see [Frontmatter](#frontmatter)), and
   otherwise in a table or per-destination blocks in that section.

A contract may also state maintenance rules, such as how artifacts are
revised, retired or moved. Rules about the shape of one kind of artifact
belong in that kind's type spec, not here
([ADR 084](../reference/adr/084-kind-rules-live-in-type-specs-and-operations-in-instructions.md)).

## Authoring outbound-link rules

Name destinations by directory path under `kb/` (e.g. `theory`, preserving subdirectory restrictions like `theory/definitions`) and use the reserved token `external` for targets outside the KB: a URL, or a repository file outside `kb/`. A destination matches whole path components, so `theory/definitions` authorises nothing beside that directory and `theory` does not match `theory-x`. Under `sources`, only a tracked ingest is the destination; a local snapshot never is. For each destination, declare:

1. **Search guidance** — concrete triggers for when `cp-skill-connect` or an author should search that destination (specific enough to bound context, open enough to avoid missing adjacent finds). This stays in the body.
2. **Authorised links.** For formal links, list the labels allowed for this source and destination and the reader need each serves in this pairing. A contract that declares the `outbound-links` field lists its `Relevant Notes` footer labels there and only there, one entry per label; the body keeps the rules a one-line reader need cannot carry. A contract without the field states its labels in the body, as a table or per-destination blocks; writers read either form, but the validator cannot check footers against a body table. Check names against the [shared label catalogue](../reference/link-vocabulary.md#label-catalogue): a listed name keeps its meaning and direction. To express a different relation, define a local label under an unreserved name. A local declaration grants no permission in other collections. For `external`, a collection may also authorise inline citations by stating their permitted purpose and where they may appear. These citations need no formal label.

Unlisted destinations are unauthorized. The wildcard `any` authorizes every destination including `external`; a named `external` entry scopes external links narrowly without making the open web a connect-search surface ([ADR 059](../reference/adr/059-external-is-a-reserved-outbound-destination.md)). State the collection's inline-vs-footer convention: authorised labels govern what a footer link may be called, while footer inclusion remains a separate, selective author judgment unless the contract explicitly declares a checked completeness rule.

## Frontmatter

- `type`: `types/collection-contract.md`.
- `description` (optional): what the collection holds, for agents choosing
  where to read or write.
- `discovery` (optional): guidance for readers searching **this** collection.
  Use `navigation` to explain what titles reveal, where to find other clues
  and how to use local guides. Give rounded estimates in `approximate-files`
  (visible Markdown files, excluding write briefs) and `approximate-title-kb`
  (kilobytes of first H1 titles without paths) when scale affects the choice
  of search. Refresh estimates when growth changes that choice, not after
  every edit. These hints neither grant link permissions nor set search quotas.
- `unquoted-source-limit` (optional): the most distinct tracked sources an
  artifact in the collection may cite without a verified verbatim quotation
  paired to each. Set it where the collection holds its artifacts to a
  one-pass grounding review; `commonplace-validate` then fails every artifact
  over it, whatever its type
  ([ADR 122](../reference/adr/122-collections-set-the-unquoted-source-limit.md)).
  The contract's prose states the authoring conventions that go with it; the
  [validation contract](../reference/validation-contract.md#the-unquoted-source-limit)
  describes what counts and how a source is discharged.
- `outbound-links` (optional): the formal labels permitted under the
  `Relevant Notes` footer. Each entry has exactly a `label`, a non-empty
  `destinations` list and a one-line `reader-need`; a label appears in one
  entry only. Where the field is present it governs and the body repeats no
  label table; `commonplace-validate` warns on a footer entry with no label, an
  undeclared label, or a label at a destination its entry does not list
  ([link permissions](../reference/validation-contract.md#link-permissions)).
  An explicit empty list permits no footer label. Without the field the
  validator does not check the collection's footer labels and prints nothing about it. Labels for another surface,
  such as a lineage footer whose heading supplies the relation, stay in body
  prose. The published contract page renders the field as a table.

The type does not yet require the three roles' sections by name, because
existing contracts title them differently.
