---
description: "Proposal: track incorporated connect reports via a connected: date mark, detect stale connect reports via normalized content hashes, and queue refresh sweeps"
type: reference/types/design-proposal.md
tags: [context-engineering, kb-maintenance]
---

# Connected incorporation mark and connect-report freshness

[`cp-skill-connect`](../../instructions/cp-skill-connect/SKILL.md) writes discovery reports under `kb/workflow-state/data/current/connect/`, which is gitignored and machine-local. Today, neither a human nor a revising agent can tell from a tracked KB note whether a connect report was ever **incorporated** into it (versus merely generated and left unread, or never run at all)—nor can it tell whether an unapplied `*.connect.md` file on disk still matches the note's current content after a later reshape or rewrite. As the KB grows, older notes also accumulate missed connections with no portable key to schedule refresh passes.

This prerequisite proposal can ship independently of any `cp-skill-write` / `cp-skill-revise` skill reorganization. It introduces four pieces:

1. **An optional `connected: "YYYY-MM-DD"` frontmatter field** defined once in `note-base.schema.yaml` and explicitly rejected (`connected: false`) on non-connected schemas (`write-brief` and operational types), attesting that a `cp-skill-connect` report was reviewed and incorporated into the artifact as of that date—including an explicit zero-link disposition.
2. **A `source_sha256` field on `connect-report`** computed over the note's normalized `{title, description, body}` (matching review freshness's `results.note_parts` rather than raw file bytes) so any consumer can distinguish a fresh unapplied connect report from a stale pre-reshape or pre-rewrite report without breaking on frontmatter-only edits.
3. **An optional one-time migration workflow** (under `scripts/`) that backfills `connected: "YYYY-MM-DD"` only where historical connect incorporation is verified in git history (with no subsequent rewrite), leaving unverifiable notes unmarked—weighed below against skipping backfill altogether.
4. **A read-only recurring `commonplace-task` runbook** that runs `cp-skill-connect` on the stalest/unmarked notes and logs actionable candidates and newly discovered contradictions (with pointers to the reports) to a task-owned log for human-gated batch application—preserving `commonplace-task`'s non-library-mutation contract and [ADR 044](../adr/044-user-verification-replaces-global-note-status.md)'s `user-verified` boundary.

The intended outcome is a portable, low-noise signal separating incorporated connect passes from unread discovery reports, reliable stale-report detection after edits/rewrites, and a priority-ordered connect-refresh queue without adding a freshness database. The explanatory conjecture is that a committed incorporation date plus report-side normalized `source_sha256` supplies the exact provenance missing from local connect reports while keeping frontmatter churn and review-freshness invalidation minimal.

## Current state (as of 2026-12-02)

