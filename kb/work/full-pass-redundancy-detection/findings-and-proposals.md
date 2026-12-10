# Findings and proposals: full-pass redundancy detection

Experiment run on 2026-12-09 using `commonplace-revise --full` with `--profile-review codex-luna --profile-simple codex-luna --profile-judgment codex-luna` on two pre-edit fixtures, followed by a controlled test of a draft `sentence/local-redundancy` gate (`--criterion-file`) on the immutable baselines.

## 1. Run inventory

- **Fixture 1 (`fixtures/recursive-decomposition.md`):** run `kb/workflow-state/data/current/review/runs/v2/revise/kb/work/full-pass-redundancy-detection/fixtures/recursive-decomposition/20261209T215933Z` — duration 15m3s, `outcome: needs-continuation`, `published: false`, 4 gate warnings out of 37+ Phase 2 criteria.
- **Fixture 2 (`fixtures/comparing-explanation-lengths.md`):** run `kb/workflow-state/data/current/review/runs/v2/revise/kb/work/full-pass-redundancy-detection/fixtures/comparing-explanation-lengths/20261209T215950Z` — duration 30m29s, `outcome: needs-continuation`, `published: true` (`artifact/publications/1.diff`), 9 gate warnings out of 37+ Phase 2 criteria.
- **Draft gate trial (`candidate-local-redundancy-gate.md`):** run `kb/workflow-state/data/current/review/runs/v2/20261209T223225Z` — duration 1m32s, `outcome: warn` on both immutable baselines.

## 2. Scorecard against operator-flagged redundancies

### Fixture 1: `recursive-decomposition.md` (R1–R8)

| Item | Operator edit | Flagged by any gate? | Applied by `--full`? | Draft `sentence/local-redundancy` gate |
|---|---|---|---|---|
| **R1** Premature "rules combine" / "rule" in opening | Replaced with "parts combine" / "behavior" | No | No | No |
| **R2** Awkward "did not make it an atom" hedging | Treated module as an atom of the coarse decomposition | No | No | No |
| **R3** Stiff idiom "to a first approximation" | Replaced with "approximate" | No (`plain-wording` scoped only to `Boolean`/`lemmas`) | No | No |
| **R4** Unnecessary `Candidate` grade | Dropped formal 3rd grade | Partial (`semantic/epistemic-status-blur` asked to hedge 3-grade status, not drop it) | No | No |
| **R5** Cliché *"weakest rule or composition step"* | Deleted | No (`sentence/stock-phrases`: PASS) | No | No |
| **R6** Cryptic *"sound abstraction / goes silent"* | Connected to sorting example; reframed as two ways to simplify | No | No | No |
| **R7** Redundant *"; a list of weights alone does not"* | Deleted | No (`compression/marginal-value-redundancy`: missed it) | No | No |
| **R8** Bloated `Cost of inspection` (4-Boolean-input table + budget details encroaching on `decomposition-class`) | Cut in half; handed off to `decomposition-class` | No (`compression/detail-overhang`: PASS, defended the Boolean table) | No | Partial (flagged the redundant announcement sentence *"The inspector's budget sets limits on a single step and limits on total effort."*) |

**Result on Fixture 1:** **0 / 8** applied; **0 / 8** cleanly caught by existing gates. `compression/marginal-value-redundancy` warned only on the closing `Misuse Cases` paragraph, and the assessor overruled it (`## Findings not acted on`). `readability-and-flow` was scoped to `"Exclusions list only"` and returned `no-change`.

### Fixture 2: `comparing-explanation-lengths.md` (C1–C8)

