# Low-hanging fruit scan against the learning-loop gaps (2026-12-08)

Triage scan of the eight `Unsettled` gaps in [What gaps remain in our learning loop?](../../theory/questions/what-gaps-remain-in-our-learning-loop.md) against shipped Commonplace machinery, live proposals, and local workflow state (observed 2026-12-07/08).

**Authority boundary:** This note maps candidate near-term slices onto [this workshop's tracks](./README.md) and identifies operational/tooling complements. Listing a slice here does not commission paid model runs, batch sweeps, or edits to live instructions, review gates, or code; each slice still requires operator go-ahead per the workshop framing.

## Five bounded slices ready now

| # | Slice | Unsettled gap(s) targeted | Relation to existing workshop tracks |
|---|---|---|---|
| 1 | Close the noticing-to-shortlist gap in collection triage + 2nd connect-report mining pass | Autonomous noticing & structural search; accretion plateau | Operational complement to Track 5 (recurrence-triggered noticing/search) |
| 2 | Ship standalone `retention` and `neighbors` read-only review criteria | Accretion plateau (learning-value selection & active retirement) | Operational complement to Track 4 (pruning/accretion control) |
| 3 | Calibrate 1–2 semantic gates on a small non-leaking labelled fixture set | Where LLMs qualify as amplifiable weak oracles—and at what cost | Gate-level complement to Tracks 1 & 3 (measures per-gate `TPR − FPR` directly) |
| 4 | Execute the proposed routing-check repair trial | Selective double-loop criterion revision | Directly executes **Track 2** |
| 5 | Record cost and context-regime metadata in unattended workflow runs | Whole-loop net gain; oracle cost accounting | Instrumentation prerequisite across Tracks 1–5 |

### 1. Close the noticing-to-shortlist gap in collection triage *(smallest immediate win)*

- **Gap & evidence:** The 2026-12-06 `gpt-6.2-sol` whole-theory trial of [triage-collection-for-maintenance.md](../../instructions/triage-collection-for-maintenance.md) independently recovered 1 of 3 manual comparison cases (`maintenance-operations-catalogue`) but never shortlisted the other two retirement/merge leads before hitting its 35-file read cap ([old-note-review/README.md](../old-note-review/README.md#collection-triage-comparison-2026-12-06)).
- **Concrete fix already named:** Give unresolved maintenance leads—open workshop recommendations and unresolved entries in [kb/log.md](../../log.md)—their own explicit shortlist input (resolving each lead to a current path and marking inspected, pending, or already executed) before spending remaining cap reads on stale spellings, while keeping an independent sample.
- **Companion step:** As of 2026-12-07, **35 connect reports** sit unmined under `kb/workflow-state/data/current/connect/`. Running the second pass of [periodic-connect-report-mining.md](../../reference/proposals/periodic-connect-report-mining.md) (its stated adoption gate) and feeding resulting open items into collection triage addresses the write-only-log risk that proposal flags.

### 2. Ship standalone `retention` and `neighbors` read-only review criteria

- **Gap & design:** Fully specified as Option A in [standalone-retention-and-neighbor-triage-commands.md](../../reference/proposals/standalone-retention-and-neighbor-triage-commands.md). Addresses the two failure modes `commonplace-revise --full` misses: locally true notes with no surviving KB reader/decision, and notes subsumed by unlinked neighbors.
- **Why low-hanging:** `src/commonplace/lib/review_workflows/criteria.py` already supports `SUPPLIED` operational-input report criteria (`role`, `compression-synthesis`) that run standalone on one note, capture exact operational inputs under `kb/workflow-state/data/current/review/runs/v2/`, and touch neither freshness caches nor `commonplace-revise --full`.
- **Bounded trial shape:**
  - `retention`: inputs are the note, `AGENTS.md`, `COLLECTION.md`, optional standing questions (via `--input` or configured goal/question files for project portability), and `inbound.collect()`.
  - `neighbors`: deterministic Python lexical/title-and-description candidate shortlist over authorized collections, followed by a fresh comparative read classifying material overlap (`subsumed-by`, `partially-overlaps`, `complementary`, `contradicts`) with quoted passages from each named successor.
- **Reversibility:** Zero coupling to `--full`; evaluate precision, duplicate recall, and per-note cost on already-adjudicated notes from [old-note-review](../old-note-review/README.md) before any integration decision.

### 3. Measure actual `TPR` vs `FPR` on 1–2 semantic gates with non-leaking fixtures

- **Gap & baseline:** As of 2026-12-07, `kb/instructions/review-gates/` holds **40 review gates** (**24** with inline `## Example (fail)` blocks), none of which have executed known-case detection or false-alarm measurements. As [calibrating-semantic-gates-against-labelled-fixtures.md](../../reference/proposals/calibrating-semantic-gates-against-labelled-fixtures.md) notes, an inert gate produces fluent PASS verdicts observationally indistinguishable from a healthy gate on clean notes.
- **Why low-hanging:** Single-atom replay machinery already exists in `src/commonplace/lib/review_workflows/fixtures.py` (`commonplace-review fixture`), and historical review/revision records supply candidate before/after pairs.
- **Bounded pilot:** Select 1–2 high-value semantic gates, assemble 4–6 known positives and 4–6 known negatives *held outside the gate prompt* (avoiding the inline-example recognition confound), and run repeated trials (e.g., 3×) to measure fixture-conditional `P(flag | positive)` vs `P(flag | negative)` and token cost. Treat passing as a regression precondition, not field calibration.

### 4. Execute the proposed routing-check repair trial *(Track 2)*

- **Gap & protocol:** [What gaps remain in our learning loop?](../../theory/questions/what-gaps-remain-in-our-learning-loop.md) records selective double-loop criterion revision as having a proposed first experiment with no completed run. The protocol is already specified in [How can we test whether an agent improves its own methods?](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md#a-first-experiment-repairing-a-misleading-routing-check).
- **Why low-hanging:** Requires no new framework architecture—assemble the compact frozen replay bundle (misleading routing/gate checks paired with sound checks whose failure traces have another cause, plus unseen proposals) and run via `commonplace-sub-worker`, reporting **operative revision**, **downstream gain**, and **selectivity** separately.

### 5. Record cost and context-regime metadata in unattended workflow runs

- **Gap & design:** Specified in [cost-per-yield-records-for-routine-controllers.md](../../reference/proposals/cost-per-yield-records-for-routine-controllers.md) (Options 1–2).
- **Why low-hanging:** `commonplace-review`, `commonplace-revise`, and `commonplace-task` already write structured run outputs. Adding a compact context-regime field (single-context vs sub-agent/headless crossing) plus coarse resource figures (calls, elapsed time, tokens where reported by the harness) alongside existing yield outputs is small, non-invasive, and preserves comparability before unattended runs accumulate without baselines.

## Not low-hanging right now

The remaining unsettled gaps require substantially heavier experimental or architectural work and stay out of quick-win scope:

- **Active inquiry and faithful local judgment under a budget** (Gap 2) — requires multi-arm tool-using inquiry evaluations where missing facts can flip verdicts and faithfulness is tested against rationalization (addressed in Track 1).
- **Credit assignment without a chain rule in a mixed prose-and-code store** (Gap 5) — implicit semantic coupling across instructions, code, and context budgets has no quick fix beyond incremental traceability such as active-slice manifests (Track 4) or site back-pointers ([decisions-bind-their-consumers-through-site-back-pointers.md](../../reference/proposals/decisions-bind-their-consumers-through-site-back-pointers.md)).
- **Whole-loop net gain and hypothesis payoffs without self-grading** (Gap 7) — requires multi-arm ablations with contamination and operator-inclusion controls ([ablation-baselines-for-the-declared-objective.md](../../reference/proposals/ablation-baselines-for-the-declared-objective.md)), aside from the cheap cost-recording prerequisite in Slice 5.
- **Outgrowing the hand-crafted bootstrap** (Gap 8) — long-horizon operator-removal and scaling test that depends on closing earlier transfer steps first.

---

Relevant Notes:

- [Closing the learning-loop gaps](./README.md) — part-of: parent workshop framing, authority boundaries, and empirical probe tracks
- [What gaps remain in our learning loop?](../../theory/questions/what-gaps-remain-in-our-learning-loop.md) — grounds: standing query whose eight unsettled gaps this scan triages
- [Triage a collection for maintenance](../../instructions/triage-collection-for-maintenance.md) — draws-on: read-only collection triage instruction targeted by Slice 1
- [Which old notes still earn their place?](../old-note-review/README.md) — evidenced-by: 2026-12-06 collection-triage comparison and next-test specification motivating Slice 1
- [Periodic connect-report mining](../../reference/proposals/periodic-connect-report-mining.md) — draws-on: second-pass adoption gate paired with Slice 1
- [Standalone retention and neighbor-duplication commands](../../reference/proposals/standalone-retention-and-neighbor-triage-commands.md) — draws-on: Option A standalone read-only criteria design for Slice 2
- [Calibrating semantic gates against labelled fixtures](../../reference/proposals/calibrating-semantic-gates-against-labelled-fixtures.md) — draws-on: non-leaking known-case regression design for Slice 3
- [How can we test whether an agent improves its own methods?](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md) — draws-on: proposed routing-check repair experiment for Slice 4 / Track 2
- [Cost-per-yield records for routine controllers](../../reference/proposals/cost-per-yield-records-for-routine-controllers.md) — draws-on: context-regime and coarse resource-figure recording design for Slice 5
- [Ablation baselines for the declared objective](../../reference/proposals/ablation-baselines-for-the-declared-objective.md) — see-also: explains why full whole-loop net-gain ablations remain outside quick-win scope
