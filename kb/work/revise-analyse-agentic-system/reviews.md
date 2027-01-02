# Review comments and dispositions: Fable and Astra

Independent read-mode reviews of the initial `README.md`, `plan.md`, and
`file-inventory.md` via `commonplace-sub-worker` on 2027-01-02 (both runs
returned `status: checkout-changed` solely due to `kb/.obsidian/workspace.json`
outside the target; both answers were valid and inspected in full).

## Astra (`gpt-6.3-astra`) — 8 findings

Run dir: `kb/workflow-state/data/current/sub-worker/c32f46a0028844f5a54c05f7df6dd004`

| # | Summary | Disposition |
|---|---|---|
| 1 | Both `single-loop` and `double-loop` require the bounded system to select changes itself; neither applies to external selection or degenerate updates; a rewritten score ranking alternatives identically fails double-loop; distinguish inability to revise from lack of observed revision. | **Adopted** in `plan.md` §1.2 and §2 (`epistemic`). |
| 2 | "Enough for generate-and-test learning" overstated draft retention (satisfies retention only; still needs reject-capable test); conflating `automatic` with degenerate; unconditional entry and tested withdrawal can coexist; distinguish draft from within-episode plan; state horizon for partial use or accidental loss. | **Adopted** in `plan.md` §1.1, §1.4, and §2 (`memory`). |
| 3 | Evidence exclusions omitted "evidence of the wrong thing" (signal diagnostic of a different objective); timer can trigger an evidence-responsive update; preserve self-improvement's independent objective, horizon, 4 links, standing-vs-exercised, and reflection as architectural capacity. | **Adopted** in `plan.md` §1.5. |
| 4 | Requiring stated criticism before assessing theory-builder conditions 1–4 screens out fixed theories, score-selected variants, and unused critiques; keep conditional trigger for formulated theories, give general updates their own trigger, and keep reflection/autonomy/improved capacity outside theory routes. | **Adopted** in `plan.md` §1.7 and §2. |
| 5 | Runtime overlapped `trace-runtime.md` L36 ("Leave memory revisions to the memory analyst"); unclear who owns each fact and the composite conclusion; replace synthesis's "Where the runtime report supports it" with accepted reconciled findings; preserve specific attribution to theory criticism where claimed. | **Adopted** in `plan.md` §2 (explicit per-role ownership + synthesis gate wording). |
| 6 | Fixed 6-class list invites 6 mandatory searches; make classes illustrative and group shared control/decision/horizon/evidence; allow short scoped account when none found; keep verifiers unchanged; do a 3-case dry walkthrough before any paid run; commit method before new runs. | **Adopted** in `plan.md` §2 and §4 (step 6 dry walkthrough + step 7 commit gate). |
| 7 | Missed `kb/agentic-systems/COLLECTION.md` ("Theory account"), `test_classification_acceptance.py` L353/L375, `tests/commonplace/general` in README closure, and all 3 exception locations in `learning.md`. | **Adopted** in `README.md`, `plan.md`, and `file-inventory.md` §1. |
| 8 | Method revision is `overview.md` frontmatter `inputs-commit` (not `ARTIFACT.yaml`); transfer skill path is `kb/instructions/scan-agentic-system-transfer/SKILL.md`; add cross-method-commit caution to both landscape and transfer skills; list `refresh-agent-memory-review-taxonomy.md`; clarify `trace_learning` and `behavioral_authority: learning` neutrality in `agentic-system-memory-profile.md`. | **Adopted** in `plan.md` §3 and `file-inventory.md` §§1–2. |

## Fable (`claude-fable-5-2`) — 19 findings

Run dir: `kb/workflow-state/data/current/sub-worker/1b1c440827aa4f3fa372185e2ccffb0a`