| Item | Operator edit | Flagged by any gate? | Applied by `--full`? | Draft `sentence/local-redundancy` gate |
|---|---|---|---|---|
| **C1** Buried central claim + duplicated opening caveat | Added lead claim; cut inline `(one component of inspection cost...)` | Partial (`compression/core-claim-obscured` caught buried claim; caveat duplication missed) | **No** (`readability-and-flow` ignored assessor's #1 ranked change and reported *"No structural moves"*) | No |
| **C2** Throat-clearing *"Both terms... do necessary work."* | Deleted | No | No | No |
| **C3** Defensive parenthetical *"rather than Grünwald's crude two-part code"* | Deleted | No | No | No |
| **C4** Redundant closing *"Low or zero residual therefore does not establish..."* | Deleted | No (`prose/redundant-restatement`, `compression/marginal-value-redundancy`, `sentence/stock-phrases`: all PASS) | No | **Yes (WARN)** — exact quote, recommended deletion |
| **C5** Vague trailing filler *", often guided by prior knowledge of the domain."* | Deleted | No | No | No |
| **C6** Idiom *"moving the goalposts"* + duplicated caveat *"(it does not remove...)"* + tautology | Rewrote plainly; cut duplicated caveat | No (`plain-wording` not scheduled) | No | **Yes (WARN)** — caught duplicated caveat `"(it does not remove the underlying choice of vocabulary)"`, recommended deletion |
| **C7** Repeated *"not computed / not search cost"* + *"honest"* idiom | Tightened | No | No | No |
| **C8** Stale ADR 124 link (*"representational form's rule that opacity is path-relative"*) | Updated to `decomposition-class.md` | **Yes** (`sentence/concept-attribution`: WARN) | Rightly held as operator claim question | N/A (attribution, not redundancy) |

**Result on Fixture 2:** Existing gates caught **2 / 8** (C1 buried claim, C8 stale attribution), plus two genuine bonus catches (`prose/mannered-prose` on *"separate holdings"*, `sentence/clause-packing` on the long Elmoznino sentence). However, the published diff (`1.diff`) applied **0** redundancy cuts and actually **added ~45 words** of textbook glosses (`compositionality`, `semantics function`, `description length`, `intrinsic language`) driven by `accessibility/undefined-terms`.

## 3. Root-cause diagnosis (four mechanisms)

1. **Granularity gap across redundancy gates.**
   - `prose/redundant-restatement` checks **section boundaries only** (first paragraph after / last paragraph before a heading).
   - `compression/marginal-value-redundancy` evaluates **whole chunks** (sections/paragraphs); despite its *"Defensive redundancy is redundancy, not rigor"* paragraph, `codex-luna` passed all of `comparing-explanation-lengths.md` and flagged only one closing section on `recursive-decomposition.md`.
   - `sentence/stock-phrases` checks only **5 literal LLM templates** (*"This is not just X"*, *"It's worth noting"*, *"In other words"*, *"At its core"*, *"The key insight here is"*).
   - Consequently, sentence- and clause-level redundancies—duplicated inline caveats, paragraph-closing restatements, defensive parentheticals, generic truisms, and trailing filler—fall cleanly between all three gates.
2. **Broken handoff from assessor to `readability-and-flow`.**
   - On Fixture 2, `compression/core-claim-obscured` and `compression/detail-overhang` both warned accurately, and the assessor made them Ranked Change #1. Yet the assessor's plan passed only a generic scope string (`"Opening and middle explanation, leaving passages listed under Claim questions for the operator unchanged"`) without the findings themselves. `readability-and-flow` saw no finding, reported `"No structural moves. Two sentence-level edits"`, and left both the buried opening and the middle repetition untouched.
3. **`plain-wording` is starved or skipped.**
   - On Fixture 2, `plain-wording` was never scheduled, leaving *"moving the goalposts"* and *"keeping informal cost comparisons honest"* untouched. On Fixture 1, the assessor narrowed `plain-wording` to `"clarify Boolean and lemmas"`, missing *"to a first approximation"* and turning `Boolean` into *"each of which can be true or false."*
4. **`accessibility/undefined-terms` actively fights compression in `kb/theory/`.**
   - On both fixtures, `accessibility/undefined-terms` demanded inline textbook definitions of standard technical vocabulary (`Boolean`, `lemmas`, `compositionality`, `description length`, `semantics function`), causing the full pass to make `comparing-explanation-lengths.md` net *longer* while removing zero redundancies.

## 4. Proposed changes (ranked by leverage)

1. **Promote `sentence/local-redundancy` (or expand `sentence/stock-phrases` into it).**
   - See [candidate-local-redundancy-gate.md](./candidate-local-redundancy-gate.md). Even on `codex-luna` with purely synthetic examples (no fixture leakage), it caught C4 (*"Low or zero residual..."*), C6's duplicated caveat (*"(it does not remove the underlying choice of vocabulary)"*), and the redundant announcement sentence in `recursive-decomposition.md`'s `Cost of inspection` section, with **zero false positives**.
   - **Follow-up calibration:** Test the same draft gate on a stronger review profile (`opus` / `fable` / `neon`) to see how much of the remaining recall gap (C1 caveat, C2, C3, C5, R5, R7) is `codex-luna` conservatism vs. prompt wording.
2. **Pass mapped findings into `readability-and-flow` (or route `core-claim-obscured` / `detail-overhang` through `fix-strategy-taxonomy`).**
   - In `commonplace-revise` / `revise-an-article-or-note.md`: whenever the assessor delegates `core-claim-obscured`, `detail-overhang`, or `marginal-value-redundancy` findings to `readability-and-flow`, include the concrete finding instructions/quotes in the pass's `scope` (or pass them via `finding` / `fix-strategy-taxonomy`) so `readability-and-flow` cannot silently return `"No structural moves"` on a ranked #1 structural warning.
3. **Tighten `accessibility/undefined-terms` for `kb/theory/`.**
   - Exempt standard CS/math/logic terms (`Boolean`, `lemma`, `compositionality`, `description length`, `semantics function`) in `kb/theory/` notes unless the note uses them in a non-standard KB-specific sense, so automated full passes stop injecting textbook glosses that work against compression.
4. **Clarify the boundary between gate-checkable redundancy and operator design judgment.**
   - Items like R1 (*"rules"* vs. *"behavior"*), R2 (making the sorting module an atom), R4 (dropping `Candidate` as a formal grade), and R8 (deciding how much inspection-budget detail belongs in `recursive-decomposition` vs. `decomposition-class`) are **conceptual/boundary design choices**, not mechanical prose redundancies. No prose gate should be expected to automate those; they belong to human/editorial design passes.
