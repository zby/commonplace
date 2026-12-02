---
description: "Proposal: add an optional connected: date mark to track incorporated connect reports, add source_sha256 to connect reports, backfill existing notes, and surface stalest notes via a read-only recurring task"
type: reference/types/design-proposal.md
tags: [context-engineering, kb-maintenance]
---

# Connected incorporation mark and connect-report freshness

[`cp-skill-connect`](../../instructions/cp-skill-connect/SKILL.md) writes discovery reports under `kb/workflow-state/data/current/connect/`, which is gitignored and machine-local. Today, neither a human nor a revising agent can tell from a tracked KB note whether a connect report was ever **incorporated** into it (versus merely generated and left unread, or never run at all)—nor can it tell whether an unapplied `*.connect.md` file on disk still matches the note's current text after a later reshape or rewrite. As the KB grows, older notes also accumulate missed connections with no portable key to schedule refresh passes.

This prerequisite proposal can ship independently of any `cp-skill-write` / `cp-skill-revise` skill reorganization. It introduces four pieces:

1. **An optional `connected: "YYYY-MM-DD"` frontmatter field** on link-bearing artifact types (not on `note-base`, so `write-brief` and operational types exclude it), attesting that a `cp-skill-connect` report was reviewed and incorporated into the artifact as of that date—including an explicit zero-link disposition.
2. **A `source_sha256` field on `connect-report`** so any consumer can distinguish a fresh unapplied connect report from a stale pre-reshape or pre-rewrite report on disk.
3. **A one-time migration workflow** that backfills `connected: "YYYY-MM-DD"` only where historical connect incorporation is verified in git history (with no subsequent rewrite), leaving unverifiable notes unmarked.
4. **A read-only recurring `commonplace-task` runbook** that runs `cp-skill-connect` on the stalest/unmarked notes and logs candidate incorporations and newly discovered contradictions to a task-owned log for human-gated batch application—preserving `commonplace-task`'s non-library-mutation contract and [ADR 044](../adr/044-user-verification-replaces-global-note-status.md)'s `user-verified` boundary.

The intended outcome is a portable, low-noise signal separating incorporated connect passes from unread discovery reports, reliable stale-report detection after edits/rewrites, and a priority-ordered connect-refresh queue without adding a freshness database. The explanatory conjecture is that a committed incorporation date plus report-side `source_sha256` supplies the exact provenance missing from local connect reports while keeping frontmatter churn and review-freshness invalidation minimal.

## Current state (as of 2026-12-02)

