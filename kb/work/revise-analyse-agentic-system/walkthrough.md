# Step 6: Three-case dry walkthrough

Dry walkthrough of the revised `analyse-agentic-system` method (`cdaff45fe`,
`b3f3bdb48`, `93a291568`) on three boundary cases from [plan.md](./plan.md)
§4 step 6, checking single-owner fact capture, validator compatibility,
reconciliation behavior, and synthesis carriage.

## Case (a): Delivered-only tested answer

**Scenario:** An agent generates candidate code patches or answers, runs a unit
test that can reject failing candidates, and returns the passing output to the
caller without retaining it for later invocations (and without multi-round
re-use of a kept draft across runs).

| Member | What it records |
|---|---|
| `runtime` | Declares `RT-RTE-answer-check` (ordinary invocation + check/return). Records decision roles (model proposes, test script can veto) and that the output is delivered only, not installed as a retained change. Gives one bounded statement naming the searched scope if no non-memory change-admission route is found. |
| `memory` | Thin memory boundary; records no retained write route for the delivered answer. |
| `workflow` | If the traced workflow has a multi-round rejection/retry loop, states that rejected drafts are discarded and the passing answer is delivered-only output (not retained across runs), citing `RT-RTE-answer-check` if declared. |
| `epistemic` | Ledger: `check/evidence production` (unit test) + `disposition/acceptance` (rejects failing answer, force `enforcing`, target: delivery of answer). Bounded conclusion: if assessed under update architecture, `update architecture: outside learning — output is only delivered and not retained`; `loop classification: inapplicable — class is outside learning` (or, if no change-admission route exists at all, one bounded statement that no class of changes was assessed with the searched scope). |
| `reconciliation` | No cross-member conflict. |
| `synthesis` | Carries the bounded conclusion unchanged (citing `RT-RTE-answer-check` / `EPI-` records). Emits no untriggered self-improvement, reflection, autonomy, theory-builder, or improved-capacity boilerplate. |

**Check result:** Clean. No role clash, no validator collision, no boilerplate.

---

## Case (b): Automatic entry with tested withdrawal

**Scenario:** A memory system automatically extracts and writes standing facts
from every session log with no entry check (`write_agency: automatic`,
`trace_learning: yes`), while a scheduled curator evaluates retained facts
against later outcomes and deletes or invalidates facts that fail.

| Member | What it records |
|---|---|
| `runtime` | Leaves memory revisions to `memory` (`trace-runtime.md` L36). |
| `memory` | Declares `MEM-RTE-session-extract` (entry: `unconditional`, automatic software admission) and `MEM-RTE-curator-withdraw` (withdrawal: checked, later consumer stops receiving invalidated facts). Records retention, later consumers, horizon, and source facts in Write side; writes **no** `update architecture:` or `loop classification:` verdict. Notes `automatic` write agency does not mean no test governs withdrawal. |
| `epistemic` | Independently inspects the memory-revision and curator-withdrawal paths (because `memory` records are not supplied), declares `EPI-RTE-session-extract` and `EPI-RTE-curator-withdraw`. Ledger: `retention` row for unconditional entry; `check/evidence production` + `disposition/acceptance` (possible result includes withdrawal/invalidation, force `enforcing`, target: continued use of standing facts). Bounded conclusion: `update architecture: generate-and-test learning` (class: standing facts; governed decision: continued use; entry is untested; selector inside declared boundary); `loop classification: no criterion-revision route found within the inspected boundary` (unless an `ABS-*` record establishes `single-loop` or a criterion-revision route establishes `double-loop`). |
| `reconciliation` | Connects `MEM-RTE-session-extract` ↔ `EPI-RTE-session-extract` and `MEM-RTE-curator-withdraw` ↔ `EPI-RTE-curator-withdraw` via `Amendment: ... is superseded by ...`. |
| `memory-profile` | Classifies `write_agency: automatic`, `trace_learning: yes`, `curation_operations: invalidate` citing canonical reconciled records; profile type clarifies none of these settles rejectability, exercised learning, or improved capacity. |
| `synthesis` | Carries `epistemic`'s `update architecture: generate-and-test learning` (continued use governed; entry untested) and `loop classification:` unchanged, citing the canonical reconciled route records. |

**Supersession-direction check (Fable Step 3 Round 2 note):**
- If `EPI-RTE-*` is superseded by `MEM-RTE-*`, `memory-profile` cites `MEM-RTE-*` (which has all memory fields), and `synthesis` carries `epistemic`'s verdict while citing the canonical `MEM-RTE-*` record connected by reconciliation.
- If `MEM-RTE-*` is superseded by `EPI-RTE-*`, `synthesis` still sees both connected by reconciliation and carries `epistemic`'s verdict unchanged.
- In either direction, "connected by reconciliation" holds and no validator rejects the set. (If `epistemic` had missed the route entirely, `synthesis`'s fallback states `memory`'s recorded facts and carries a Limitations row without composing a verdict.)

**Check result:** Clean. Unconditional-entry/tested-withdrawal rule prevents false `degenerate` classification; `MEM-`/`EPI-` reconciliation works cleanly in either direction.

---

## Case (c): Externally selected checkpoint

**Scenario:** A deployed model's weights are frozen during operation; an
external evaluation script runs benchmarks on candidate checkpoints and deploys
a new checkpoint only if its score beats the incumbent by a set margin.

| Member | What it records |
|---|---|
| `runtime` | Declares `RT-CMP-model` (fixed weights during operation) and, if the selection script sits inside the frozen repo boundary, `RT-RTE-checkpoint-release` (decision roles: external script selects and can veto; human/computational split). If the script sits outside the frozen boundary, records that boundary limit. |
| `memory` | No memory-revision route for model weights. |
| `epistemic` | Ledger: `check/evidence production` (benchmark evaluation) + `disposition/acceptance` (score comparison choosing a winner, force `enforcing`, target: entry/deployment of checkpoint). Bounded conclusion states both boundary readings cleanly if in scope: (1) For the deployed model alone (test outside boundary): `update architecture: generate-and-test learning` (externally run test; does not credit the model with selection), `loop classification: inapplicable — external selection`, and no self-improvement attribution for that boundary. (2) If the wider boundary `model + selection script` is declared and inspected: `update architecture: generate-and-test learning` (selector inside boundary), `loop classification:` assessed for that wider boundary, and self-improvement attribution assessed against all four causal links on that wider boundary. |
| `reconciliation` | No false conflict if two boundary readings are explicitly stated as boundary-relative (`agentic-analysis-records.md` L321). |
| `synthesis` | Carries the verdict(s) unchanged, naming the declared boundary beside each verdict (never crediting the deployed model alone with self-improvement or `single-loop`/`double-loop`). |

**Check result:** Clean. External-test rule, wider-boundary self-improvement rule, and boundary-relative non-conflict rule all align without ambiguity.

---

## Overall walkthrough verdict

All three boundary cases route cleanly through the 4 analyst roles,
reconciliation, `memory-profile` v2, and `synthesis` with zero ownership gaps,
zero validator collisions, and zero boilerplate on simple systems. Ready for
the operator's Step 8 rehearsal decision before closing the workshop.