- [`cp-skill-connect`](../../instructions/cp-skill-connect/SKILL.md) is strictly read-only on library files and writes gitignored, machine-local reports carrying `source` and `date: "YYYY-MM-DD"` (no `source_sha256`) under `kb/workflow-state/data/current/connect/<collection>/`. In this checkout, 893 `*.connect.md` reports exist on disk: 10 under `kb/workflow-state/data/current/connect/` (1 `reference`, 9 `sources`), 873 under the legacy pre-`current/` path `kb/workflow-state/data/connect/` (718 `sources`, 127 `notes`—many since relocated to `kb/theory/`, 10 `articles`, 6 `work`, 5 `reference`, 3 `theory`, 2 `agentic-systems`, 2 `agent-memory-systems`), and 10 under `kb/workflow-state/data/requirements-workshop/`. Roughly 145 non-source reports exist outside `sources/` and `work/`. Report presence proves only that discovery ran, not that candidates were incorporated.
- **Schema inheritance and `additionalProperties`:** `connect-report`, `review-gate`, `edit-operation`, `generated-index`, `definition`, `instruction`, `ingest-report`, and `source-review` all `$ref: "./note.schema.yaml"` (which extends `note-base.schema.yaml`). Only `write-brief`, `tag-readme`, `vocabulary-ledger`, `adr`, and `design-proposal` extend `note-base.schema.yaml` directly. Frontmatter declares `additionalProperties: true` across these schemas, so `connected:` is already permitted everywhere unless an excluded schema explicitly sets `connected: false` (the pattern `note.schema.yaml` uses for `status: false`). Under [ADR 038](../adr/038-type-conformance-reviews-use-the-type-spec-as-the-gate.md) and [ADR 084](../adr/084-kind-rules-live-in-type-specs-and-operations-in-instructions.md), frontmatter contracts and clearing rules live in owning type specs (`kb/types/note.md`, etc.).
- [ADR 044](../adr/044-user-verification-replaces-global-note-status.md) removed the fused global `status` enum and kept `user-verified: true` as committed human attestation, removed on any substantive edit unless covered by an explicit human-authorized trivial-change workflow. In code, `edits.bounds()` (`src/commonplace/lib/review_workflows/edits.py`) treats frontmatter-only edits as non-substantive and removes `user-verified` only after a body change.
- **Review freshness boundary** ([review architecture](../review-architecture.md#freshness-hash-boundary), [ADR 127](../adr/127-review-runs-as-workflows-over-result-files.md)): normalized review freshness hashes only the note parts a criterion declares in `watches:` (`{title, description, body}` via `results.note_parts`—stripping frontmatter), falling back to whole-note bytes only when a criterion declares no `watches:`. All 40 catalog gates and 4 compression checks declare `watches:`, so frontmatter-only `connected:` updates leave those 44 criteria **fresh**, staling only whole-note criteria (`type` and `collection` conformance, plus stored `rewrite` reviews). Editing an owning type spec (`kb/types/note.md`) stales `type`-conformance results once across that type's cohort. `commonplace-freshness-ack` was retired by ADR 127.
- [Storage architecture](../storage-architecture.md) and [ADR 039](../adr/039-tool-visibility-is-package-owned-and-git-is-never-invoked.md) keep git commits out of authored file semantics and shipped `commonplace-*` commands so plain-directory installs stay valid; one-time maintenance scripts under `scripts/` in this checkout may still read `git log`.
- [`commonplace-revise rewrite`](../commands.md#commonplace-revise) runs isolated headless workers via `src/commonplace/lib/review_workflows/rewrite.py`, `kb/instructions/rewrite-a-note/write-a-rewrite-candidate.md`, and `edits.bounds()` in `src/commonplace/lib/review_workflows/edits.py`; those workers do not load `cp-skill-write` or `cp-skill-revise`.
- [`commonplace-task`](../commands.md#commonplace-task) (`src/commonplace/lib/tasks.py`) runs unattended runbooks from `kb/tasks/` directly on the shared live branch with static `## Write scope` path lists. Both existing runbooks (`review-explanatory-reach.md`, `workshop-dormancy-report.md`) write only to task-owned log files; the recurring-task-runner admission contract (`kb/work/recurring-task-runner/README.md`) explicitly excludes tasks that edit library content.

## Options

### 1. Keep status quo (no `connected:` field, no `source_sha256`)

Rely on existing `Relevant Notes:` links and machine-local `*.connect.md` files.

**Operativity path:** none. Zero schema, code, or migration work, but leaves incorporated connect passes indistinguishable from drafting-only links or unread reports, leaves post-reshape stale reports undetectable on disk, and offers no portable ordering key for refresh sweeps.

### 2. `connected: "YYYY-MM-DD"` + normalized `source_sha256` + backfill migration + read-only recurring sweep (recommended)

Adopt the incorporation mark, normalized report freshness hash, one-time backfill, and a read-only recurring `kb/tasks/` sweep—without requiring any skill split:

- **`connected: "YYYY-MM-DD"` schema, exclusion, and type-spec contract:**
  - Define optional `connected` (`type: string`, `format: date`, written quoted `"YYYY-MM-DD"` so PyYAML parses a string matching `connect-report`'s `date:` field) **once** in `kb/types/note-base.schema.yaml`.
  - Explicitly forbid it via **`connected: false`** in every excluded schema (`write-brief.schema.yaml`, `connect-report.schema.yaml`, `review-gate.schema.yaml`, `edit-operation.schema.yaml`, `generated-index.schema.yaml`, and any other non-connected operational type). Document the field and its clearing rules in each owning type spec (`kb/types/note.md`, `kb/reference/types/design-proposal.md`, etc.).
  - **Lifecycle and warrant:** `connected:` is an **agent/operator attestation with no mechanical write-time check** tying it to a connect report (only the one-time backfill verifies historical git commits). `cp-skill-write` (new documents) and read-only `cp-skill-connect` never set `connected:`. The edit that reviews and incorporates a connect report (or confirms a zero-link disposition) sets `connected: "YYYY-MM-DD"`. Adding a single reverse-edge link to a *neighbor* note never sets or bumps that neighbor's `connected:`. Local/claim-preserving edits keep `connected:`. Major scope shifts or ground-up rewrites (`commonplace-revise rewrite`) remove `connected:` (mirroring `user-verified: true`).
  - **Code alignment for `rewrite`:** update `src/commonplace/lib/review_workflows/rewrite.py`, `edits.py` (`bounds()`), and `kb/instructions/rewrite-a-note/write-a-rewrite-candidate.md` so ground-up rewrites clear `connected:` consistently rather than relying on skill prose alone.
- **Normalized `source_sha256` on `connect-report`:**
  - Add required `source_sha256` (lowercase 64-hex SHA-256 of the source artifact's normalized `{title, description, body}`, matching `results.note_parts` in review freshness rather than raw file bytes) to `kb/types/connect-report.md`, `kb/types/connect-report.schema.yaml`, and `cp-skill-connect/SKILL.md`.
  - Frontmatter-only edits (`tags`, `user-verified`, stamping `connected:`) leave `source_sha256` matching. Any body/title/description change (including reshaping, rewriting, or partially applying links into the body without stamping `connected:`) flips the hash.
  - **Mismatch rule:** if `connected:` is absent and `source_sha256` mismatches, treat the report as stale or partially consumed—never incorporate it automatically without refreshing or reviewing the diff against current links.
- **One-time migration workflow (`scripts/`):**
  - Inspect tracked eligible artifacts against both `kb/workflow-state/data/current/connect/` and legacy `kb/workflow-state/data/connect/` (resolving `kb/notes/` → `kb/theory/` relocations).
  - Verify via `git log` (permitted in a one-time `scripts/` tool; ADR 039 binds only `commonplace-*` commands) that (a) a commit on or after the report's `date` added report-originated links (accounting for selective acceptance of `Connections Found` candidates, or an explicit zero-link connect commit) **and** (b) no subsequent ground-up rewrite or major claim-changing commit occurred after that incorporation date.
  - Stamp `connected: "<incorporation-date>"` only on verified notes; leave ambiguous partial overlaps, post-connect rewrites, and unverifiable notes unmarked.
  - **Interaction with `user-verified: true`:** frontmatter-only `connected:` backfill is non-substantive under ADR 044 (matching `edits.bounds()`) and preserves `user-verified: true`.
- **Read-only recurring sweep (`kb/tasks/connect-stalest-notes.md`):**
  - Order eligible notes by *missing `connected:` first, then oldest `connected: "YYYY-MM-DD"`* (treating the date as a first-approximation ordering key for KB growth since last connection).
  - Process a bounded batch (e.g., 3–5 notes per run): run `cp-skill-connect` on each target and append a concise triage section to `kb/tasks/connect-stalest-notes-log.md` recording only actionable/recommended links, newly discovered narrowings or contradictions, and a pointer to the `.connect.md` report (not full copies of connect reports, to bound tracked log growth).
  - Never mutate library files or `user-verified: true` notes unattended. An operator (or interactive session) applies approved batches, stamps `connected: "YYYY-MM-DD"`, and handles `user-verified` explicitly under ADR 044.

**Operativity path:** schema and type-spec updates (`kb/types/note-base.schema.yaml`, `connected: false` in excluded schemas, owning type specs `kb/types/note.md`, etc., `kb/types/connect-report.{md,schema.yaml}`); `cp-skill-connect/SKILL.md` (normalized `source_sha256` emission and note that the applying edit sets `connected:`); `cp-skill-write/SKILL.md` (preserving `connected:` on local edits, clearing on major scope shifts, stamping when incorporating connect reports); `rewrite.py`, `edits.py`, and `write-a-rewrite-candidate.md` (clearing `connected:` on rewrite); one-time migration script under `scripts/`; and `kb/tasks/connect-stalest-notes.md` + log. Works immediately with shipped `cp-skill-write` Path A/B and requires no skill split. Reversal drops the recurring runbook, removes `source_sha256` from `connect-report`, and ignores or strips `connected:`.

### 3. Skip the backfill (Option 2 without migration)

Adopt `connected: "YYYY-MM-DD"`, normalized `source_sha256`, `rewrite` clearing, and the read-only recurring sweep from Option 2, but skip the one-time git-history backfill. Every existing note starts unmarked and receives `connected:` when next touched by the sweep or an interactive connect pass.

**Operativity path:** same as Option 2 minus the migration script and bulk frontmatter commit. Eliminates the highest-judgment, highest-diff step (backfill covers at most ~145 non-source reports and requires git-history judgment), at the cost of re-running `cp-skill-connect` over already-connected notes before reaching older truly unconnected ones.

### 4. Mark + `source_sha256` + migration, without a recurring sweep

Adopt Option 2 without `kb/tasks/connect-stalest-notes.md`. Maintainers query `rg -L '^connected:'` or sort by `connected:` on demand.

**Operativity path:** same as Option 2 minus `kb/tasks/connect-stalest-notes.md`. Lower standing cost if sweeps run ad hoc; graph staleness accumulates between manual passes.

### 5. Unattended library-mutating connect sweep (included for comparison)

Same mark, `source_sha256`, and migration as Option 2, except the recurring `commonplace-task` runbook directly applies `Connections Found` links to target notes and advances `connected: "YYYY-MM-DD"` unattended. Included for comparison rather than as an immediately adoptable candidate.

**Operativity path:** everything in Option 2, **plus** an explicit scope expansion of `commonplace-task` (`src/commonplace/lib/tasks.py` and `kb/work/recurring-task-runner`) to permit dynamic library mutation (requiring worktree isolation or dirty-file skip guards, since static collection-wide `## Write scope` on the live branch forfeits isolation against concurrent sessions), target-only edit scope (`Connections Found` only—never editing neighbor notes for reverse edges), a hard prohibition on unattended body edits to `user-verified: true` notes (allowing frontmatter-only `connected:` advances only on verified zero-change passes, holding link additions for human approval), and a dedicated log for newly discovered narrowings/contradictions.

## Forces

- **Incorporation versus discovery (and unverified warrant).** Local `*.connect.md` reports record only that discovery ran. Committed `connected: "YYYY-MM-DD"` records that findings were reviewed and incorporated and travels with the note across machines. Because no mechanical check ties `connected:` to a report at write time, it functions as a lightweight agent/operator attestation rather than a cryptographically enforced invariant.
- **Normalized versus raw-byte freshness.** Hashing raw file bytes makes a connect report look stale after any frontmatter edit (`tags`, `user-verified`, or stamping `connected:` itself). Hashing normalized `{title, description, body}` aligns `connect-report` freshness with review freshness (`results.note_parts`) while still detecting body reshapes, rewrites, and partial link incorporations (which must be refreshed or diffed before automatic use).
- **Date versus git revision.** A quoted ISO date (`"YYYY-MM-DD"`) stays readable, survives rebases and relocations, avoids recording a commit's own SHA inside the committed file, and honors Commonplace's git-independence rule for authored files and `commonplace-*` commands ([ADR 039](../adr/039-tool-visibility-is-package-owned-and-git-is-never-invoked.md), [storage architecture](../storage-architecture.md)). As an ordering key for sweeps, the date is a **first approximation** for KB growth since last connection.
- **Minimal review-freshness churn.** Because all 40 catalog gates and 4 compression checks declare `watches:` over `{title, description, body}`, frontmatter-only `connected:` updates (including backfill and zero-link refreshes) leave those 44 criteria fresh and stale only whole-note criteria (`type`, `collection`, `rewrite`). Editing owning type specs (`note.md`, etc.) incurs a one-time `type`-conformance cohort stale.
- **Schema inheritance and explicit exclusion.** Because operational types (`connect-report`, `review-gate`, `edit-operation`, `generated-index`) extend `note.schema.yaml` and frontmatter uses `additionalProperties: true` everywhere, confining `connected:` to eligible types requires defining its format once in `note-base.schema.yaml` and placing explicit `connected: false` in each excluded schema, plus documenting it in owning type specs per ADR 038 and ADR 084.
- **Backfill cost versus re-connect cost.** Backfilling via git history avoids re-connecting ~100+ notes that already incorporated a connect pass, but it is the most judgment-heavy step and the only one that bulk-edits tracked frontmatter. Option 3 trades higher initial sweep volume for zero backfill risk.
- **Unattended mutation versus human attestation and task isolation.** `commonplace-task` currently runs on the shared live branch without worktrees and excludes library edits; ADR 044 forbids silently revoking or preserving stale `user-verified: true` on substantive link additions. Keeping the recurring task read-only (Option 2 / Option 3) fits both shipped contracts immediately, while Option 5 exposes the machinery required before automating library writes.

## Free choices

- Whether to run the one-time backfill (Option 2) or start every existing note unmarked (Option 3).
- Which schemas beyond `write-brief`, `connect-report`, `review-gate`, `edit-operation`, and `generated-index` add `connected: false` (e.g. `tag-readme`, `vocabulary-ledger`, `instruction`).
- Whether the sweep orders strictly by `connected:` date alone or weights by collection growth since `connected:`.
- Batch size and cadence for `kb/tasks/connect-stalest-notes.md`.
- Whether `commonplace-validate` warns when a `connect-report` lacks `source_sha256` during transition, or requires it immediately for newly written reports.

## Feasibility and commitment scope

Options 2 and 3 are low-risk and directly feasible on shipped infrastructure: JSON Schema rules, small targeted edits to `rewrite.py`/`edits.py` (covered by `tests/commonplace/review/`), normalized hashing reusing `results.note_parts`, and a read-only `kb/tasks/` runbook matching the two existing runbooks (since gitignored connect reports do not trip `tasks.py`'s leftover-changes check). Neither requires a skill split or changes to `commonplace-task`'s isolation model.

Under Option 2, commitment scope is moderate only at the one-time migration commit (bulk frontmatter across verified historical notes); Option 3 avoids that bulk commit entirely. Frontmatter removal is mechanical if ever reverted.

## Adoption criteria

- **Schema and `rewrite` check:** `commonplace-validate` accepts quoted `connected: "YYYY-MM-DD"` on eligible types, rejects invalid dates and rejects `connected:` on excluded schemas (`write-brief`, `connect-report`, `review-gate`, `edit-operation`, `generated-index`) via `connected: false`, and validates normalized `source_sha256` on new `connect-report` files; `tests/commonplace/review/` verifies that `commonplace-revise rewrite` clears `connected:` and `edits.bounds()` handles it cleanly without stripping `user-verified` on frontmatter-only edits.
- **Normalized stale-report check:** generate a `connect-report` with normalized `source_sha256`; confirm that a frontmatter-only edit (`tags:` or `connected:`) keeps the hash matching, while a body reshape or partial link addition flips the hash even on the same calendar date.
- **Migration audit (if Option 2 over Option 3):** run the migration detector read-only and audit the **full set** of notes slated to receive `connected:` (at most ~145 non-source notes) before writing frontmatter, plus a spot-check of rejected/unmarked buckets (post-connect rewrites and ambiguous overlaps), confirming `user-verified: true` is preserved on backfilled notes.
- **Read-only sweep pilot (Options 2 or 3):** run two batches of `kb/tasks/connect-stalest-notes.md` (one on unmarked notes, one on oldest-dated notes) and verify that `commonplace-task` passes all checks, edits no library files, keeps log entries compact (actionable candidates + report pointers, not full report copies), flags `user-verified: true` targets cleanly, and produces an actionable batch for human-gated application.

---

Relevant Notes:

- [Lifecycle split for write and revise](./lifecycle-split-for-write-and-revise.md) — compares-with: downstream proposal that uses this `connected:` mark and normalized `source_sha256` for graph-oriented revision and unconnected-note handling
- [Mode-separated writing skill with reusable orientation](./mode-separated-writing-skill-with-reusable-orientation.md) — compares-with: tracks the open remainder of the shipped `cp-skill-write` orientation trial, which can adopt `connected:` without a skill split
- [Periodic connect-report mining](./periodic-connect-report-mining.md) — compares-with: mines connect reports for cross-note themes; this proposal keeps per-note connect incorporation visible and fresh
- [ADR 038: Type-conformance reviews use the type spec as the gate](../adr/038-type-conformance-reviews-use-the-type-spec-as-the-gate.md) — decided-by: requires documenting `connected:` rules in owning type specs and explains the one-time `type`-cohort stale cost
- [ADR 039: Tool visibility is package-owned and git is never invoked](../adr/039-tool-visibility-is-package-owned-and-git-is-never-invoked.md) — decided-by: rules out git SHAs in frontmatter and `commonplace-*` commands in favor of a git-independent ISO date (while allowing `git log` in a one-time `scripts/` migration)
- [ADR 044: User verification replaces global note status](../adr/044-user-verification-replaces-global-note-status.md) — decided-by: establishes `user-verified: true` rules—preserved on non-substantive frontmatter backfill, protected against unattended body link edits
- [ADR 084: Kind rules live in type specs and operations in instructions](../adr/084-kind-rules-live-in-type-specs-and-operations-in-instructions.md) — decided-by: places `connected:` field rules in owning type specs rather than skills alone
- [ADR 127: Review runs as workflows over result files](../adr/127-review-runs-as-workflows-over-result-files.md) — decided-by: defines `watches:`-scoped review freshness and retired `commonplace-freshness-ack`
- [Review architecture](../review-architecture.md) — evidenced-by: specifies the `watches:` freshness hash boundary and `results.note_parts` normalization reused here
- [Storage](../storage-architecture.md) — compares-with: defines the boundary between tracked frontmatter and ignored machine-local `kb/workflow-state/data/current/` reports
- [Checking retained results trades cost against reliance risk](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md) — rests-on: governs trading sweep frequency against neighborhood staleness and avoiding false backfill coverage
- [Connect](../../instructions/cp-skill-connect/SKILL.md) — procedure: read-only discovery skill gaining normalized `source_sha256` output
- [Commands](../commands.md) — operates-on: documents `commonplace-task` and `commonplace-revise`
