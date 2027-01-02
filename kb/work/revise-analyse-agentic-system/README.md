# Revise `analyse-agentic-system` for revised definitions and agentic-system understanding

- **Posed:** 2027-01-02 (operator direction)
- **Status:** Plan and file inventory revised after Fable and Astra review; ready for execution
- **Baseline commit:** `b4d655809` (2027-01-02)
- **Governing maintenance contract:** [maintain-analysis-method.md](../../agentic-system-analyses/instructions/maintain-analysis-method.md)

## Goal

Update the `analyse-agentic-system` analysis method—its shared record contract,
member types, analyst missions, synthesis contract, cross-method consumer
notes, and vocabulary dependencies—to reflect Commonplace's revised definitions
and current understanding of agentic systems since the last method update
(`96589a00b`, 2026-12-21).

## Settled operator decisions (2027-01-02)

1. **Roles:** Keep the four analyst roles (`runtime`, `memory`, `epistemic`,
   `workflow`) and sharpen their missions so each learning/update fact has one
   clear owner (runtime: non-memory change-admission routes, search direction,
   and bounded fixed constraints; memory: memory revisions, retention, later
   consumers, horizon, and product-vs-organization; epistemic: reject-capable
   test, selector, single/double-loop criterion revision, and scoped
   theory-builder conditions; workflow: within-run product-under-revision
   revision loops when the traced workflow has a rejection path).
2. **Comparison schema:** Keep `memory-profile` at `version: 2` (10 axes
   unchanged) for now; collect the new learning-architecture distinctions in
   prose records first before considering a `version: 3` schema bump.
3. **`learning` label:** Rename the report-level outcome label in
   `agentic-analysis-records.md` from `learning` to `improved capacity`,
   reserving `learning` for the process, and retire the temporary exception in
   [learning.md](../../reference/vocabulary-collisions/learning.md).
4. **Learning-mechanism framing:** Make
   [generate-and-test learning](../../theory/definitions/generate-and-test-learning.md)
   (per class of changes, with degenerate cases and
   [single-loop / double-loop](../../theory/definitions/single-loop-and-double-loop-learning.md))
   a primary learning-mechanism lens alongside
   [self-improvement](../../theory/definitions/self-improving-system.md),
   [reflection](../../theory/definitions/reflective-system.md),
   computational autonomy, and scoped
   [theory-builder](../../theory/definitions/theory-builder.md) conditions 1–4.
5. **Retained analyses:** Existing retained analysis sets under
   `kb/agentic-system-analyses/retained/` produced with the previous method stay
   frozen and untouched until compute is available for rerunning them.

## Contents

- [plan.md](./plan.md) — revision plan, conceptual rules, ADR 117 single-owner
  design, `learning`-occurrence map, cross-method compatibility notes, and
  verification sequence.
- [file-inventory.md](./file-inventory.md) — evidence inventory of all method,
  type, consumer, code, and test files checked for impact.
- [reviews.md](./reviews.md) — Fable (`claude-fable-5-2`) and Astra
  (`gpt-6.3-astra`) review findings and dispositions.

## Closure condition

This workshop closes when:

1. Fable and Astra's review comments on `plan.md` and `file-inventory.md` are
   recorded and dispositioned (done in [reviews.md](./reviews.md)).
2. All commissioned edits to the method contracts, job instructions, member
   types, cross-method consumer skills, test fixture, and vocabulary-collision
   record are applied and committed.
3. `commonplace-validate` passes on every edited KB file, and
   `uv run pytest tests/commonplace/general tests/commonplace/agentic_analysis`
   plus `uv run ruff check .` pass.
4. A three-case dry walkthrough (delivered-only answer, automatic entry with
   tested withdrawal, externally selected checkpoint) confirms clean ownership
   and synthesis carriage, and the operator decides whether to run a bounded
   live rehearsal (comparing rounds/attempts against pre-revision retained sets
   on a simple system and a mixed direct/gated system) before closing.
5. Any deferred follow-up items (such as future `memory-profile` v3 axes or
   selective reruns of retained sets when compute is available) are recorded in
   the appropriate durable place, and this workshop directory is removed along
   with its entry in `kb/work/README.md`.
