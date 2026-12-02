---
description: One worked recipe for onboarding an operator who wants to build a personal Second Brain on top of Commonplace. Use as a starting template, not the canonical path.
type: types/instruction.md
---

# Example: Onboard a Second Brain on Commonplace

This is one opinionated recipe for turning a fresh `commonplace-init` workspace into a personal Second Brain — a knowledge base shaped around a specific operator, their projects, and their context.

It is **not** the canonical Commonplace onboarding. Phases 1–3 use only Commonplace primitives (collections, local text contracts, note types, context summaries, the connect/validate skills). Phases 4–5 add Claude Code harness extensions (hooks, custom skills) that sit *alongside* Commonplace — adopt or skip them independently.

Treat each phase as a gate: confirm it works before moving on. If a step fails, propose two alternatives rather than retrying.

## Prerequisites

- A workspace initialised by `commonplace-init` (ships `kb/notes/`, `kb/reference/`, `kb/instructions/`, and the `cp-skill-*` family).
- `rg` available for fast local search. No semantic-search service is required; the baseline is generated indexes plus keyword search.
- The operator available for an interview (Phase 1 is conversational, not a form).

Read `CLAUDE.md`, `kb/notes/COLLECTION.md`, and `kb/instructions/COLLECTION.md` before starting so the routing and local contract vocabulary is loaded. Read `.commonplace/library.md` for the installed library root; `<library>` below means that root, not a project directory. The library's `theory/` does not rename the project's Notes collection.

## Phase 1 — Profile and collection design

### 1a. Profile the operator

Interview the operator with 5–7 conversational questions covering: role and day-to-day work, what they're optimising for this year, real working style (tools they actually use, not aspirational), growth edges and recurring feedback, and what they care about outside work.

Write the result to `kb/notes/me.md` as a plain note (`type: types/note.md`) or frontmatter-free `text` — `me.md` is descriptive about a person, so a note with no claim title is fine; leave `user-verified` absent.

Run `/cp-skill-connect kb/notes/me.md` to surface candidate links. With operator approval, ask `/cp-skill-write kb/notes/me.md` to apply that report. A decision to add no links is valid.

### 1b. Design new collections

`commonplace-init` seeds three knowledge collections with ready-to-use contracts, plus operating collections for sources, reports, and work:

| Path | Starting purpose |
|---|---|
| `kb/notes/` | claims, mechanisms, definitions, and synthesis about the project's domain |
| `kb/reference/` | faithful, economical accounts of the system the project ships |
| `kb/instructions/` | executable procedures, skills, and operational rules |