| # | Summary | Disposition |
|---|---|---|
| 1 | Three analysts judged the same reject-capability fact with no owner for the composite per-class verdict. | **Adopted** in `plan.md` §2 (single owner per fact; `epistemic` Bounded conclusion + reconciled `synthesis`). |
| 2 | Planned runtime mission contradicted `trace-runtime.md` L36 ("Leave memory revisions to the memory analyst"). | **Adopted** — keep L36; runtime owns non-memory classes, memory owns memory revisions. |
| 3 | `workflow` was left unchanged despite README decision 1, and within-run product-under-revision loops fell between roles. | **Adopted** — add one sentence to `trace-workflow.md` for within-run product-under-revision revision paths and align `README.md`. |
| 4 | New lens duplicated existing `Conditional route fields` (L297–L298). | **Adopted** — extend L297–L298 in place; keep new section for classification rules only. |
| 5 | Replacement section lacked explicit applicability triggers per subsection. | **Adopted** — explicit trigger per subsection in `plan.md` §2. |
| 6 | "Automatic" was conflated with "degenerate"; `trace_learning` neutrality sentence risked disappearing when L338 is renamed. | **Adopted** — write "writes that no test can reject" and preserve explicit `write_agency`/`trace_learning` neutrality. |
| 7 | Reduced the test's 6 qualifying points to one phrase. | **Adopted** — include compact counts / does-not-count table in `agentic-analysis-records.md`. |
| 8 | `single-loop` would become an unsupported default negative; inapplicable to degenerate classes. | **Adopted** — 3 outcomes (`double-loop`, `single-loop` with bounded absence, or limit) + `inapplicable` for degenerate. |
| 9 | Missing "ranks nothing differently" exclusion, several-measures retention rule, and criteria-class double-counting rule. | **Adopted** in `plan.md` §1.2. |
| 10 | Multiple analysts could apply different claim boundaries (e.g., human inside vs. outside) and create false conflicts. | **Adopted** in `plan.md` §1.1 (state where test sits relative to boundary; boundary-only differences are not conflicts). |
| 11 | "Uninformative trigger" could be over-read as ruling out evidence-responsive updates; counterfactual test lacked evidence-status mapping. | **Adopted** in `plan.md` §1.5 (separate trigger from signal; `wired` vs. `observed`/`causally supported`). |
| 12 | Dropped within-episode plan/constraint counter-case from `behavior-determining-organization.md`. | **Adopted** in `plan.md` §1.4. |
| 13 | `delivery channel` → `consumption path` at `agentic-system-memory-report.md` L89 would list the path beside two of its parts; L95 uses `consumption channel`. | **Adopted** — use `channel` at L89 and L95. |
| 14 | "Effective update space" and "search direction" are not registered definitions; open-ended "fixed outside" has no stopping rule. | **Adopted** — keep as bounded mission prose (fixed items that found update routes depend on, as limits); fold search direction into L297; add `learning-inside-a-fixed-decomposition-inherits-its-mistakes.md` to vocabulary dependencies. |
| 15 | Fixed six-class checklist forces six negatives on simple systems. | **Adopted** — illustrative source-native classes; one bounded statement if none found. |
| 16 | Dropped synthesis gate, risking six non-establishment statements and six Limitations rows on simple systems. | **Adopted** — keep gate (reconciled records) and allow homogeneous unestablished properties to share one Limitations row. |
| 17 | Contract growth unbudgeted (~+60–90 lines); rehearsal optional. | **Adopted (with operator-gated rehearsal)** — set ~+40 net line budget for `agentic-analysis-records.md`; pair a mandatory 3-case dry walkthrough with an explicit operator decision point for a 2-target live rehearsal before closure. |
| 18 | Map reject-capable test, warning, direct update, and single-act judge-and-decline onto existing epistemic ledger columns with no new column. | **Adopted** in `plan.md` §2 (`epistemic`). |
| 19 | Inventory errors: missed `kb/agentic-systems/COLLECTION.md`, wrong path/reason for `scan-agentic-system-transfer`, misclassified `test_classification_acceptance.py`, understated `learning.md` / `learning` occurrences / `runtime-report.md` lines, unlisted checked-no-change files, `tests/commonplace/general` in README, re-pin HEAD (`b4d655809`), draft recheck clauses for vocabulary dependencies (including `operative-change`). | **Adopted** across `README.md`, `plan.md`, and `file-inventory.md`. |

### Note for definition owners (outside this workshop)

