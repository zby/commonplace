---
description: "Proposal (adopted): the 2026-12-02 connect-report corpus inventory, schema inheritance baseline, and task-runner constraints behind connected: and commonplace-note-hash"
type: reference/types/design-proposal.md
tags: []
---

# Connected incorporation mark and connect-report freshness

> **Archived** (see [archive README](./README.md)). Adopted by [ADR 143](../../adr/143-split-authoring-into-write-edit-and-revise-with-connect-marks.md) (implemented in commit `cc4ef8bce`): [`commands.md`](../../commands.md#commonplace-note-hash), the six eligible type specs, [`cp-skill-connect`](../../../instructions/cp-skill-connect/SKILL.md), and [`cp-skill-edit`](../../../instructions/cp-skill-edit/SKILL.md) carry the live design, and ADR 143 records the weighed alternatives and deferred recurring-sweep choices. This record retains the pre-adoption connect-report inventory, schema baseline, and task-runner state — design texture only.

## Current state (as of 2026-12-02)

Pre-adoption state before `cc4ef8bce`:

- **Connect-report corpus inventory:** [`cp-skill-connect`](../../../instructions/cp-skill-connect/SKILL.md) wrote gitignored, machine-local reports carrying `source` and `date: "YYYY-MM-DD"` (no `source_sha256`) under `kb/workflow-state/data/current/connect/<collection>/`. On 2026-12-02, 893 `*.connect.md` reports existed in this checkout: 10 under `kb/workflow-state/data/current/connect/` (1 `reference`, 9 `sources`), 873 under the legacy pre-`current/` path `kb/workflow-state/data/connect/` (718 `sources`, 127 `notes`—many since relocated to `kb/theory/`, 10 `articles`, 6 `work`, 5 `reference`, 3 `theory`, 2 `agentic-systems`, 2 `agent-memory-systems`), and 10 under `kb/workflow-state/data/requirements-workshop/`. Exactly 150 non-source library reports existed outside `sources/`, `work/`, and `requirements-workshop/`.
- **Schema inheritance baseline:** across the 14 schemas inheriting from `kb/types/note-base.schema.yaml`, eight extended `note.schema.yaml` (`connect-report`, `review-gate`, `edit-operation`, `generated-index`, `definition`, `instruction`, `ingest-report`, `source-review`), five extended `note-base.schema.yaml` directly (`write-brief`, `tag-readme`, `vocabulary-ledger`, `adr`, `design-proposal`), and `note.schema.yaml` itself extended `note-base.schema.yaml`. Because frontmatter declared `additionalProperties: true`, excluding the eight non-eligible schemas required explicit `connected: false` on each.
- **Task-runner baseline:** [`commonplace-task`](../../commands.md#commonplace-task) (`src/commonplace/lib/tasks.py`) ran unattended runbooks from `kb/tasks/` on the shared live branch with static `## Write scope` path lists and forbade creating or editing any repository file outside `## Write scope`, including gitignored paths under `kb/workflow-state/data/current/connect/`. Both existing runbooks (`review-explanatory-reach.md`, `workshop-dormancy-report.md`) wrote only to task-owned log files.
