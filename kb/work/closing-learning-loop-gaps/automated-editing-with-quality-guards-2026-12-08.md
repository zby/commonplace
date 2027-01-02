# Automated editing with quality guards against the learning-loop gaps (2026-12-08)

Architectural synthesis answering: given [What gaps remain in our learning loop?](../../theory/questions/what-gaps-remain-in-our-learning-loop.md), what is the single highest-leverage framework build for making Commonplace much more automated—specifically scaling automated editing—while ensuring quality holds?

**Authority boundary:** This working analysis maps an architectural build order onto [this workshop's tracks](./README.md) and complements the near-term probe triage in [low-hanging-fruit-2026-12-08.md](./low-hanging-fruit-2026-12-08.md). Listing a build step here does not commission paid model runs, batch sweeps, or edits to live library instructions, review gates, or code; each slice requires explicit operator go-ahead per the workshop framing.

## Core conclusion

**The biggest win is pairing an executable gate-and-edit calibration harness (the quality lock) with fault-isolated, graph-aware edit transactions (the automation unlock)**—moving automated editing beyond uncalibrated single-note prose polish into unattended mechanical/prose commits, byte-guarded link wiring, and staged multi-note refactors.

Simply increasing single-note prose-editing volume will not automate the KB and risks degrading it:

- In [Where revise and rewrite runs stopped, 2026-11-30](../../reports/retained/revise-stops-and-decisions-2026-11-30/README.md), **0 of 8** `commonplace-revise --full` runs completed hands-off, even though [ADR 137](../../reference/adr/137-revise-publishes-without-a-publication-stop.md) already removed the routine publication stop for claim-preserving edits.
- In the [AutoReason compounding trial](../../reports/retained/autoreason-compounding-trial-20260925/README.md), 3 of 3 blind judges unanimously preferred a claim-preserving synthesis that still failed operator readability because single-note semantic-preservation constraints blocked structural reordering.
- Across consecutive local passes, finding-driven edits on weak or overlapping notes cause **cumulative narrowing drift**—adding qualifiers and scope hedges until a flawed or duplicate claim retreats into [defensible emptiness](../../theory/narrowing-bought-to-survive-review-is-paid-for-in-content.md) ([authority-grades-and-learning-from-operator-decisions.md](../../reference/proposals/authority-grades-and-learning-from-operator-decisions.md#an-observed-drift-read-as-a-composition-failure)).

Scaling automated editing without losing quality requires locking verification discrimination first, then widening the mutation unit from single-note prose passes to bounded graph and multi-file transactions.

## 1. The quality lock: calibrated gates, trajectory guards, and dependent checks

In Commonplace's reject-capable [selection-based learning](../../theory/definitions/generate-and-test-learning.md) loop, safe automation depends on verified per-instance discrimination (`TPR > FPR`), not fluent rationales or raw approval rates ([the-augmentation-automation-boundary-is-discrimination-not-accuracy.md](../../theory/the-augmentation-automation-boundary-is-discrimination-not-accuracy.md); [error-correction-works-above-chance-oracles-with-decorrelated-checks.md](../../theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md)). Today, `commonplace-revise` relies on 40 authored review gates under `kb/instructions/review-gates/` to trigger edits and verify repairs (`rechecks/`), yet none has an executed positive/negative regression suite.

Three guards establish the quality floor needed before raising edit volume:

1. **Non-leaking fixture calibration for review gates and edit atoms** ([calibrating-semantic-gates-against-labelled-fixtures.md](../../reference/proposals/calibrating-semantic-gates-against-labelled-fixtures.md)). Extend `--fixture` in [review-architecture.md](../../reference/review-architecture.md#controlled-trials-and-historical-state) from single-run replay into a scored benchmark runner over labelled `(note snapshot, expected flag)` pairs held outside the gate prompt, seeded from `commonplace-review decisions`, rejected proposals with operator reasons, and hand-revised holds.
   - *Effect on quality:* Quarantines inert or over-flagging gates from triggering automated edits, and provides the frozen benchmark needed for [double-loop learning](../../theory/definitions/single-loop-and-double-loop-learning.md) over review-gate criteria and edit-operation selection rules (**Unsettled #3 & #6**; Workshop Tracks 1–3).
   - *Effect on automation:* Supplies an objective graduation test to move narrowed `abstractions` and `plain-wording` edit atoms from `propose, then wait` to `apply` ([authority-grades-and-learning-from-operator-decisions.md](../../reference/proposals/authority-grades-and-learning-from-operator-decisions.md#learning-calibrate-atoms-compare-variants)).
2. **Pre-revision neighbor-duplication and narrowing-drift guards** ([standalone-retention-and-neighbor-triage-commands.md](../../reference/proposals/standalone-retention-and-neighbor-triage-commands.md)). Before running automated prose passes on a note, check unlinked neighbors for duplication or supersession (`neighbors`) and inspect per-note run history for repeated qualifier/length growth with flat warning counts. That prevents automated editing from polishing notes that should be merged, rewritten, or retired (**Unsettled #4**; Workshop Track 4).
3. **Downstream citing-passage compatibility checks**. `inbound.collect()` already gathers every citing passage across `kb/` for the read-only `role` report ([review-architecture.md](../../reference/review-architecture.md#freshness-hash-boundary)). Running an explicit post-edit compatibility check against those inbound passages catches silent cross-note semantic breakage when a note's wording or scope shifts (**Unsettled #5**).

## 2. The automation unlock: three high-yield editing loops

With deterministic byte invariants, calibrated gates, neighbor triage, and inbound-passage checks enforcing safety, three editing bottlenecks open up:

### Unlock A — Fault-isolated atomic commits and non-blocking queues in `commonplace-revise`

- **Observed bottleneck:** In [stops-and-failures.md](../../reports/retained/revise-stops-and-decisions-2026-11-30/stops-and-failures.md#base-model-competences-revision--20261124t131404z), one fix (`description-discrimination`) expanded a 166-character description to 296 characters (>250-character schema warning), holding **all four fixes** in the run until the candidate was overtaken. In two other runs (`20261124T133328Z`, `20261125T052020Z`), preauthorized `readability-and-flow` passes sat `pending` behind `abstractions` proposal stops.
- **Framework change:**
  1. Execute and auto-publish preauthorized direct passes *before* per-item proposal stops rather than queuing behind them.
  2. Isolate each edit atom in its own rollback transaction: if one atom adds a validation warning or fails its targeted gate recheck, retry or drop *that atom* while still publishing clean sibling fixes.

### Unlock B — Byte-guarded automated link wiring (`connect` application + cross-report noticing)

- **Observed bottleneck:** [cp-skill-connect](../../instructions/cp-skill-connect/SKILL.md) stops at gitignored `.connect.md` reports; every `Relevant Notes:` footer edge, inverse lineage pointer, or tag update waits for interactive [cp-skill-edit](../../instructions/cp-skill-edit/SKILL.md), while evidence-gap quote retention ([grounding-before-revision-claim-decisions.md](../../reference/proposals/grounding-before-revision-claim-decisions.md)) still requires a session agent to continue stopped CLI runs.
- **Framework change:** Additive graph wiring is far easier to [codify](../../theory/definitions/codification.md) and guard deterministically than prose rewriting. Code can verify that the target note's prose claims and body are byte-identical outside declared footer/frontmatter link slots, enforce collection link-matrix legality via `commonplace-validate`, and screen candidate edges through a calibrated `connection-inflation` check. Pairing automated high-confidence link application with recurring cross-report mining ([periodic-connect-report-mining.md](../../reference/proposals/periodic-connect-report-mining.md)) automates routine graph gardening and feeds **Unsettled #1 (autonomous noticing; Workshop Track 5)**.

### Unlock C — Staged multi-note refactor diffs in place of passive `plan-stop` questionnaires

- **Observed bottleneck:** Under [ADR 080](../../reference/adr/superseded/080-full-passes-hand-claim-changes-back-as-a-pending-revise.md), whenever quality requires a claim adjustment, split, merge, or retirement, `commonplace-revise` halts with a prose questionnaire. In [revise-stops-and-decisions-2026-11-30](../../reports/retained/revise-stops-and-decisions-2026-11-30/README.md#what-happened-to-the-five-answers-files), **0 of 3** `plan-stop` answers files were decided and applied—operators bypassed them and edited by hand. Meanwhile, [replaying-operator-rulings](../replaying-operator-rulings/README.md) found that fresh workers rarely *proposed* historical rulings unprompted, but more reliably *selected* a concrete drafted revision when compared in both presentation orders.
- **Framework change:** Keep the live checkout protected from unapproved claim mutations, but replace passive `plan-stop` questionnaires with a staged [workshop](../../theory/a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md) or run-bundle candidate set ([automated-note-refinement-as-search-over-source-bundle.md](../../reference/proposals/automated-note-refinement-as-search-over-source-bundle.md)). Draft the concrete split, merge, retirement, or claim-plus-dependents diff in isolation, validate every touched file and `inbound.collect()` citer, run swapped-order pairwise comparison against the incumbent, and hand the operator one inspectable multi-file diff to approve or reject (**Unsettled #1, #3, & #4**).

## Recommended build sequence

| Step | Build target | Gaps & workshop tracks served | Why this order |
|---|---|---|---|
| **1. Immediate throughput & pre-triage** | Per-atom rollback isolation and direct-before-stop ordering in `commonplace-revise`, plus standalone read-only `neighbors` and `retention` criteria | Unsettled #4 (accretion/retirement); complements Track 4 | Eliminates wasted/blocked clean edits right away and prevents polishing duplicate or obsolete notes, with zero weakening of existing quality checks |
| **2. The quality lock** | Non-leaking labelled fixture runner for review gates and edit atoms over `decisions` and historical before/after snapshots | Unsettled #3 (weak-oracle `TPR > FPR`) & #6 (selective criterion repair); Tracks 1–3 | Establishes which gates deserve auto-edit authority and provides the graduation bar for moving narrowed `abstractions` / `plain-wording` atoms to `apply` |
| **3. Graph-level editing** | Byte-guarded automated `connect` link application (`Relevant Notes:` / lineage slots), runner-dispatched ingest quote grounding, and inbound-dependent checks for staged multi-note refactor diffs | Unsettled #1 (noticing & structural search) & #5 (cross-store coupling); Track 5 | Expands unattended editing from single files to KB graph wiring and multi-note structural maintenance once gate discrimination is measured |

---

Relevant Notes:

- [Closing the learning-loop gaps](./README.md) — draws-on: parent workshop framing, evaluation controls, and authority boundaries
- [Low-hanging fruit scan against the learning-loop gaps (2026-12-08)](./low-hanging-fruit-2026-12-08.md) — see-also: companion near-term probe triage whose Slices 1–3 align with Steps 1–3 here
- [What gaps remain in our learning loop?](../../theory/questions/what-gaps-remain-in-our-learning-loop.md) — grounds: standing query defining the eight unsettled automation gaps targeted by this synthesis
- [Where revise and rewrite runs stopped, 2026-11-30](../../reports/retained/revise-stops-and-decisions-2026-11-30/README.md) — evidenced-by: empirical baseline showing 0/8 hands-off `--full` runs, blocked direct passes, bundle holds, and overtaken `plan-stop` files
- [AutoReason compounding trial](../../reports/retained/autoreason-compounding-trial-20260925/README.md) — evidenced-by: single-note blind prose tournament preferred by 3/3 judges that still failed structural readability
- [Replaying operator rulings](../replaying-operator-rulings/README.md) — evidenced-by: proposal-versus-choice asymmetry and strong presentation-order bias motivating swapped-order evaluation of staged candidate diffs
- [The augmentation-automation boundary is discrimination not accuracy](../../theory/the-augmentation-automation-boundary-is-discrimination-not-accuracy.md) — rests-on: explains why per-instance `TPR > FPR` discrimination, not high approval rate, gates lowering stops toward auto-apply
- [Authority grades and learning from operator decisions](../../reference/proposals/authority-grades-and-learning-from-operator-decisions.md) — draws-on: per-atom authority grades, cumulative narrowing-drift diagnosis, and graduation criteria from `decisions`
- [Calibrating semantic gates against labelled fixtures](../../reference/proposals/calibrating-semantic-gates-against-labelled-fixtures.md) — draws-on: non-leaking known-case regression design for step 2's quality lock
- [Standalone retention and neighbor-duplication commands](../../reference/proposals/standalone-retention-and-neighbor-triage-commands.md) — draws-on: pre-revision `retention` and `neighbors` read-only checks preventing automated polish of duplicates
- [Periodic connect-report mining](../../reference/proposals/periodic-connect-report-mining.md) — draws-on: recurring cross-report noticing pipeline paired with guarded link wiring
- [Automated note refinement as a search over a fixed source bundle](../../reference/proposals/automated-note-refinement-as-search-over-source-bundle.md) — draws-on: workshop bundle-to-noteset search framing for split, drift, and retirement outcomes
