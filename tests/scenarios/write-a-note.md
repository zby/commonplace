---
description: Cost of writing a new claim-bearing note with pre-write orientation
type: scenario
frequency: common
---

# Write a new note

The user commissions a new substantive theory note. The default path assumes the claim is settled and fresh orientation is needed. The writer commissions a read-only reporter before drafting and uses its findings when deciding whether to proceed.

## Forks

### Fork 1 — orchestrator (main session)

| load | kind | source | hops |
|---|---|---|---|
| routing and active vocabulary | overhead | `AGENTS.md` | 0 |
| user’s request | content | already in session | 0 |

### Fork 2 — cp-skill-write (writer)

| load | kind | source | hops |
|---|---|---|---|
| writing procedure | overhead | `kb/instructions/cp-skill-write/SKILL.md` | 0 |
| target collection contract | overhead | `kb/theory/COLLECTION.md` in the checkout example | 1 |
| note type | overhead | `kb/types/note.md` | 1 |
| source guard, when triggered | overhead | `kb/instructions/guard-named-source-dependencies.md` | 1 |
| request and named sources | content | request in context, source reads as needed | 0-2 |
| orientation report, when used | overhead | returned or supplied report text | 0 |
| matched passages reopened to resolve ambiguity | content | variable | 0-2 |
| validation after saving | overhead | `commonplace-validate` output | 1 |

Charge conditional rows only when they apply. An injected report costs its text length at zero read hops. Charge the reporter procedure in the writer too if the writer opens it to prepare the handoff.

### Fork 3 — orientation reporter (fresh search only)

| load | kind | source | hops |
|---|---|---|---|
| settled claim, scope, premises and kind of change | content | writer’s handoff, injected | 0 |
| reporter procedure | overhead | `kb/instructions/orient-before-writing.md` | 1 |
| all claim titles in the target collection | overhead | title listing from the procedure’s first `rg` command, run against `kb/theory/` | 1 |
| concept searches and candidate path lookups | overhead | scoped `rg` results and relevant tag heads | 1-3 |
| passages and authority of candidate notes | content | variable, use the bodies actually opened | 1-3 |

Measure the title listing’s output bytes. Repeat the listing for each additional collection implicated by the search. Count extra reads if output needs batching. The ranges illustrate a bounded search. Use actual reads when evaluating a trace.

### Fork 4 — cp-skill-connect (optional follow-up)

| load | kind | source | hops |
|---|---|---|---|
| connection procedure | overhead | `kb/instructions/cp-skill-connect/SKILL.md` | 0 |
| source-collection linking rules | overhead | `kb/theory/COLLECTION.md` | 1 |
| curated heads + scoped `rg` description listings per authorized destination | overhead | destination `README.md` / tag indexes + `rg` listings | 5 |
| the saved note | content | variable | 1 |
| candidate notes (body search, tag traversal, reverse-edge) | content | variable | 2-5 |

If connect runs, it reads the source contract and uses its search guidance to prospect permitted local destinations. The number of destination reads depends on that contract; the table illustrates five.

## Variants

**Fresh orientation.** Count Forks 1–3 for the write. The title scan and concept search also check whether another note already covers the contribution.

**Caller-supplied orientation.** Reuse a report covering the settled claim, scope and key attributions that scanned the target collection. Include its bytes in the writer’s context. Count its production once if the caller commissioned it during this write. A report already available at the start adds no new search.

**Exempt captures.** For unstructured text, a write brief, or a trivial index or stub, omit the reporter and report loads. Charge the writer one targeted title-term search in the collection and use the applicable type contract.

**Self-orientation.** When the writer performs the fresh search itself, move the reporter’s procedure, searches and candidate reads into Fork 2. Omit the separate handoff and returned report. This changes which context must fit the search.

Use the evaluator’s `agents_per_fork` setting for root instructions. Report gross overhead across the active forks and the heaviest single fork’s net load. Add Fork 4 only when post-write link discovery runs.

In an installed project, use its root instructions and target collection contract. Resolve the writer skill, reporter procedure and global type spec through `.commonplace/library.md`. Scan the project’s target collection.
