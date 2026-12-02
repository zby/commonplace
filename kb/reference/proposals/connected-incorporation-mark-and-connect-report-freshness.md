---
description: "Proposal: open remainder after connected: and commonplace-note-hash shipped — whether to add a recurring read-only commonplace-task sweep over unmarked and oldest-connected notes"
type: reference/types/design-proposal.md
tags: [context-engineering, kb-maintenance]
---

# Connected incorporation mark and connect-report freshness

Commit `cc4ef8bce` shipped the core `connected: "YYYY-MM-DD"` incorporation mark (across six eligible types, with `connected: false` on eight excluded schemas), the `commonplace-note-hash` digest command, `source_sha256` on `connect-report`, interactive report application in `cp-skill-write`, and rewrite-only clearing. The operator also decided against a systematic one-time backfill (backfilling opportunistically in the background instead). All shipped behavior is now documented in [`commands.md`](../commands.md#commonplace-note-hash), the owning type specs, [`cp-skill-connect`](../../instructions/cp-skill-connect/SKILL.md), and [`cp-skill-write`](../../instructions/cp-skill-write/SKILL.md).

This proposal holds only the **undecided remainder**: whether to add a recurring [`commonplace-task`](../commands.md#commonplace-task) sweep that periodically runs `cp-skill-connect` on unmarked and oldest-`connected:` notes as the KB grows, or rely on on-demand `rg -L '^connected:'` queries.

The intended outcome is keeping the KB's connection graph fresh as new notes arrive without violating `commonplace-task`'s write-scope contract or [ADR 044](../adr/044-user-verification-replaces-global-note-status.md)'s `user-verified` boundary. The explanatory conjecture is that a read-only recurring sweep ordered by missing-then-oldest `connected:` date—paired with a pending-queue progress rule—surfaces high-value refresh batches for human-gated application without unattended library mutations.

## Current state (as of 2026-12-02)

- **Adopted:** commit `cc4ef8bce` shipped `connected: "YYYY-MM-DD"` in `kb/types/note-base.schema.yaml` (documented on the six eligible types: `note`, `definition`, `ingest-report`, `source-review`, `adr`, `design-proposal`; rejected via `connected: false` on `write-brief`, `connect-report`, `review-gate`, `edit-operation`, `generated-index`, `tag-readme`, `vocabulary-ledger`, `instruction`), `commonplace-note-hash` (`src/commonplace/cli/note_hash.py`, reusing `results.note_sha256` over normalized `{title, description, body}` with normalized-LF fallback), `source_sha256` on `connect-report`, interactive connect-report application in `cp-skill-write` Path B, and rewrite-only clearing in `rewrite.py`/`edits.py`/`write-a-rewrite-candidate.md`. Recorded here rather than proposed below.
- **Historical backfill dropped as a systematic migration:** existing notes start unmarked (*no attested incorporation date*, not *"never connected"*) and are connected opportunistically in the background.
- [`commonplace-task`](../commands.md#commonplace-task) (`src/commonplace/lib/tasks.py`) runs unattended runbooks from `kb/tasks/` on the shared live branch with static `## Write scope` path lists and forbids creating or editing any repository file outside `## Write scope`—including gitignored paths under `kb/workflow-state/data/current/connect/`. Both existing runbooks (`review-explanatory-reach.md`, `workshop-dormancy-report.md`) write only to task-owned log files; `kb/work/recurring-task-runner/README.md` excludes tasks that edit library content.
- [ADR 044](../adr/044-user-verification-replaces-global-note-status.md) keeps `user-verified: true` as committed human attestation, removed on substantive body edits unless covered by an explicit human-authorized trivial-change workflow.

## Options (open remainder)

### 1. No recurring sweep (on-demand queries only)

Run no scheduled `kb/tasks/` sweep. Maintainers discover unmarked or stale notes on demand via `rg -L '^connected:'` or by sorting `connected:` dates, and apply reports interactively.

**Operativity path:** none. Zero standing task cost and zero risk of queue buildup, at the cost of graph staleness accumulating between ad hoc sweeps.

### 2. Read-only recurring `commonplace-task` sweep (recommended if periodic refresh is wanted)

Add `kb/tasks/connect-stalest-notes.md` to order eligible notes by *missing `connected:` first, then oldest `connected: "YYYY-MM-DD"`* (first-approximation proxy for KB growth), run `cp-skill-connect` on a bounded batch (e.g., 3–5 notes per run), and append concise triage entries (actionable candidates, newly discovered contradictions, and `.connect.md` report pointers—not full report copies) to `kb/tasks/connect-stalest-notes-log.md` for human-gated application. Never mutate library files or `user-verified: true` notes unattended.

**Operativity path:** add `kb/tasks/connect-stalest-notes.md` and `kb/tasks/connect-stalest-notes-log.md`. Requires solving two `commonplace-task` operational constraints before adoption:
1. **Write-scope authorization:** `tasks.py` forbids writing *any* repository file outside `## Write scope`, even gitignored `kb/workflow-state/data/current/connect/*.connect.md`. The runbook must explicitly include `kb/workflow-state/data/current/connect/` in `## Write scope` (or emit findings without writing connect-report files).
2. **Pending-queue progress rule:** if no operator applies Batch 1 before Run 2 fires, those notes remain unmarked and would be re-selected indefinitely. The runbook must skip notes already listed as pending in `connect-stalest-notes-log.md` whose report `source_sha256` still matches `commonplace-note-hash`.

Reversal deletes the runbook and its log; no library artifact or schema changes.

### 3. Unattended library-mutating connect sweep (included for comparison)

Same scheduling as Option 2, except the `commonplace-task` runbook directly applies `Connections Found` links to target notes and advances `connected: "YYYY-MM-DD"` unattended. Included for comparison rather than as an adoptable candidate.

**Operativity path:** Option 2 plus expanding `commonplace-task` (`src/commonplace/lib/tasks.py` and `kb/work/recurring-task-runner`) to allow dynamic library mutation (requiring worktree isolation or dirty-file skip guards, since static collection-wide `## Write scope` on the live branch forfeits isolation against concurrent sessions), target-only edits (never editing neighbor notes for reverse edges), and a hard prohibition on unattended body edits to `user-verified: true` notes.

## Forces

- **Staleness drift versus standing cost.** As new notes land, older `connected:` neighborhoods age out ([checking retained results trades cost against reliance risk](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md)). A recurring sweep prevents silent drift only if someone actually processes its log; an unread queue wastes tokens.
- **Unattended mutation versus human attestation and task isolation.** `commonplace-task` runs on the shared live branch without worktrees and excludes library edits; ADR 044 forbids silently revoking or preserving stale `user-verified: true` on substantive link additions. Keeping the sweep read-only (Option 2) fits both contracts while keeping `connect-stalest-notes-log.md` compact.
- **Date as a first approximation.** Ordering by `connected:` date approximates how much the KB has grown since last connection; weighting by post-date collection growth is a simple refinement when git is available.

## Free choices

- Batch size and cadence for `kb/tasks/connect-stalest-notes.md`.
- Whether ordering uses `connected:` date alone or weights by collection growth since `connected:`.
- Which eligible collections the sweep covers (`kb/theory/` only, or also `kb/reference/` and `kb/notes/`).

## Feasibility and commitment scope

Option 2 adds only one runbook and one log under `kb/tasks/` using shipped `commonplace-task`, `cp-skill-connect`, and `commonplace-note-hash`. Commitment scope is minimal and reversal deletes two files.

## Adoption criteria

- **Two-consecutive-runs progress test (Option 2):** run **two consecutive `commonplace-task` batches with no intervening human action** and verify that both runs pass `tasks.py` write-scope checks (including `kb/workflow-state/data/current/connect/`), preserve pending reports, keep log entries compact (actionable candidates + report pointers), flag `user-verified: true` targets without mutating library files, and advance to a **different** set of eligible notes on the second run.
- **Operator pull-through check:** confirm that the operator actually consumes the logged batches (if the log goes unread, fall back to Option 1).

---

Relevant Notes:

- [ADR 143: Split authoring into write, edit, and revise with connect marks](../adr/143-split-authoring-into-write-edit-and-revise-with-connect-marks.md) — decided-by: adopts the `cc4ef8bce` `connected:` mark, `commonplace-note-hash`, and `write`/`edit`/`revise` split, leaving only the recurring sweep open here
- [Periodic connect-report mining](./periodic-connect-report-mining.md) — compares-with: mines existing connect reports for cross-note themes; Option 2 schedules per-note connect refreshes as the KB grows
- [ADR 044: User verification replaces global note status](../adr/044-user-verification-replaces-global-note-status.md) — decided-by: protects `user-verified: true` notes against unattended body link edits
- [Checking retained results trades cost against reliance risk](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md) — rests-on: governs trading sweep cadence against neighborhood staleness
- [Connect](../../instructions/cp-skill-connect/SKILL.md) — procedure: read-only discovery skill invoked by Option 2
- [Commands](../commands.md) — operates-on: documents shipped `commonplace-note-hash`, `commonplace-task`, and `commonplace-revise`