- [`cp-skill-connect`](../../instructions/cp-skill-connect/SKILL.md) is strictly read-only on library files and writes gitignored, machine-local reports carrying `source` and `date: "YYYY-MM-DD"` (no `source_sha256`) under `kb/workflow-state/data/current/connect/<collection>/`. In this checkout, 893 `*.connect.md` reports exist on disk: 10 under `kb/workflow-state/data/current/connect/` (1 `reference`, 9 `sources`), 873 under the legacy pre-`current/` path `kb/workflow-state/data/connect/` (718 `sources`, 127 `notes`—many since relocated to `kb/theory/`, 10 `articles`, 6 `work`, 5 `reference`, 3 `theory`, 2 `agentic-systems`, 2 `agent-memory-systems`), and 10 under `kb/workflow-state/data/requirements-workshop/`. Report presence proves only that discovery ran, not that candidates were incorporated.
- `kb/types/note-base.schema.yaml` is shared by `note.schema.yaml`, `write-brief.schema.yaml` (which explicitly forbids `brief:` and `tags:` because sidecar briefs are never linked or connected), and operational types (`connect-report`, `review-gate`, `edit-operation`, `generated-index`). Under [ADR 038](../adr/038-type-conformance-reviews-use-the-type-spec-as-the-gate.md) and [ADR 084](../adr/084-kind-rules-live-in-type-specs-and-operations-in-instructions.md), frontmatter contracts and clearing rules live in owning type specs (`kb/types/note.md`, etc.).
- [ADR 044](../adr/044-user-verification-replaces-global-note-status.md) removed the fused global `status` enum and kept `user-verified: true` as committed human attestation, removed on any substantive edit unless covered by an explicit human-authorized trivial-change workflow.
- **Review freshness boundary** ([review architecture](../review-architecture.md#freshness-hash-boundary), [ADR 127](../adr/127-review-runs-as-workflows-over-result-files.md)): normalized review freshness hashes only the note parts a criterion declares in `watches:` (`{title, description, body}`—stripping frontmatter), falling back to whole-note bytes only when a criterion declares no `watches:`. All 40 catalog gates and 4 compression checks declare `watches:`, so frontmatter-only `connected:` updates leave those 44 criteria **fresh**, staling only whole-note criteria (`type` and `collection` conformance, plus stored `rewrite` reviews). Editing an owning type spec (`kb/types/note.md`) stales `type`-conformance results once across that type's cohort. `commonplace-freshness-ack` was retired by ADR 127.
- [Storage architecture](../storage-architecture.md) and [ADR 039](../adr/039-tool-visibility-is-package-owned-and-git-is-never-invoked.md) keep git commits out of authored file semantics so plain-directory installs stay valid.
- [`commonplace-revise rewrite`](../commands.md#commonplace-revise) runs isolated headless workers via `src/commonplace/lib/review_workflows/rewrite.py`, `kb/instructions/rewrite-a-note/write-a-rewrite-candidate.md`, and `edits.bounds()` in `src/commonplace/lib/review_workflows/edits.py`; those workers do not load `cp-skill-write` or `cp-skill-revise`.
- [`commonplace-task`](../commands.md#commonplace-task) (`src/commonplace/lib/tasks.py`) runs unattended runbooks from `kb/tasks/` directly on the shared live branch with static `## Write scope` path lists. Both existing runbooks (`review-explanatory-reach.md`, `workshop-dormancy-report.md`) write only to task-owned log files; the recurring-task-runner admission contract (`kb/work/recurring-task-runner/README.md`) explicitly excludes tasks that edit library content.

## Options

### 1. Keep status quo (no `connected:` field, no `source_sha256`)

Rely on existing `Relevant Notes:` links and machine-local `*.connect.md` files.

**Operativity path:** none. Zero schema, code, or migration work, but leaves incorporated connect passes indistinguishable from drafting-only links or unread reports, leaves post-reshape stale reports undetectable on disk, and offers no portable ordering key for refresh sweeps.

### 2. `connected: "YYYY-MM-DD"` + `source_sha256` + migration + read-only recurring sweep (recommended)

Adopt the incorporation mark, report freshness hash, one-time backfill, and a read-only recurring `kb/tasks/` sweep—without requiring any skill split:

- **`connected: "YYYY-MM-DD"` schema and type-spec contract:**
  - Define optional `connected` (`type: string`, `format: date`, written quoted `"YYYY-MM-DD"` so PyYAML parses a string matching `connect-report`'s `date:` field) on `kb/types/note.schema.yaml` and explicitly opted-in `kb/reference/types/` schemas (`design-proposal.schema.yaml`, `adr.schema.yaml`, etc.), **not** on `note-base.schema.yaml`. Explicitly exclude `write-brief` and operational schemas (`connect-report`, `review-gate`, `edit-operation`, `generated-index`). Document the field and its clearing rules in each owning type spec (`kb/types/note.md`, etc.).
  - **Lifecycle:** `cp-skill-write` (new documents) and read-only `cp-skill-connect` never set `connected:`. The edit that reviews and incorporates a connect report (or confirms a zero-link disposition) sets `connected: "YYYY-MM-DD"`. Adding a single reverse-edge link to a *neighbor* note never sets or bumps that neighbor's `connected:`. Local/claim-preserving edits keep `connected:`. Major scope shifts or ground-up rewrites (`commonplace-revise rewrite`) remove `connected:` (mirroring `user-verified: true`).
  - **Code alignment for `rewrite`:** update `src/commonplace/lib/review_workflows/rewrite.py`, `edits.py` (`bounds()`), and `kb/instructions/rewrite-a-note/write-a-rewrite-candidate.md` so ground-up rewrites clear `connected:` consistently rather than relying on skill prose alone.
- **`source_sha256` on `connect-report`:**
  - Add required `source_sha256` (lowercase 64-hex SHA-256 of the source file bytes at discovery time) to `kb/types/connect-report.md`, `kb/types/connect-report.schema.yaml`, and `cp-skill-connect/SKILL.md`.
  - Any consumer checking an unapplied `*.connect.md` on disk compares `source_sha256` against the current artifact bytes; a mismatch flags the report as stale (e.g., after a reshape, rewrite, or same-day edit) rather than silently treating it as a fresh unapplied report.
- **One-time migration workflow:**
  - Inspect tracked eligible artifacts against both `kb/workflow-state/data/current/connect/` and legacy `kb/workflow-state/data/connect/` (resolving `kb/notes/` → `kb/theory/` relocations).
  - Verify via `git log` that (a) a commit on or after the report's `date` added report-originated links (accounting for selective acceptance of `Connections Found` candidates, or an explicit zero-link connect commit) **and** (b) no subsequent ground-up rewrite or major claim-changing commit occurred after that incorporation date.
  - Stamp `connected: "<incorporation-date>"` only on verified notes; leave ambiguous partial overlaps, post-connect rewrites, and unverifiable notes unmarked.
- **Read-only recurring sweep (`kb/tasks/connect-stalest-notes.md`):**
  - Order eligible notes by *missing `connected:` first, then oldest `connected: "YYYY-MM-DD"`* (treating the date as a first-approximation proxy for KB growth since last connection).
  - Process a bounded batch (e.g., 3–5 notes per run): run `cp-skill-connect` on each target and append a structured triage section to `kb/tasks/connect-stalest-notes-log.md` listing candidate target links, reverse-edge candidates, and any newly discovered narrowing or contradiction against newer KB notes.
  - Never mutate library files or `user-verified: true` notes unattended. An operator (or interactive session) applies approved batches, stamps `connected: "YYYY-MM-DD"`, and handles `user-verified` explicitly under ADR 044.

**Operativity path:** schema and type-spec updates (`kb/types/note.schema.yaml`, `kb/types/note.md`, opted-in `kb/reference/types/*`, `kb/types/connect-report.{md,schema.yaml}`); `cp-skill-connect/SKILL.md` (`source_sha256` emission and note that the applying edit sets `connected:`); `cp-skill-write/SKILL.md` (preserving `connected:` on local edits, clearing on major scope shifts, stamping when incorporating connect reports); `rewrite.py`, `edits.py`, and `write-a-rewrite-candidate.md` (clearing `connected:` on rewrite); one-time migration script; and `kb/tasks/connect-stalest-notes.md` + log. Works immediately with shipped `cp-skill-write` Path A/B and requires no skill split. Reversal drops the recurring runbook, removes `source_sha256` from `connect-report`, and ignores or strips `connected:`.

### 3. `connected: "YYYY-MM-DD"` + `source_sha256` + migration, without a recurring sweep

Adopt the frontmatter mark, `source_sha256`, `rewrite` clearing, and one-time migration from Option 2, but add no `kb/tasks/` runbook. Maintainers query `rg -L '^connected:'` or sort by `connected:` on demand.

**Operativity path:** same as Option 2 minus `kb/tasks/connect-stalest-notes.md`. Cheaper standing cost if periodic sweeps are run ad hoc; graph staleness accumulates between manual runs.

### 4. Unattended library-mutating connect sweep (rival to Option 2's read-only sweep)

Same mark, `source_sha256`, and migration as Option 2, except the recurring `commonplace-task` runbook directly applies `Connections Found` links to target notes and advances `connected: "YYYY-MM-DD"` unattended.

**Operativity path:** everything in Option 2, **plus** an explicit scope expansion of `commonplace-task` (`src/commonplace/lib/tasks.py` and `kb/work/recurring-task-runner`) to permit dynamic library mutation (requiring worktree isolation or dirty-file skip guards, since static collection-wide `## Write scope` on the live branch forfeits isolation against concurrent sessions), target-only edit scope (`Connections Found` only—never editing neighbor notes for reverse edges), a hard prohibition on unattended body edits to `user-verified: true` notes (allowing frontmatter-only `connected:` advances only on verified zero-change passes, holding link additions for human approval), and a dedicated log for newly discovered narrowings/contradictions.

## Forces

- **Incorporation versus discovery.** Local `*.connect.md` reports record only that discovery ran. Committed `connected: "YYYY-MM-DD"` records that findings were reviewed and incorporated and travels with the note across machines.
- **Exact freshness of unapplied reports.** Without `source_sha256` on `connect-report`, clearing `connected:` on a reshape or rewrite leaves an old pre-reshape `.connect.md` on disk indistinguishable from a fresh unapplied report—and same-day edits collide at `YYYY-MM-DD` granularity.
- **Date versus git revision.** A quoted ISO date (`"YYYY-MM-DD"`) stays readable, survives rebases and relocations, avoids recording a commit's own SHA inside the committed file, and honors Commonplace's git-independence rule ([ADR 039](../adr/039-tool-visibility-is-package-owned-and-git-is-never-invoked.md), [storage architecture](../storage-architecture.md)). As an ordering key for sweeps, the date is a **first approximation** for KB growth since last connection (exact post-date KB growth is a cheap local refinement when git is available).
- **Minimal review-freshness churn.** Because all 40 catalog gates and 4 compression checks declare `watches:` over `{title, description, body}`, frontmatter-only `connected:` updates (including the one-time backfill and zero-link refreshes) leave those 44 criteria fresh and stale only whole-note criteria (`type`, `collection`, `rewrite`). Editing owning type specs (`note.md`, etc.) incurs a one-time `type`-conformance cohort stale.
- **Schema scope discipline.** Putting `connected:` on `note-base.schema.yaml` would leak it onto `write-brief` (never linked or connected) and operational types (`connect-report`, `review-gate`, `edit-operation`). Placing it on `note.schema.yaml` plus opted-in `reference` schemas keeps schema boundaries faithful to ADR 038 and ADR 084.
- **Unattended mutation versus human attestation and task isolation.** `commonplace-task` currently runs on the shared live branch without worktrees and excludes library edits; ADR 044 forbids silently revoking or preserving stale `user-verified: true` on substantive link additions. Keeping the recurring task read-only (Option 2) fits both shipped contracts immediately, while Option 4 exposes the exact machinery required before automating library writes.
- **Migration honesty.** Checking both `current/connect/` and legacy `data/connect/` (including 127 relocated `notes/` reports) recovers real history only if `git log` confirms report-originated link additions (handling selective candidate acceptance) and no subsequent rewrite. Leaving ambiguous notes unmarked avoids false coverage ([checking retained results trades cost against reliance risk](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md)).

## Free choices

- Which `kb/reference/types/` schemas opt into `connected:` beyond `kb/types/note.schema.yaml` (e.g. `design-proposal` and `adr` vs. `note` only at first).
- Whether the sweep orders strictly by `connected:` date alone or weights by collection growth since `connected:`.
- Batch size and cadence for `kb/tasks/connect-stalest-notes.md`.
- Whether `commonplace-validate` warns (never fails) when a `connect-report` lacks `source_sha256` during transition, or requires it immediately for newly written reports.

## Feasibility and commitment scope

Option 2 is low-risk and directly feasible on shipped infrastructure: JSON Schema fields, small targeted edits to `rewrite.py`/`edits.py` (covered by existing `tests/commonplace/review/` tests), a one-time migration script, and a read-only `kb/tasks/` runbook matching the two existing runbooks. It requires **no** skill split and no changes to `commonplace-task`'s isolation model.

Commitment scope is moderate only at the one-time migration commit (which touches frontmatter across verified historical notes); running the migration dry-run first bounds that risk, and frontmatter removal is mechanical if ever reverted.

## Adoption criteria

- **Schema and `rewrite` check:** `commonplace-validate` accepts quoted `connected: "YYYY-MM-DD"` on opted-in types, rejects invalid dates and `connected:` on `write-brief`/operational types, and requires `source_sha256` on new `connect-report` files; `tests/commonplace/review/` verifies that `commonplace-revise rewrite` clears `connected:` and `edits.bounds()` handles it cleanly.
- **Stale-report detection check:** generate a `connect-report` with `source_sha256`, reshape the note so its hash changes, and confirm the mismatch distinguishes the stale report from a fresh unapplied report even on the same calendar date.
- **Migration dry-run:** run the migration detector read-only over the corpus and audit a sample from every bucket (verified from `current/connect/`, verified from legacy `data/connect/` including relocated `notes/` → `theory/`, rejected due to post-connect rewrite, left unmarked as ambiguous/drafting-only) to confirm zero false positives before writing frontmatter.
- **Read-only sweep pilot (for Option 2):** run two batches of `kb/tasks/connect-stalest-notes.md` (one on unmarked notes, one on oldest-dated notes) and verify that `commonplace-task` passes all checks, edits no library files, flags `user-verified: true` targets cleanly in the log, and produces an actionable batch for human-gated application.

---

Relevant Notes:

- [Lifecycle split for write and revise](./lifecycle-split-for-write-and-revise.md) — compares-with: downstream proposal that uses this `connected:` mark and `source_sha256` for graph-oriented revision and unconnected-note handling
- [Mode-separated writing skill with reusable orientation](./mode-separated-writing-skill-with-reusable-orientation.md) — compares-with: tracks the open remainder of the shipped `cp-skill-write` orientation trial, which can adopt `connected:` without a skill split
- [Periodic connect-report mining](./periodic-connect-report-mining.md) — compares-with: mines connect reports for cross-note themes; this proposal keeps per-note connect incorporation visible and fresh
- [ADR 038: Type-conformance reviews use the type spec as the gate](../adr/038-type-conformance-reviews-use-the-type-spec-as-the-gate.md) — decided-by: requires documenting `connected:` rules in owning type specs and explains the one-time `type`-cohort stale cost
- [ADR 039: Tool visibility is package-owned and git is never invoked](../adr/039-tool-visibility-is-package-owned-and-git-is-never-invoked.md) — decided-by: rules out git SHAs in frontmatter in favor of a git-independent ISO date
- [ADR 044: User verification replaces global note status](../adr/044-user-verification-replaces-global-note-status.md) — decided-by: establishes `user-verified: true` clearing rules and constrains unattended link edits on verified notes
- [ADR 084: Kind rules live in type specs and operations in instructions](../adr/084-kind-rules-live-in-type-specs-and-operations-in-instructions.md) — decided-by: places `connected:` field rules in type specs rather than `note-base` or skills alone
- [ADR 127: Review runs as workflows over result files](../adr/127-review-runs-as-workflows-over-result-files.md) — decided-by: defines `watches:`-scoped review freshness and retired `commonplace-freshness-ack`
- [Review architecture](../review-architecture.md) — evidenced-by: specifies the `watches:` freshness hash boundary showing frontmatter-only `connected:` updates leave catalog gates fresh
- [Storage](../storage-architecture.md) — compares-with: defines the boundary between tracked frontmatter and ignored machine-local `kb/workflow-state/data/current/` reports
- [Checking retained results trades cost against reliance risk](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md) — rests-on: governs trading sweep frequency against neighborhood staleness and avoiding false backfill coverage
- [Connect](../../instructions/cp-skill-connect/SKILL.md) — procedure: read-only discovery skill gaining `source_sha256` output
- [Commands](../commands.md) — operates-on: documents `commonplace-task` and `commonplace-revise`
