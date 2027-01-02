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
