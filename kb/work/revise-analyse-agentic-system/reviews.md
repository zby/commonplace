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
