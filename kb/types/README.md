# Types

Global structural contracts used across Commonplace collections. A type-spec document tells authors and readers what an artifact of that type contains; its sibling schema enforces the deterministic part of the contract. Typed artifacts store the path to their contract under a KB root in the `type:` frontmatter field, such as `type: types/note.md`.

## Authored artifact types

- [Note](./note.md) — the base structured knowledge artifact
- [Instruction](./instruction.md) — procedures, skills, prompts, and work packets
- [Definition](./definition.md) — operational vocabulary definitions
- [Vocabulary ledger](./vocabulary-ledger.md) — a compact lookup table for recorded collisions or candidate unifications
- [Review gate](./review-gate.md) — one judgment-based quality criterion
- [Review result](./review-result.md) — one gate, conformance or critique assessment with retained execution evidence
- [Edit operation](./edit-operation.md) — one named edit of one note text, run alone by `commonplace-revise try`
- [Edit result](./edit-result.md) — one run of an edit operation: changed, unchanged, proposed or problem, with retained execution evidence
- [Answers](./answers.md) — the operator's decision on each item of one question file, bound to the question by hash
- [Collection triage report](./collection-triage-report.md) — read-only maintenance triage report for a KB collection, separating verbatim automatic edits from judgment-requiring dispositions
- [Tag README](./tag-readme.md) — a tag's curated landing page at `kb/tags/<tag>-README.md`, with optional validated marks
- [Collection contract](./collection-contract.md) — a collection's `COLLECTION.md`, with its goals, linking rules and optional controls

## Type-system contracts

- [Type spec](./type-spec.md) — the contract that type-spec documents themselves follow
- [Generated index](./generated-index.md) — build-time directory listings; never an authored landing page
- [Text](./text.md) — the implicit no-frontmatter case, not a selectable `type:` value

Collection-specific types live under their owning collection's `types/` directory. See [Collections and types](../reference/collections-and-types.md) for how artifacts use global and collection-local specs and how their paths resolve.
