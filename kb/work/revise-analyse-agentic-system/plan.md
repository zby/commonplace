# Plan: Revise `analyse-agentic-system`

This plan designs the update of Commonplace's `analyse-agentic-system` method
to match the definitions and agentic-system theory revised between `96589a00b`
(2026-12-21) and `b4d655809` (2027-01-02; three unrelated theory notes are
uncommitted in the working tree at framing time and are not inputs). It follows
[maintain-analysis-method.md](../../agentic-system-analyses/instructions/maintain-analysis-method.md)
and [ADR 117](../../reference/adr/117-plans-derive-their-structural-jobs-from-the-type.md)
(state each rule once, in its owner).

Revised after independent review by Fable (`claude-fable-5-2`) and Astra
(`gpt-6.3-astra`); see [reviews.md](./reviews.md) for all findings and
dispositions.

## 1. Conceptual shifts to operationalize

Since the last method update (`96589a00b`), seven changes in Commonplace's
definitions and understanding of agentic systems require updating the method
contracts:

1. **Generate-and-test learning and degenerate cases**
   ([generate-and-test-learning.md](../../theory/definitions/generate-and-test-learning.md),
   [anatomy-of-the-generate-and-test-learning-loop.md](../../theory/anatomy-of-the-generate-and-test-learning-loop.md)):
   - Distinguish **generate-and-test learning** (candidate changes generated, a
     test that can reject as its own event governs adoption or continued use,
     and accepted changes are retained and affect later work) from **degenerate
     cases** (retained changes affecting later work without a reject-capable
     test: direct updates such as unconditional gradient steps, writes that no
     test can reject such as unconditional logs or count-triggered installs,
     and switching without separate rejection) and **outside cases** (output
     only delivered, stored change never used, blind or accidental change).
   - **Never conflate `automatic` with `degenerate`.** Software/model admission
     behind a validator or judge that can refuse is generate-and-test learning;
     `write_agency` and `trace_learning` do not decide rejectability, exercised
     learning, or benefit.
   - Supply a compact **counts / does-not-count table** in the record contract
     so workers can apply all six qualifying points without following
     background links:
     - *Counts:* verdict can block, discard, or undo after trial use over the
       candidates the test is specified to handle (even if the current
       generator never trips it); rejection is its own event; first filter on a
       necessary condition (syntax, viability, feasibility); score comparison
       or ranking choosing a winner; proof check, unit test, match, or reviewer
       verdict (need not establish correctness); one act that both judges and
       declines (need not be a separate stage or actor); a generator computing
       only one candidate if a test can still refuse it.
     - *Does not count:* a check that cannot refuse any permitted input; a
       warning that cannot block installation; moving straight to a new
       candidate without a separate refusal; recording scores while installing
       every candidate; a count/timer trigger that starts an install without
       judging the candidate; describing an update as a choice among
       alternatives or in variation–selection–retention terms alone.
   - Name the **system**, **class of changes** (source-native, grouped when
     control, governed decision, horizon, and evidence agree; split when they
     differ), **governed decision** (entry vs. continued use — unconditional
     entry and tested withdrawal can coexist for the same object), and
     **horizon** when shorter than the default (the system's whole future or
     until purposeful removal, or when readings conflict such as accidental
     loss or partial use).
   - State where the test sits relative to the declared claim boundary and
     separate human vs. computational contributions. A classification that
     differs from another analyst's only by boundary is stated as such, not as
     a conflict.
   - Do not use retired names (`selection-based learning`, `proposal-selection
     improvement loop`).

