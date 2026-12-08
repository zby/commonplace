---
description: "Procedure parameters, outputs, and reference slots introduce variables over documents, distinguishing portable checkable value invariants from directory placement, subject tags, and call preconditions."
type: types/note.md
traits: [title-as-claim]
tags: [type-system, document-system]
---

# Document types state value invariants for procedure parameters

In programming languages, values flow constantly through local variables, parameters, return values, and record fields. Because a variable binds different values across calls, a value's type is visibly distinct from the module or container currently holding it.

In a file-based knowledge base, when durable documents sit at fixed paths and are inspected at rest, three classifications attach to the same file and can look interchangeable: where the file is stored (its directory or [collection](../reference/definitions/collection.md)), what subject it discusses (its tags), and what contract it satisfies as a document (its type). When every decision lives in a `decisions/` directory and stays there, declaring a separate decision type looks like duplicate bookkeeping.

Variables over documents appear whenever a slot can bind different files—most visibly at procedure parameters and outputs, since [instructions act as callables over documents](./instructions-are-typed-callables.md), and likewise in staged workflow candidates and typed reference fields (such as a document's pointer to a companion brief). Across those bindings, a **document type** states the checkable invariant on a document value that producers establish and consuming procedures rely on.

## Checkability separates value invariants from decoration

A parameter type does work only when the invariant it promises can be checked on the argument and relied on by the procedure's body. A label that asserts nothing checkable about the document gives neither a script nor an agent anything to require or reject.

A document type contract can combine two kinds of check across [representational forms](./definitions/representational-form.md)—how content is encoded and held to consequences on a consumption path:

- **Symbolic checks** hold localized fields, headings, links, and controlled values to a deterministic schema or validator rule. A missing required section or malformed field is a mechanical validation failure.
- **Natural-language checks** state content obligations that require judgment—for example, whether an evidence section actually argues from cited material or whether a definition states exclusions rather than a technique manual—and are applied by authors and semantic conformance review, as in the [text testing pyramid](./automated-tests-for-text.md).

Because natural-language clauses retain interpretive latitude, declaring a type has the same boundary as [selecting an LLM output](./selecting-an-llm-output-fixes-a-result-not-its-interpretation.md): the declaration fixes which contract downstream tools and reviewers apply, without making its natural-language requirements unambiguous. A document that passes schema validation while violating its type's prose contract has a semantic conformance defect rather than a structural validation error.

## Parameters separate types from directories, tags, and call preconditions

Holding a procedure's accepted arguments fixed exposes why directories, subject tags, and call-time guards do different jobs from a document type:

- **Directories govern locations, not values in flight.** As [directory placement is total while frontmatter classification is partial](./directory-placement-is-total-frontmatter-classification-is-partial.md) shows, canonical paths partition physical storage and attach local neighborhoods and collection rules before validation runs. A static corpus can spend a directory level on document shape, which is why directories and types look redundant at rest. Once a procedure binds a candidate staged in a workshop or workflow run directory—or accepts an artifact kind such as a vocabulary definition that can live in more than one collection—location changes while the required value invariant stays fixed. A document type travels with the value across bindings.
- **Subject tags classify aboutness, not inhabitation.** Governed tags can carry their own reviewable inclusion rules, so checkability alone does not separate tags from types. The difference is what the predicate ranges over. A subject tag says what a document is *about*, and heterogeneous artifacts—a claim note, a decision record, a standing question, and a source ingest—can all substantively address the same topic. Passing a note *about* connection reports to a procedure expecting a connection report is a type error: topical fit gives the caller no basis for expecting candidate link sections. Labels such as `design` in a design knowledge base belong to tags rather than types for this reason—they support topical selection, not expectations about what fields, sections, or commitments the document supplies.
- **Target- and state-dependent call checks are not document types.** A parameter's type states what holds of one document value across calls; a call can also require relations to other arguments or current workspace state. In Commonplace's connect-report application procedure, for example, a conforming `types/connect-report.md` document carries candidate link sections, a `source` path, and a `source_sha256` content digest. A valid connect report written for note A remains a connect report when passed alongside note B, or after note A is edited. Checking that `source` names the target argument and that `source_sha256` matches `commonplace-note-hash` on the current target is a precondition on the call, not a narrower document type.

## Scope

- **Multiple types on one value.** One document may satisfy independent invariants for several procedures even when an exclusive `type` field records only one; supporting independent procedure families without false choices requires subtyping or additional type-like markers, without changing what a document type is.
- **Other roles and minimal base types.** Parameter invariants explain what distinguishes a document type from location, topic, and call guards; they are not the only benefit of typed templates, which also guide writing and human review ([why notes have types](./why-notes-have-types.md)). A minimal base type (such as Commonplace's `types/note.md`) states only baseline metadata invariants—a resolved type pointer and a discriminating retrieval description—leaving stronger procedure-specific invariants to narrower types.
- **Collection-scoped types.** Restricting where a type may reside durably (such as a collection-local type in Commonplace) limits permanent placement without turning the type into a directory rule: the invariant still attaches to the value across collection subdirectories, pre-publication staging trees, and procedure calls.

---

Relevant Notes:

- [Instructions are typed callables with document type signatures](./instructions-are-typed-callables.md) — grounds: establishes that natural-language procedures can declare checkable document input and output interfaces without becoming deterministic functions
- [Directory placement is total, frontmatter classification is partial](./directory-placement-is-total-frontmatter-classification-is-partial.md) — grounds: establishes which pre-validation coverage and neighborhood guarantees canonical paths supply that portable declared types do not
- [Verification needs a typed target before it needs an oracle](./verification-needs-a-typed-target-before-it-needs-an-oracle.md) — extends: develops the unary verification case where reusable checks over future instances require a legible target class before an oracle
- [Automated tests for text](./automated-tests-for-text.md) — grounds: deterministic validation and semantic rubric review supply the mechanical and judgment-based checks for a document contract's structural and content obligations
- [Selecting an LLM output fixes a result, not its interpretation](./selecting-an-llm-output-fixes-a-result-not-its-interpretation.md) — grounds: declaring a type selects the operative downstream contract without removing interpretive latitude from its natural-language clauses
- [Collections and types](../reference/collections-and-types.md) — see-also: Commonplace's path-valued type contracts and staging exceptions illustrate portable value invariants composed with location-bound collection rules
- [110 — Every analysis output has a type](../reference/adr/110-every-analysis-output-has-a-type.md) — abstracted-from: generalizes Commonplace's split between document-level type contracts and run-specific call facts checked in code
