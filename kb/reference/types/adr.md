---
type: types/type-spec.md
name: adr
description: Architecture decision record for implemented system decisions
schema: ./adr.schema.yaml
---

# ADR

## Authoring Instructions

Use an ADR for a concrete architectural decision that has been made and implemented — accepted, superseded, or deprecated. A decision still under consideration is not an ADR; it stays in the workshop layer (`kb/work/`) until decided.

## Frontmatter

| Field | Required | Use |
|---|---:|---|
| `description` | Yes | Discriminating retrieval description for the decision record. |
| `type` | Yes | `reference/types/adr.md`. |
| `tags` | No | Navigation tags, usually empty for ADRs. |
| `status` | No | Decision lifecycle: `accepted`, `superseded`, or `deprecated`. |
| `connected` | No | Date of an attested decision about what to incorporate from a connect report. |

- The title should start with the numeric ADR prefix used in this collection, then a short decision label. Assign the next ADR number above the highest number across both `kb/reference/adr/` and `kb/reference/adr/superseded/`. The label states the decision, not only its topic, and names the subsystem it decides, because the filename is derived from the title and one listing of `kb/reference/adr/` is the index of accepted ADRs. When that listing no longer returns whole in one tool call, decide which further navigation helper to add.
- `Status` records the decision lifecycle, not the note-writing status.
- `Date` is the decision date.
- `Context` explains the pressure or problem that forces a choice.
- `Decision` states the actual choice, not the surrounding debate.
- `Consequences` should name what becomes easier, harder, riskier, or no longer possible as a result, and — in its own paragraph — where the decision stops applying: the conditions outside which it has not been tested or should not be extended. A limit stated separately can be narrowed by a later revision without reopening the decision.
- For decisions dated 2026-07-25 or later, the ADR must carry a `## Considered alternatives` section: the options weighed and why each lost, the forces that decided, and any free choices resolved or deliberately left open. A commitment recorded without its alternatives cannot be audited or revisited — and once the design work behind it is archived, the ADR is the only frontier carrier of that reasoning ([ADR 056](../adr/056-adopted-and-retired-proposals-archive-out-of-the-frontier.md)). Compress: a paragraph per option, not the option's full text. "None developed" is admissible content and is itself information about how the decision was reached. ADRs dated earlier predate this requirement and are not retrofitted; 044 and 045 were retrofitted as ADR 056's worked cases.
- An ADR retains what revising the decision needs and leaves the change narrative to git ([ADR 074](../adr/074-git-is-the-change-history-layer.md)). Context states the forces that would recur if the decision were reverted, not the before-state as a diff. Do not record migration steps, inventories of files touched, implementation details recoverable from `src/commonplace/`, or which documents were edited to match; those are in the implementing commits. A revised or superseding ADR must account for decision-relevant evidence and reasoning retained in its implementation history, including measurements that support or limit the decision. For example, `git log --grep='ADR 0NN'` can help locate implementing and subsequent change commits; a shallow clone may require fetching earlier history.
- **Amend or supersede.** The `Decision` section must be readable alone as the current decision. When a change leaves the decision's central rule intact and alters only a detail, a scope limit, or a consequence, amend the ADR in place: edit the text and leave the change narrative to git. When the central rule or its boundary test changes, write a new ADR that restates whatever still holds, set the old ADR's `status` to `superseded`, and link the pair with `supersedes` / `superseded-by`, then move the old ADR into `kb/reference/adr/superseded/` in a separate pure `commonplace-relocate-note` commit ([ADR 145](../adr/145-superseded-adrs-move-to-adr-superseded.md)). Do not leave an "amended by" notice above `Decision` text that the amending ADR contradicts: a reader who needs a second ADR to know what the first currently decides is reading a superseded record. ADRs that already carry such notices are not retrofitted; replace one when its decision is next revised.
- For decisions dated 2026-07-24 or later, the ADR must also name the decision's operativity path: what consumes the changed organization, through which channel, and with what force — in `Consequences`, or in `Decision` when the path is itself part of the choice. A decision without a named consumer is recorded but inert, and the record is where that should become visible. ADRs dated earlier predate this requirement and are not retrofitted. When the decision changes a form, identity, layout, or rule that more than one kind of consumer reads, work through [change a contract that several consumers read](../../instructions/change-a-contract-that-several-consumers-read.md) before implementing it; the operativity path then names the consumer classes that procedure inventoried.

## Connect report incorporation

`connected: "YYYY-MM-DD"` records the date an agent or operator reviewed a connect report for this artifact and decided what to incorporate, even if they added nothing. Omission means only that no incorporation date is attested. The mark does not establish that connections are current, and validation does not tie it to a report.

Leave the field unset on creation. Report generation and a reverse link added to a neighbor do not warrant stamping the source or neighbor, respectively. Preserve the mark on local or claim-preserving edits, including ordinary simplification passes. Remove it on major scope changes or ground-up rewrites.

## Template

```markdown
---
description: Template for architecture decision records — implemented decisions with Context, Decision, Considered alternatives, and Consequences sections
type: reference/types/adr.md
tags: []
status: accepted
---

# {NNN}-{decision-title}

**Status:** {accepted | superseded | deprecated}
**Date:** {YYYY-MM-DD}

## Context

{Context}

## Decision

{Decision}

## Considered alternatives

{Options weighed and why each lost; the deciding forces; free choices resolved or left open}

## Consequences

{Consequences}
```

---

Relevant Notes:

- [Operative change](../../theory/definitions/operative-change.md) — rests-on: the operativity-path requirement — a decided change reaches later behavior only through a consumer, channel, and force
- [Where change candidates come from in Commonplace](../case-studies/where-change-candidates-come-from-in-commonplace.md) — evidenced-by: instrumented ADRs are the ongoing evidence stream for how the system's organization actually changes