2. **Single-loop vs. double-loop learning**
   ([single-loop-and-double-loop-learning.md](../../theory/definitions/single-loop-and-double-loop-learning.md),
   [double-loop.md](../../reference/vocabulary-collisions/double-loop.md)):
   - Applies **only** to a named class of changes governed by generate-and-test
     learning **where the bounded system selects the changes itself**. Identify
     the selector first: apply **neither** label to external selection (e.g.,
     an external script selecting a model's checkpoint) or to degenerate
     updates (`inapplicable`), and leave unresolved selector control open.
   - Three explicit outcomes so `single-loop` is never an unsupported default:
     - `double-loop`: requires a positive route stating (i) what can bring the
       working criterion into question, (ii) what considers it, (iii) what
       change to the criterion can follow, and (iv) evidence that the revision
       can change later rankings or admissibility for that class. For
       several-measures criteria, a change in what counts must be retained and
       govern later decisions of that class. Cite the criteria-class route
       record rather than declaring a duplicate record; whether that criteria
       route is itself single- or double-loop is a separate question assessed
       only if material.
     - `single-loop`: requires a bounded absence of a criterion-revision route
       within the declared boundary; distinguish inability to revise from lack
       of an observed revision.
     - Otherwise: `no criterion-revision route found within the inspected
       boundary` (recorded as a limit, not `single-loop`).
   - Exclude nested loops under a fixed outer criterion, reversing a single
     verdict under the same criterion, a successor criterion that ranks nothing
     differently, external human criterion changes outside the declared
     boundary, and Argyris's wider sense of questioning terminal objectives.

3. **`learning` process-vs-outcome separation**
   ([learning.md](../../reference/vocabulary-collisions/learning.md)):
   - Reserve `learning` for the **process** (a retained change that alters
     later behavior). Use `improvement` or `improved capacity` for the
     **outcome**; never use `learns` to mean `improves`.
   - Rename the report assessment label in `agentic-analysis-records.md` from
     `learning` to `improved capacity`, keep the `trace_learning` clarification
     beside the learning/update rules, and retire all three exception mentions
     in `kb/reference/vocabulary-collisions/learning.md` (L12, L18, L28).
   - Keep `trace_learning` and `behavioral_authority: learning` unchanged in
     `memory-profile` (`version: 2`).

4. **Retention decoupled from behavior-determining organization**
   ([behavior-determining-organization.md](../../theory/definitions/behavior-determining-organization.md),
   [operative-change.md](../../theory/definitions/operative-change.md)):
   - A product under revision (such as a draft revised across rounds of one
     run) satisfies **retention** over that run—if revisions also face a
     reject-capable test, that is generate-and-test learning over the run
     (unconditional revisions are degenerate; tested output only delivered is
     outside learning)—without entering the system's behavior-determining
     organization, so revising it is not self-improvement.
   - Include the counter-case beside the exclusion: a **plan or constraint**
     kept within an episode governs later inputs and *can* belong to
     behavior-determining organization when assessed over that shorter horizon.
   - A work product enters behavior-determining organization only when the
     system retains and consumes it to shape how it operates on later inputs.

5. **Evidence bearing on an improvement objective**
   ([evidence-bearing-on-an-improvement-objective.md](../../theory/definitions/evidence-bearing-on-an-improvement-objective.md),
   [self-improving-system.md](../../theory/definitions/self-improving-system.md)):
   - Preserve the existing self-improvement subsection's independent objective,
     explicit horizon, four causal links, and standing-capacity vs. exercised
     distinction, plus reflection as a two-way architectural capacity even
     without an exercised update.
   - Separate **trigger** from **evidence signal**: a timer or count can
     initiate an update whose content still depends on evidence bearing on the
     objective. Exclude uninformative triggers alone, idle evidence, and
     evidence diagnostic of a *different* objective (ask which objective the
     signal diagnoses).
   - Map the counterfactual test (hold incumbent and other updater inputs
     fixed; removing or replacing the evidence changes the update or its
     distribution) onto existing evidence statuses: an inspected updater whose
     output depends on the evidence supports `wired` for link 1; `observed` or
     `causally supported` requires run evidence or a performed comparison.
   - Update architecture attaches to a named pathway, target aspect, and
     granularity, not to a whole system. Keep improvement evidence and
     attribution separate, including for direct updates.

6. **Fixed constraints of found update routes and search direction**
   ([learning-inside-a-fixed-decomposition-inherits-its-mistakes.md](../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md)):
   - Keep both as bounded mission prose rather than new registered terms:
     - Fold **who directs search** (noticing problems, selecting targets,
       proposing candidates) into the existing `Conditional route fields` row
       (L297: who proposes, decides, and can veto; improvement triggers).
     - Bound **fixed constraints** to the fixed items that *found* update
       routes depend on (the criterion, candidate representation, or task
       decomposition), recorded as limits rather than open-ended evidenced
       absences.

7. **Theory builder's scoped role and channel wording**
   ([theory-builder.md](../../theory/definitions/theory-builder.md),
   [behavioral-authority.md](../../theory/definitions/behavioral-authority.md)):
   - Keep `### Theory account` as a conditional subsection triggered by routes
     involving formulated theories (L299), assessing `theory-builder conditions
     1–4` independently (including bounded failures—fixed theories,
     score-selected variants, unused critiques—and opaque processing), while
     giving general update routes their own applicability trigger and keeping
     `reflection`, `computational autonomy`, and `improved capacity` as
     independent assessments not confined to theory routes.
   - In `agentic-system-memory-report.md`, use `channel` at L89 (where
     selection is already listed separately) and align `consumption channel` at
     L95.

## 2. Design boundaries and ADR 117 ownership

Per [ADR 117](../../reference/adr/117-plans-derive-their-structural-jobs-from-the-type.md)
and [maintain-analysis-method.md](../../agentic-system-analyses/instructions/maintain-analysis-method.md),
each rule is stated once in its owning file and each analytical fact has one
owner so `runtime`, `memory`, `epistemic`, and `workflow` do not collide:

### Fact ownership across the four analyst roles

- **`runtime`** declares non-memory change-admission routes (preserving
  `trace-runtime.md` L36: "Leave memory revisions to the memory analyst"),
  names their source-native class of changes, records who directs search /
  proposes / decides / can veto and human vs. computational contributions, and
  notes fixed constraints (criterion, representation, task decomposition) that
  found update routes depend on. Class examples are illustrative, not a fixed
  six-item checklist; systems with no found update route get one bounded
  statement naming the searched scope (as a limit).
- **`memory`** owns memory-revision routes, retention, later consumer, horizon,
  and product-under-revision vs. behavior-determining organization (including
  within-episode plans/constraints) for memory objects. It annotates runtime's
  routes rather than re-judging epistemic tests.
- **`epistemic`** owns the test/disposition judgment: whether an evaluator or
  check can reject as its own event, the governed decision (entry vs.
  continued use), who selects relative to the declared boundary, whether the
  working criterion is `double-loop`, `single-loop` (with bounded absence),
  unresolved, or `inapplicable`, non-truth-apt adaptation routes, and scoped
  `theory-builder conditions 1–4`. Maps directly onto existing ledger columns
  with **no new column or controlled value**:
  - reject-capable test → `disposition/acceptance` row whose possible result
    includes rejection and whose implemented force is not `advisory`;
  - warning that cannot block → `advisory`;
  - direct update → existing `behavior/policy adaptation` function;
  - one act that both judges and declines → linked rows (already permitted).
- **`workflow`** remains selective for one representative multi-step workflow,
  with one added sentence: when the traced workflow has a rejection/revision
  path over a product under revision (e.g., a draft revised across rounds),
  record what is kept and reused within the run versus delivered-only output.
- **Composite per-class classification:** `epistemic` is the single owner of
  `update architecture:` and `loop classification:` verdicts in its `Bounded
  conclusion` (citing supplied `runtime` or locally declared `EPI-` records as
  available, including memory-revision routes found by epistemic's own
  inspection so reconciliation states identity), `memory` records the
  memory-revision source facts without issuing verdicts, and `synthesis`
  carries accepted member verdicts unchanged (and carries a Limitations row
  without composing a verdict if a memory-declared route has no connected
  epistemic verdict).

### File-by-file ownership table

| Owner | Responsibility in this revision |
|---|---|
| `kb/agentic-system-analyses/instructions/agentic-analysis-records.md` | Extend `## Conditional route fields` (L297–L299) to sharpen rejection ability, governed decision, class/horizon, and search direction; replace `## Theory account` with `## Learning and update architecture` containing conditional subsections with explicit triggers (`### Update architecture and loop classification` for L298 routes, `### Theory account` for L299 routes, `### Self-improvement attribution` when attributing/qualifying self-improvement, and `### Independent properties` for `improved capacity`, `reflection`, `computational autonomy`); add the compact test counts/does-not-count table and `trace_learning`/`write_agency` neutrality sentence; update frontmatter `description`. **Net length budget: ~+40 lines** (cut redundant prose in L297–L379). |
| `kb/agentic-system-analyses/instructions/analyse-agentic-system/jobs/trace-runtime.md` | Keep L36 ("Leave memory revisions to the memory analyst"); trace non-memory change-admission routes by source-native class of changes (illustrative examples only; one bounded statement if none found), who directs search/problem selection, and bounded fixed constraints that found update routes depend on. |
| `kb/agentic-system-analyses/types/agentic-system-runtime-report.md` | Update references to the renamed contract section at L15 ("theory assessments"), L54, and L59–60 ("admission and theory fields") to "learning and update architecture" / "admission and learning fields". |
| `kb/agentic-system-analyses/instructions/analyse-agentic-system/jobs/analyse-memory.md` | Distinguish retained products under revision from behavior-determining organization (including within-episode plans/constraints), and record retention, later consumer, horizon, and whether a write is governed by a reject-capable test or has no test that can reject (never equating `automatic` with degenerate). |
| `kb/agentic-system-analyses/types/agentic-system-memory-report.md` | Align L89 (`delivery channel` → `channel`) and L95 (`consumption channel` → `channel`), and align Write side wording with retention/horizon/organization without duplicating record-contract rules. |
| `kb/agentic-system-analyses/instructions/analyse-agentic-system/jobs/trace-epistemic.md` | Trace whether each check/evaluator can reject as its own event governing entry or continued use, who selects relative to the boundary, single-loop vs. double-loop criterion revision (with bounded-absence rule), non-truth-apt adaptation, and scoped theory-builder conditions vs. score-only generate-and-test. |
| `kb/agentic-system-analyses/types/agentic-system-epistemic-report.md` | Update independence wording (L96: `improved capacity` vs. `learning`); state the ledger mapping for reject-capable tests, advisory warnings, direct updates, and single-act judge-and-decline without adding columns or changing `ledger.py`; align Bounded conclusion with per-class update/loop conclusions. |
| `kb/agentic-system-analyses/instructions/analyse-agentic-system/jobs/trace-workflow.md` | Add one sentence: when a traced rejection/revision path keeps a product under revision across rounds, state what is retained and reused within the run versus delivered-only output. |
| `kb/agentic-system-analyses/types/agentic-system-synthesis.md` | Replace "Where the runtime report supports it" with "Where accepted reconciled records support it"; keep the gate so systems with no update route emit one bounded sentence instead of six negatives; state separately per applicable route/class: generate-and-test learning vs. degenerate update architecture, single/double-loop where applicable, self-improvement at the declared boundary, reflection, computational autonomy, scoped theory-builder conditions 1–4, and improved capacity (preserving specific attribution to theory criticism where claimed); allow homogeneous unestablished properties to share one Limitations row; fix L43 `learning` outcome wording. |
| `kb/agentic-system-analyses/types/agentic-system-memory-profile.md` | Add one clarifying sentence (without changing axes, controlled values, or schema) that neither `trace_learning` nor `behavioral_authority: learning` settles rejectability, exercised learning, or improved capacity. |
| `kb/agentic-system-analyses/instructions/maintain-analysis-method.md` | Expand `## Vocabulary dependencies` with recheck clauses for `generate-and-test-learning`, `single-loop-and-double-loop-learning`, `self-improving-system`, `behavior-determining-organization`, `evidence-bearing-on-an-improvement-objective`, `operative-change`, `reflective-system`, `behavioral-authority`, and `learning-inside-a-fixed-decomposition-inherits-its-mistakes`. |
| `kb/reference/vocabulary-collisions/learning.md` | Retire the `agentic-analysis-records.md` `learning`-field exception across all three locations (Senses L12, Why these uses are retained L18, When to reconsider L28), noting that pre-revision retained analyses used `learning` for improved capacity. |
| `kb/agentic-systems/COLLECTION.md` | Update L62–64 ("read the Theory account in the shared record contract") to point to the updated section / subsection cleanly. |
| `kb/agentic-systems/instructions/synthesize-agent-memory-landscape/SKILL.md` | Add a short cross-method-commit caution (referencing `overview.md` frontmatter `inputs-commit`) for prose `learning` vs. `improved capacity` and omitted generate-and-test / loop assessments in pre-revision sets. |
| `kb/instructions/scan-agentic-system-transfer/SKILL.md` | Add a short cross-method-commit note in step 0 so historical sets are interpreted against their `overview.md` `inputs-commit` method without inferring absence from omitted later assessments. |
| `tests/commonplace/agentic_analysis/test_classification_acceptance.py` | Update the synthesis fixture and assertion at L346–376 from `"Learning is not established as improved capacity"` / `"Learning is not established"` to `"Improved capacity is not established"`, preserving the other independent assertions and v2 profile values. |

### `learning` occurrence map (so every use is classified once)

| File & line | Current text / sense | Planned disposition |
|---|---|---|
| `agentic-analysis-records.md` frontmatter `description` | `"conditional theory assessments"` | Update to `"conditional learning, update-architecture and theory assessments"`. |
| `agentic-analysis-records.md` L156 | `"absence of learning through other retained material"` (process sense) | Keep. |
| `agentic-analysis-records.md` L230 | `"learning authority"` (profile behavioral-authority sense) | Keep. |
| `agentic-analysis-records.md` L242 | `"Keep learning, reflection, autonomy and self-improvement..."` (outcome sense) | Rename to `improved capacity` (alongside `generate-and-test learning` as a separate process claim). |
| `agentic-analysis-records.md` L338 | `Learning \| Under learning: improved capacity for future action...` | Rename to `Improved capacity` (`improved capacity`); relocate the `trace_learning` neutrality note to the update-architecture subsection. |
| `agentic-analysis-records.md` L346, L373 | `"independently of learning, reflection and autonomy"` / `"Learning, reflection, autonomy and self-improvement"` | Update to distinguish `generate-and-test learning`, `improved capacity`, `reflection`, `autonomy`, and `self-improvement`. |
| `agentic-system-epistemic-report.md` L96 | `"independence of learning, reflection, autonomy, self-improvement and theory-builder conclusions"` | Update to `generate-and-test learning, improved capacity, reflection, autonomy, self-improvement and theory-builder conclusions`. |
| `agentic-system-synthesis.md` L43 | `"For learning and self-improvement findings..."` | Clarify process (`generate-and-test learning` / updates) and outcome (`improved capacity`) findings alongside `self-improvement`. |
| `test_classification_acceptance.py` L353, L375 | `"Learning is not established as improved capacity"` / `"Learning is not established"` | Update to `"Improved capacity is not established"`. |
| `kb/reference/vocabulary-collisions/learning.md` L12, L18, L28 | Temporary exception for analysis records' `learning` field | Retire exception; preserve historical note for pre-revision retained sets. |

### Explicitly out of scope for this pass

- **No new analyst role or layout change:** `plan.yaml`, `agentic-system-analysis-set.md`, `workflow.py`, and `rules.py` keep the four analyst roles (`runtime`, `memory`, `epistemic`, `workflow`).
- **No `memory-profile` schema bump (`version: 2` stays unchanged):** The 10 controlled axes, `agentic-system-memory-profile.schema.yaml`, `src/commonplace/lib/systems_matrix.py`, and `scripts/build_systems_matrix.py` stay untouched so existing ~250 retained profiles remain directly comparable.
- **No reruns or edits to retained analyses:** Frozen sets under `kb/agentic-system-analyses/retained/` remain untouched until compute is available for rerunning them.
- **No `SKILL.md` invocation-adapter changes** (`kb/agentic-system-analyses/instructions/analyse-agentic-system/SKILL.md` delegates analytical rules to `plan.yaml`, `jobs/`, and `types/`).

## 3. Cross-method compatibility and historical sets

Retained sets produced before this method commit remain valid and frozen:
- Each set's method revision is recorded in `overview.md` frontmatter
  `inputs-commit` (while `ARTIFACT.yaml` pins member SHA-256 hashes).
- Downstream consumers (`synthesize-agent-memory-landscape` and
  `scan-agentic-system-transfer` step 0) must interpret prose findings against
  the method at `overview.md`'s `inputs-commit`—reading historical `learning`
  outcome judgments against their evidence rather than assuming the new
  label, and never treating omitted generate-and-test or single/double-loop
  assessments in older sets as evidenced absence.

## 4. Execution sequence

After each implementation step below (steps 2, 3, and 4), run an independent
review with Fable (`fable`) and Astra (`codex-astra-6-3`) via
`commonplace-sub-worker`, record their findings and dispositions in
[reviews.md](./reviews.md), and integrate accepted feedback. If the required
changes are substantial or the consultants disagree on a point, run another
consultation round before committing; once clean, commit that step before
moving to the next step.

1. **Plan review (complete):** Fable and Astra reviewed this plan and
   `file-inventory.md`; all findings are dispositioned in [reviews.md](./reviews.md).
2. **Edit the single-owner contract first:** `agentic-analysis-records.md`
   (within the ~+40 net line budget). Verify every term against `AGENTS.md` and
   `kb/reference/vocabulary-collision-ledger.md`, and verify workers need not
   follow background links to apply any rule. **Consult Fable and Astra and
   integrate feedback.**
3. **Update job missions and member types:** `trace-runtime.md`,
   `agentic-system-runtime-report.md`, `analyse-memory.md`,
   `agentic-system-memory-report.md`, `trace-epistemic.md`,
   `agentic-system-epistemic-report.md`, `trace-workflow.md`,
   `agentic-system-synthesis.md`, and `agentic-system-memory-profile.md`.
   **Consult Fable and Astra and integrate feedback.**
4. **Update maintainer, collection, consumer, collision, and test files:**
   `maintain-analysis-method.md`, `kb/reference/vocabulary-collisions/learning.md`,
   `kb/agentic-systems/COLLECTION.md`,
   `kb/agentic-systems/instructions/synthesize-agent-memory-landscape/SKILL.md`,
   `kb/instructions/scan-agentic-system-transfer/SKILL.md`, and
   `tests/commonplace/agentic_analysis/test_classification_acceptance.py`.
   **Consult Fable and Astra and integrate feedback.**
5. **Validate and test:**
   - Run `commonplace-validate` on every edited Markdown file.
   - Run `uv run pytest tests/commonplace/general tests/commonplace/agentic_analysis`
     and `uv run ruff check .`.
   - Confirm `test_instruction_composition.py` passes.
6. **Three-case dry walkthrough (before any paid run):** Walk through (a) a
   delivered-only tested answer, (b) automatic entry with tested withdrawal,
   and (c) an externally selected checkpoint, checking which member records
   each fact and what `synthesis` concludes.
7. **Commit method changes before any new run** (required by
   `maintain-analysis-method.md`).
8. **Rehearsal decision point:** Decide with the operator whether to run a
   bounded live rehearsal on two small targets (one with no update route to
   check boilerplate; one with both a direct update and a gated update) and
   compare attempts/rounds against their pre-revision retained sets before
   closing the workshop.