A Second Brain usually needs more. Interview the operator about what else they want to capture. Common candidates (ask, don't assume):

- Journal/log — what happened and what was noticed
- People/contacts — relationship context
- Project notes — durable project knowledge, plus a workshop layer for in-flight work
- Evaluations — pitches, tools, and opportunities judged against explicit criteria
- Condensed context — strategic, role, or historical summaries
- Personal reference — the operator's own systems, separate from Commonplace's
- Personal instructions — the operator's own procedures, separate from Commonplace's

For each agreed collection:

1. Decide whether it is a library collection (value accumulates) or workshop material (value is consumed). In-flight project work belongs in `kb/work/<project-name>/`, not in a long-lived collection. See `<library>/theory/a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md`.
2. For each library collection, run `/cp-skill-add-collection` with its name and the agreed purpose. It writes the `COLLECTION.md` and landing, records the tag assignment policy and adds the routing row, and validates the result. For outbound linking conventions beyond the labels the project already uses, see `<library>/reference/link-vocabulary.md` for the catalogue and ADRs 019 and 059 for the architecture.

The write and connect skills read each new `COLLECTION.md` directly — there is no compile step to run after editing.

**Verify Phase 1**: every new collection has a `COLLECTION.md` whose intended contribution and quality goal an agent could state without re-reading. The routing table in `CLAUDE.md` mentions every collection. `me.md` exists and validates. Tell the operator which links the report suggested and which, if any, were added.

## Phase 2 — Populate the knowledge base

Bulk-import the operator's existing material into the collections designed in Phase 1.

1. Ask where documents live: Google Docs, Notion exports, local files, web pages, GitHub issues, X threads.
2. Route each document to the collection whose purpose and intended contribution match it. A pitch deck evaluation belongs where judgments against criteria are retained; a meeting transcript belongs where faithful records are retained; a project status document belongs where current project state is retained. The routing table in `CLAUDE.md` is the source of truth.
3. For web sources, use `/cp-skill-snapshot-web <url>`. For local files, place them in the right collection and run `/cp-skill-ingest <path>` to classify and connect.
4. Test together. Ask the operator for three things they remember working on. Search the KB with generated indexes, `rg` over descriptions, and `rg` over note bodies. If recall is poor, improve descriptions, tags, and index membership before moving on.

**Verify Phase 2**: at least one note in each populated collection passes `commonplace-validate`. The operator can find at least 80% of the things they remember via generated indexes and `rg`.

## Phase 3 — Condense context summaries

Phase 3 is directed compression: condensing source material into summaries whose purpose is the capacity change they produce in the consuming agent. The consumer here is *every future Claude Code session* on this workspace — the summaries should let it act competently with bounded context.

In the context collection designed in Phase 1 (commonly `kb/context/`), write:

- `strategic-context.md` — what the operator is trying to accomplish across projects, and why
- `role-context.md` — responsibilities and how multiple roles fit together
- `historical-context.md` — key decisions, pivots, lessons
- `personal-growth.md` — patterns in feedback and coaching themes

For each note, follow the standard Commonplace content workflow:

1. Search first with generated indexes, tag indexes, and `rg` over descriptions and note bodies. Run at least 10 distinct query/read passes that mix exact terms, synonyms, named projects, and mechanism vocabulary.
2. Read the target collection's `COLLECTION.md` before writing.
3. Use `/cp-skill-write` with the appropriate type.
4. Cite source notes with Markdown links and the link semantics authorized for the source and destination collections (`evidenced-by` / `is-evidence-for`, `derived-from`, `since`, `because` — see each `COLLECTION.md`).
5. Flag inferences explicitly. Do not blur quotation and synthesis.
6. Run `commonplace-validate <note>` before considering it done.

**Verify Phase 3**: each summary cites ≥5 source notes, validates clean, and a
fresh read-only worker receiving ambient project instructions plus only that
summary and `me.md` as task evidence can answer “what is this operator trying
to do” coherently without opening another file.

---

## Harness-level extensions (optional)

The remaining phases are **not** Commonplace methodology. They wire the KB into the Claude Code harness — useful, but a different layer. Skip them if you want a pure Commonplace setup.

## Phase 4 — Automatic context injection (Claude Code only)

Add a `UserPromptSubmit` hook that enriches every prompt with relevant KB context.

1. Create `~/.claude/hooks/context-enrichment.sh` that:
   - Extracts key terms from the prompt.
   - Runs `rg` against `kb/` descriptions and note bodies.
   - Returns top results inside a `<context>` block.
   - Times out at 2 seconds — kill any search that runs longer.
2. Register it in `~/.claude/settings.local.json` under `hooks.UserPromptSubmit`.
3. Test by typing a deliberately under-specified prompt about something in the KB. Confirm the hook injected useful context.

If the hook is slow or noisy, prefer turning it off over tuning it for hours — context engineering at the harness level is a separate research problem.

## Phase 5 — Learning loops (Claude Code only)

Three feedback loops, separately useful:

**Per-session** — `.claude/skills/learn/SKILL.md`: at session end, review the conversation for mistakes, surprises, and validated approaches. Update `CLAUDE.md` with new tool gotchas or workflow preferences. Save genuinely-new context to memory files. Bias toward brevity.

**Per-day** — `.claude/scripts/morning-brief.sh`: list KB notes touched yesterday (`git log --since`), surface unconnected notes and pending items in `kb/work/`, run `commonplace-validate` on the changed set, output a 2-minute brief.

**Per-month** — `.claude/skills/retro/SKILL.md`: ask what was attempted, how it went, what patterns emerged. Search the KB for notes created or modified this month. Update the Phase 3 context summaries with anything that shifted. Append a monthly entry to a retro log under `kb/work/retros/`.

## Verify the whole onboarding

- Every new collection has a valid `COLLECTION.md` and appears in the `CLAUDE.md` routing table.
- `commonplace-validate` passes on a sampled note from each collection.
- The operator can ask a fresh Claude Code session a project-specific question and get an answer grounded in their KB, not invented.

## What this recipe is NOT

- The canonical Commonplace onboarding. Commonplace itself does not require a profile, context summaries, hooks, or learning loops.
- A spec for Phases 4–5. The hook and skill bodies sketched there are illustrative; treat them as prompts for design, not finished code.
- A justification of *why* these choices work. The reasoning lives in the methodology notes under `<library>/theory/` (context summaries, collection boundaries, workshop layer). This file is execution-only.
