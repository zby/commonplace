---
type: types/type-spec.md
name: note
description: Base structured document type for transferable KB notes with optional committed human verification
schema: ./note.schema.yaml
---

# Note

Use `note` for transferable KB claims, observations, and theory that are worth preserving beyond the current task. A note is a structured markdown artifact with YAML frontmatter, a prose title, and enough body context for an agent to decide how to use it.

## Frontmatter

| Field | Required | Use |
|---|---:|---|
| `type` | Yes | `types/note.md` |
| `description` | Yes | Discriminating retrieval filter, not a summary. |
| `traits` | No | Independently checkable review expectations. |
| `tags` | No | Navigation tags used by indexes. |
| `user-verified` | No | May only be `true`; records explicit human attestation to the current substantive contents. |
| `connected` | No | Date of an attested decision about what to incorporate from a connect report. |

## Connect report incorporation

`connected: "YYYY-MM-DD"` records the date an agent or operator reviewed a connect report for this artifact and decided what to incorporate, even if they added nothing. Omission means only that no incorporation date is attested. The mark does not establish that connections are current, and validation does not tie it to a report.

Leave the field unset on creation. Report generation and a reverse link added to a neighbor do not warrant stamping the source or neighbor, respectively. Preserve the mark on local or claim-preserving edits, including ordinary simplification passes. Remove it on major scope changes or ground-up rewrites.

## Description

The description should answer "why this document?" for a future retrieval decision. It should distinguish the note from nearby notes and usually fit in one sentence.

## User verification

`user-verified: true` means a human user explicitly attests that the artifact's current substantive contents have been verified. Absence means only that there is no current user attestation; it says nothing about truth, maturity, currency, or review history.

Creation, conversion, deterministic validation, and semantic review do not confer human verification; their outputs must not carry a newly granted `user-verified` field. After a substantive edit, the field must be absent until a human explicitly verifies the revised contents. An existing attestation remains valid across a mechanical change only when that change is covered by an explicit human-approved trivial-change workflow.

## Traits

Traits route semantic review. They do not change structural validation.

| Trait | What it asserts |
|---|---|
| `title-as-claim` | The title is a proposition that can be true or false. |
| `title-as-recommendation` | The title advises a concrete choice for a purpose the note explains. |
| `definition` | The note pins a term's operational meaning. |
| `has-comparison` | The note compares alternatives. |
| `has-external-sources` | The note cites material outside the project. |
| `has-implementation` | The note includes implementation sketches or code-facing detail. |
| `synthesis` | The note composes multiple cited claims into a unified argument; cite as a unit and expect inline restatement. Waives the default body-composability rule. |

## Writing Shape

- Use the title as the strongest compressed handle for the note.
- Put the main claim or mechanism near the top.
- Choose at most one title trait according to what the title asks readers to accept. Use `title-as-recommendation` when it asks them to adopt a practice or perspective.
- Give each substantive recommendation an explicit basis in claims stated here or in linked material. Show how the action serves the goal under the relevant conditions. A shared argument or worked example can support several steps. The reasoning can precede or follow the advice.
- Link to adjacent notes where the relationship helps traversal.
- Keep design rationale in notes; keep imperative procedure in instructions.
- State the claim's limits under their own heading (`## Scope`): assumptions, applicability conditions, known failure cases. A limit with its own section can be narrowed by a rescoping edit without rewriting the claim, and the review gates that test scope look for it. Omit the section when no limit is known. `structured-claim` notes use `## Caveats` for the same role.

## Template

```markdown
---
description: ""
type: types/note.md
traits: []
tags: []
---

# {prose-as-title — a proposition, not a topic label}

{Your analysis, reasoning, or exploration. Freeform.}

## Scope

- {Assumptions, applicability conditions, known failure cases — omit section if none}

## Open Questions

- {Unresolved points worth tracking — omit section if none}

---

Relevant Notes:

- [related-note](./related-note.md) — how it relates
```

---

Relevant Notes:

- [text](./text.md) - implicit no-frontmatter capture state that can be promoted to a note
- [Document types state value invariants for procedure parameters](../theory/document-types-state-value-invariants-for-procedure-parameters.md) - design rationale for checkable types
