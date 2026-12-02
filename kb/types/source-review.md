---
type: types/type-spec.md
name: source-review
description: Structured extraction and relevance review for an external source
schema: ./source-review.schema.yaml
---

# Source review

## Authoring Instructions

Use `source-review` when you want a structured extraction from an external source.

- Choose it over `snapshot` when you are authoring analysis rather than preserving a captured source verbatim; choose it over `ingest-report` when the artifact should stand as a structured review instead of a snapshot-adjacent connection report.
- `Key Points` should summarize what the source says in neutral terms before adding your judgment.
- `Relevance to the KB` should explain what the source changes for the current knowledge base: what it supports, challenges, or suggests borrowing.
- `Open Questions` should only contain unresolved follow-up questions. Omit the section if there are none.

## Frontmatter

| Field | Required | Use |
|---|---:|---|
| `description` | Yes | Retrieval description for what the source review extracts and why it matters. |
| `type` | Yes | `types/source-review.md`. |
| `tags` | No | Navigation tags for the reviewed source or the claims it supports. |
| `user-verified` | No | Optional explicit human attestation; creation and source review do not add it automatically. |
| `connected` | No | Date of an attested decision about what to incorporate from a connect report. |

## Connect report incorporation

`connected: "YYYY-MM-DD"` records the date an agent or operator reviewed a connect report for this artifact and decided what to incorporate, even if they added nothing. Omission means only that no incorporation date is attested. The mark does not establish that connections are current, and validation does not tie it to a report.

Leave the field unset on creation. Report generation and a reverse link added to a neighbor do not warrant stamping the source or neighbor, respectively. Preserve the mark on local or claim-preserving edits, including ordinary simplification passes. Remove it on major scope changes or ground-up rewrites.

## Template

```markdown
---
description: ""
type: types/source-review.md
tags: []
---

# {source title or key claim}

**Source:** {URL or citation}

## Key Points

- {Neutral summary}

## Relevance to the KB

{KB relevance}

## Open Questions

- {Unresolved questions — omit section if none}
```