Fable flagged a potential wording tension between
`behavior-determining-organization.md` (Misuse Cases: *"Counting a persistent
product patch as learning … Retention and a changed starting state are not by
themselves evidence of learning"*) and `generate-and-test-learning.md` (a kept
draft that later rounds revise can be generate-and-test learning over the run).
This workshop does not edit definitions; during execution we will quote
`generate-and-test-learning.md`'s wording to workers rather than the misuse
case.

---

## Step 2 — Round 1 reviews of `agentic-analysis-records.md` (2027-01-02)

### Astra (`gpt-6.3-astra`) — 8 findings

Run dir: `kb/workflow-state/data/current/sub-worker/a637b5f8076148cb88a4cdcb41b7f4ff`

| # | Summary | Disposition |
|---|---|---|
| 1 | Row 2 forced the declaring analyst (`runtime`) to supply the composite classification and repeated class/decision/horizon/fixed constraints; horizon always required in Row 2 vs. conditional in L314; pathway/aspect/granularity sat only under self-improvement. | **Adopted** — Row 2 keeps source facts only; classification subsection reads records + annotations with composite judgment in applicable member conclusion; moved pathway/aspect/granularity into Update architecture; unified horizon wording. |
| 2 | Separate refusal alone could pass a random veto without judging candidate; "blind/accidental" blurred scheduled random self-mutation vs. corruption. | **Adopted** — test must evaluate whether candidate can make later work better; distinguished system-generated random change always kept (degenerate) from corruption/accident (outside learning). |
| 3 | Forced classification omitted unresolved retention/rejectability and known criterion-editing path with unknown deployment effects; several-measures clause risked requiring actual exercise for capacity. | **Adopted** — added `unresolved — reason` to both `update architecture` and `loop classification`; distinguished search miss from unresolved path; phrased several-measures around capacity ("can persist and govern") reserving exercise for observed claims. |
| 4 | External-selector consequence for self-improvement was implicit. | **Adopted** — stated that an external test can establish generate-and-test learning for the recipient, while attributing self-improvement through it requires the selector inside the boundary and all four links. |
| 5 | `wired` vs. `observed` vs. `causally supported` for Link 1 needed exact separation. | **Adopted** — `wired` for inspected dependency, `observed` for traced execution, `causally supported` only for a performed contrast isolating the signal. |
| 6 | `Independent properties` lacked a trigger; independence list duplicated L242; explanatory-reach needed scoping. | **Adopted** — added explicit trigger, removed duplicate sentence, scoped and moved explanatory-reach to `### Theory account`. |
| 7 | Condition 3 required revision/changed reliance, disqualifying unused critiques; Condition 4 freeze wording assigned freezing to the other system. | **Adopted** — separated attempted refutation + result (including survival, allowing unused critique to pass 3 and fail 4) from uptake under Condition 4 (including changed next test); fixed freeze wording. |
| 8 | Reflection omitted internal consumer and aspect granularity; autonomy categorically excluded users who judge products even if they also select retained changes. | **Adopted** — added internal consumer and granularity to Reflection; scoped Autonomy exclusion to problem-supplier/product-judge roles by operation. |

### Fable (`claude-fable-5-2`) — 15 findings

Run dir: `kb/workflow-state/data/current/sub-worker/e5ecd87dea8345888b5ad60d6f2f5b05`

| # | Summary | Disposition |
|---|---|---|
| 1 | Externally run test was not explicitly classified (risked being misread as degenerate or outside learning). | **Adopted** — added explicit external-test sentence after the four-way list. |
| 2 | "Blind/accidental change" over-excluded scheduled random self-mutation. | **Adopted** (same as Astra #2). |
| 3 | `single-loop` ("bounded absence") conflicted with L332 ("fixed constraints as limits, not open-ended evidenced absences"). | **Adopted** — tied `single-loop` to an `ABS-*` record covering all in-boundary origins; clarified fixed constraint is a route limit and does not by itself support `single-loop`. |
| 4 | Loop/architecture labels lacked explicit field names and risked colliding with `records.py` `_STATUS_FIELD` (`… conclusion status:`) and `ledger.py` `ARCHITECTURAL_STATUSES`. | **Adopted** — named `update architecture:` and `loop classification:` with full value sets and explicit non-collision note. |
| 5 | Argyris's terminal-objective questioning was listed under `Excludes`, reading as if objective revision disqualified double-loop. | **Adopted** — moved out of `Excludes` into its own "neither requires nor asserts" sentence. |
| 6 | `### Independent properties` had no applicability trigger. | **Adopted** (same as Astra #6). |
| 7 | Counts table mixed necessary conditions with examples and omitted the governing-decision clause. | **Adopted** — put necessary conditions in prose before the table and kept left cell for non-disqualifying cases only. |
| 8 | Redundancy between Row 2, L314, L332, L242, L347, L372. | **Adopted** (same as Astra #1 & #6). |
| 9 | Horizon parenthetical nested conflicting readings inside the gloss of the default. | **Adopted** — untangled default vs. non-default horizon wording. |
| 10 | Trigger "Applies to change-admission routes above" was ambiguous between Row 1 and Row 2. | **Adopted** — named Row 2 `Change-admission routes` and pointed the trigger to "routes in the second row above (change-admission routes)". |
| 11 | Trigger vs. evidence signal was required in Row 2 but defined only in conditional `Self-improvement attribution`. | **Adopted** — moved trigger-vs-signal rule into `### Update architecture and loop classification`. |
| 12 | Self-improvement fidelity: "later decisions" (not "later inputs"), wrong-objective signal wording, move pathway/aspect/granularity to Update architecture. | **Adopted**. |
| 13 | "Whole replacement meets this minimum" in Condition 1 was ambiguous. | **Adopted** — "A theory that can only be replaced whole still meets this minimum." |
| 14 | Explanatory-reach paragraph sat under `Independent properties` without an analyst action. | **Adopted** — moved to end of `### Theory account` with analyst action opening. |
| 15 | Step 3–4 compatibility clean except finding 4; add `behavioral_authority: learning` to neutrality sentence. | **Adopted** — added `behavioral_authority: learning` to L321. |

**Round 2 trigger:** Required changes were substantial (all 8 Astra + 15 Fable findings integrated, zero disagreements). Running Round 2 consultation on `agentic-analysis-records.md` before committing Step 2.

---

## Step 2 — Round 2 reviews of `agentic-analysis-records.md` (2027-01-02)

### Astra (`gpt-6.3-astra`) — 2 findings

Run dir: `kb/workflow-state/data/current/sub-worker/32cd1a2178ff45c793d0f2d2efcde850`

| # | Summary | Disposition |
|---|---|---|
| 1 | `loop classification` eligibility omitted `outside learning` under `inapplicable` and unresolved `update architecture` under `unresolved`, and did not explicitly exempt a cited criteria-class route from its own loop assessment unless independently material. | **Adopted** in `### Update architecture and loop classification`. |
| 2 | Condition 3 required blame placement even on survival; Condition 4 did not separate refutation (requiring revised/replacement theory next round) from survival (changed reliance or next test). | **Adopted** in `### Theory account` Conditions 3–4. |

### Fable (`claude-fable-5-2`) — 6 findings (2 pre-Step-3 fixes, 4 minor polish; no Round 3 needed)

Run dir: `kb/workflow-state/data/current/sub-worker/a005846e72e343369ab2d6e78c56c688`

| # | Summary | Disposition |
|---|---|---|
| 1 | Row 2 trigger ("admitting … changes") risked skipping degenerate routes with no admission step. | **Adopted** — defined Row 2 by installing a retained change, including routes with no admission decision (`unconditional`). |
| 2 | Unconditional entry with tested withdrawal lacked a stated `update architecture:` value. | **Adopted** — stated `generate-and-test learning` (governed decision: continued use, noting entry is untested), reserving `degenerate` for when no test governs either decision (separate lines if different classes). |
| 3 | External-test sentence under Self-improvement attribution read as contradictory on the same boundary. | **Adopted** — clarified that attribution needs a separately declared wider boundary containing the selecting process. |
| 4 | `loop classification` `inapplicable` / `unresolved` omitted `outside learning` and unresolved `update architecture`. | **Adopted** (same as Astra #1). |
| 5 | Frontmatter `description` phrase `"conditional learning"` parsed ambiguously. | **Adopted** — `"conditional update-architecture and theory assessments"`. |
| 6 | Theory-builder condition status lines had no stated field form (avoiding `_STATUS_FIELD` / duplicate-label collisions in `records.py`). | **Adopted** — added example form `- condition 3 conclusion status: observed`. |

**Round 2 conclusion:** Both reviewers confirmed zero validator collisions, zero retired names, and zero disagreements. All 8 small Round 2 fixes integrated; ready to commit Step 2 and proceed to Step 3.

---

## Step 3 — Round 1 reviews of job missions and member types (2027-01-02)

### Astra (`gpt-6.3-astra`) — 5 findings

Run dir: `kb/workflow-state/data/current/sub-worker/839e4e5a86694fea8a97f6107b1b1eb1`

| # | Summary | Disposition |
|---|---|---|
| 1 | `plan.md` still said epistemic cites memory records; memory-only routes lacked a verdict owner; memory Annotations whitelist omitted new fields; requiring both runtime and `EPI-` citations failed when only one supplies evidence. | **Adopted** — made `epistemic` single verdict owner (inspecting memory updates independently, declaring `EPI-` records for reconciliation, citing supplied runtime or locally declared `EPI-` records as available); gave `memory` conditional source facts for memory revisions in Write side without verdicts; aligned `plan.md`; `synthesis` carries a Limitations row rather than inventing a verdict if a memory-declared route has no connected epistemic verdict. |
| 2 | `trace-epistemic.md` nested theory assessment under change-admission routes (missing fixed theories) and repeated the single-loop absence rule. | **Adopted** — gave formulated theories (including fixed theories) an independent sentence and deferred the `ABS-*` rule to the contract. |
| 3 | `agentic-system-synthesis.md` omitted `unresolved` update architecture, paraphrased the search-miss value, and used one common gate that could trigger self-improvement boilerplate or suppress independently material properties. | **Adopted** — deferred to contract controlled values and gated each property on its own contract trigger / accepted member finding. |
| 4 | `trace-workflow.md` restricted the within-run retention question to failure/rejection paths, missing normal multi-round revisions. | **Adopted** — applied to any revision across rounds in the traced workflow, citing the runtime route where declared and leaving classification to epistemic. |
| 5 | `trace-runtime.md` restated grouping without requiring one admission mechanism. | **Adopted** — deferred to the record contract's conditional fields and grouping rule. |

### Fable (`claude-fable-5-2`) — 11 findings

Run dir: `kb/workflow-state/data/current/sub-worker/5d6aea19fe29435b90ad81545fb21fcc`

| # | Summary | Disposition |
|---|---|---|
| 1 | Memory-only change-admission routes lacked an `update architecture:` verdict owner; "degenerate write" in `analyse-memory.md` sounded like memory classifies. | **Adopted** (same as Astra #1; reworded to "a write no test can reject" and explicitly forbade verdict lines in `memory`). |
| 2 | Synthesis gate made 6 property statements mandatory for almost every memory-bearing system. | **Adopted** (same as Astra #3). |
| 3 | Self-improvement, reflection, autonomy, and `improved capacity` lacked an analyst owner when material. | **Adopted** — assigned to `epistemic` when a system claim or supported path makes the property material (no untriggered obligation). |
| 4 | Synthesis gate cited "records" while verdicts live in `epistemic` Bounded conclusion. | **Adopted** — gated on accepted member verdicts, carried unchanged with citations to the route records the verdict cites. |
| 5 | Dual ownership of theory-builder conditions (`agentic-system-runtime-report.md` L55/L61 vs. `trace-epistemic.md`) and no stated home in `epistemic` block 5. | **Adopted** — removed theory fields from runtime type L55/L61 (delegated to epistemic) and added `theory-builder conditions 1–4` lines to epistemic block 5. |
| 6 | Epistemic ledger mapping covered only direct updates, read as sufficient, and omitted governed decision column. | **Adopted** — replaced with non-sufficiency note, governed decision in `transition or check target`, `retention` for unconditional write, `behavior/policy adaptation` for direct update, and linked rows. |
| 7 | Within-run product under revision overlapped runtime, memory, and workflow. | **Adopted** — scoped memory to material inside memory scope (compaction summaries, within-episode plans/constraints); workflow cites runtime route record where declared. |
| 8 | Memory mission asked for annotations not permitted by `agentic-system-memory-report.md` Annotations list. | **Adopted** — moved runtime-route memory facts to Write side citing those records. |
| 9 | Missions partially restated contract rules (`trace-runtime.md` fields, `trace-epistemic.md` `ABS-*` and decider overlap, per-route vs. per-class). | **Adopted** — deferred fields/rules to contract; epistemic takes decision roles from runtime where declared and adds boundary placement, per class of changes. |
| 10 | Epistemic block 5 lacked a bounded statement when no class of changes is assessed. | **Adopted** — added bounded-scope fallback sentence to epistemic block 5. |
| 11 | Minor wording: `change-admission route` in `trace-runtime.md`, `unresolved` and controlled values in `synthesis.md`, `write_agency` in `memory-profile.md` neutrality sentence. | **Adopted** across all three files. |

**Round 2 trigger:** Required changes were substantial (all 5 Astra + 11 Fable findings integrated, zero disagreements). Running Round 2 consultation on Step 3 before committing.

---

## Step 3 — Round 2 reviews of job missions and member types (2027-01-02)

### Astra (`gpt-6.3-astra`) — 3 findings

Run dir: `kb/workflow-state/data/current/sub-worker/1887a2b689e041289454d3a7e7cde2af`

| # | Summary | Disposition |
|---|---|---|
| 1 | `trace-epistemic.md` told epistemic to declare an `EPI-` record for every independently found memory revision, risking duplicating a supplied runtime route. | **Adopted** — cite supplied runtime route when it identifies the same operation; declare `EPI-` only for newly identified routes or distinct material parts. |
| 2 | `agentic-system-epistemic-report.md` Terms defined material routes more narrowly than the mission, risking excluding non-truth-apt degenerate routes (e.g., timer-installed random setting). | **Adopted** — added change-admission routes (preserving the routine bookkeeping exemption) to the material-route definition. |
| 3 | `trace-epistemic.md` and `agentic-system-epistemic-report.md` paired both verdicts for every assessed class, clashing with the contract's exemption for cited criteria-class routes. | **Adopted** — require `update architecture:` for each applicable class and `loop classification:` where the record contract requires it. |

### Fable (`claude-fable-5-2`) — 8 findings (3 pre-commit, 5 polish; zero Step 4 blockers)

Run dir: `kb/workflow-state/data/current/sub-worker/6d8958fbd683462596cb30e0bab7872a`

| # | Summary | Disposition |
|---|---|---|
| 1 | `agentic-system-synthesis.md` fallback covered only memory-declared routes without an epistemic verdict, omitting workflow-declared routes. | **Adopted** — widened fallback to "memory- or workflow-declared change-admission route". |
| 2 | `trace-epistemic.md` formulated-theory trigger risked four status lines per static instruction route on simple systems. | **Adopted** — allowed grouping routes sharing evidence/status and one bounded statement for fixed theories with no criticism or change route. |
| 3 | `agentic-system-memory-report.md` Write side made product-vs-organization a per-mechanism obligation on ordinary fact stores. | **Adopted** — gated on cases where the distinction is open (retained work products, compaction summaries, within-episode plans/constraints, or where self-improvement depends on it). |
| 4 | `analyse-memory.md` appeared to move permitted Annotation fields into Write side. | **Adopted** — annotate fields Annotations permits; put remaining change-admission facts in Write side citing the runtime record. |
| 5 | `agentic-system-epistemic-report.md` Block 5 needed to clarify that `theory-builder conditions 1–4` lines use the record contract's conclusion-status values (not architectural statuses). | **Adopted** in Block 5. |
| 6 | Ledger mapping did not distinguish winner-choosing candidate-change comparison (`disposition/acceptance`) from material selection for use (`operational admission/selection/consumption`). | **Adopted** in `agentic-system-epistemic-report.md` ledger mapping. |
| 7 | `analyse-memory.md` restated `agentic-system-memory-report.md` Write side list. | **Adopted** — kept full list in the type; slimmed mission to mission-specific scope/caution/annotation-split rules. |
| 8 | `"Provisional"` in `analyse-memory.md` L10, `trace-epistemic.md` L10, `trace-workflow.md` L11 predates Step 3. | **Deferred** (pre-existing wording outside Step 3 scope, per Fable's recommendation). |

**Step 6 walkthrough note (from Fable):** In walkthrough Case (b) (automatic entry with tested withdrawal), verify that `synthesis`'s "connected by reconciliation" holds for a `MEM-`/`EPI-` supersession in either direction.

**Round 2 conclusion:** Both reviewers confirmed zero validator collisions, zero impossible cross-member citations, zero retired names, and zero disagreements. All 10 applicable polish fixes integrated; ready to commit Step 3 and proceed to Step 4.

---

## Step 4 — Reviews of maintainer, collection, consumer, collision, and test files (2027-01-02)

### Astra (`gpt-6.3-astra`) — 1 finding

Run dir: `kb/workflow-state/data/current/sub-worker/da877aeaad284ca3b868e552ef6d620d`

| # | Summary | Disposition |
|---|---|---|
| 1 | `synthesize-agent-memory-landscape/SKILL.md` scoped the prose caution to "across method commits", missing single-commit older selections. | **Adopted** — phrased as "Interpret each run's prose assessments under the method identified by `inputs-commit` in its `overview.md` frontmatter". |

### Fable (`claude-fable-5-2`) — 8 findings (0 blockers; 4 pre-commit fixes, 4 polish)

Run dir: `kb/workflow-state/data/current/sub-worker/a5d1accbce594e179e714560c4fb5c8b`

| # | Summary | Disposition |
|---|---|---|
| 1 | Historical-`learning` caution pointed at the wrong misreading across `learning.md` and both skills; real risk is reading pre-revision `learning` outcome judgments as process claims. | **Adopted** across `learning.md`, `synthesize-agent-memory-landscape/SKILL.md`, and `scan-agentic-system-transfer/SKILL.md`. |
| 2 | Landscape skill's prose caution sat in step 4 (matrix queries) instead of step 5 (prose reading). | **Adopted** — moved to step 5 with per-set `overview.md` `inputs-commit` qualifier. |
| 3 | Transfer skill's step 0 note attached by semicolon to the checkout requirement, making it look like an unconditional checkout gate. | **Adopted** — separated after "Do not infer substantive findings from the overview" and noted no checkout is needed for this reading. |
| 4 | `maintain-analysis-method.md` Vocabulary dependencies lead-in said "registered definition" and "supplied record contract", omitting theory notes, collision records, and member types. | **Adopted** — updated lead-in and named contract BAP fields + memory report channel wording in Behavioral authority entry. |
| 5 | Four recheck clauses in `maintain-analysis-method.md` (generate-and-test, single/double-loop, operative change, reflective system) blurred checkable points. | **Adopted** across all four entries. |
| 6 | `learning.md` L18 lacked link to `agentic-analysis-records.md`, said "field name" instead of "assessment label", and had no schema-revision trigger for v2 identifiers. | **Adopted** in `learning.md` L18 and L28. |
| 7 | `kb/agentic-systems/COLLECTION.md` pointed to Learning and update architecture without naming `Conditional route fields`. | **Adopted** in `COLLECTION.md` L62–65. |
| 8 | `maintain-analysis-method.md` Vocabulary dependencies had no entry for `learning.md` (`improved capacity` label). | **Adopted** — added `Learning collision record` entry. |

**Step 4 conclusion:** Zero blockers, zero disagreements, no Round 2 needed. All 9 findings integrated cleanly; ready to commit Step 4 and run the Step 6 three-case dry walkthrough.
