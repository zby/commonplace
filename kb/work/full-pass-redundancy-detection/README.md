# Full-pass redundancy detection

Posed by the operator on 2026-12-09 after manual editing rounds on `representational-form.md`, `recursive-decomposition.md`, `decomposition-class.md`, and `comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md`.

## Question

Does `commonplace-revise --full` (run with the `codex-luna` worker profile for fast turnaround) catch the redundancies, filler clauses, clichés, defensive parentheticals, and scope-encroaching bloat that the operator caught manually? If not, which existing review gate or simplification pass missed them—or what new gate or procedure change is needed?

## Ground-truth fixtures

Two pre-edit snapshots from 2026-12-09 with known operator-flagged redundancies (relative links adjusted for `fixtures/` depth so `commonplace-validate` passes cleanly):

### 1. `fixtures/recursive-decomposition.md` (definition)

Pre-polish snapshot of `recursive-decomposition.md` before commits `ca9e47d61` / `2e5a517d7`. Known operator-flagged issues:

1. **R1 — Premature/heavy "rules" wording in opening:** *"how their rules combine"* / *"whose rule..."* / *"gives one rule"* where *"parts combine"* and *"behavior"* are clearer.
2. **R2 — Awkward non-atom hedging:** *"Stopping at the module for the first question did not make it an atom."* (simpler to say the sorting module *is* an atom in that coarse decomposition).
3. **R3 — Stiff idiom:** *"to a first approximation"* instead of plain *"approximate"*.
4. **R4 — Unnecessary formal grade:** `Candidate` listed as a third formal grade (and listing *"a clause-by-clause reading of a prompt"* alongside recovered source / inferred weights).
5. **R5 — Cliché non-sequitur:** *"A conclusion is only as well supported as the weakest rule or composition step it relies on."* (generic cliché that does not bridge to the next sentence).
6. **R6 — Cryptic / jargon-heavy coarsening sentence:** *"a sound abstraction can leave a question unanswered, but it does not give a false answer"* / *"coarsening goes silent"* without tying back to the sorting example or why coarsening vs. idealization are two ways to simplify.
7. **R7 — Redundant parenthetical/exclusion:** *"; a list of weights alone does not"* (repeats Misuse Cases: a list of components is not a decomposition).
8. **R8 — Bloated section encroaching on neighbor:** `## Cost of inspection` carries the 4-Boolean-input table digression and budget-accounting details that belong to `decomposition-class.md`.

### 2. `fixtures/comparing-explanation-lengths.md` (theory note)

Snapshot of `kb/theory/comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md` at commit `5438ee035` (before simplification commit `7b0b11bc1`). Known redundancies and readability defects:

1. **C1 — Buried central claim + duplicated caveat in opening:** 98-word opening sentence buries the title claim and repeats `(one component of inspection cost, separate from finding or checking an explanation)` already in `## Limits of the proxy`.
2. **C2 — Throat-clearing lead-in:** *"Both terms in `L(H) + L(D|H)` do necessary work."* before stating the concrete lookup-table point.
3. **C3 — Defensive parenthetical:** *"— formulated in terms of Kolmogorov complexity rather than Grünwald's crude two-part code —"* (naming Kolmogorov complexity already distinguishes it).
4. **C4 — Redundant closing restatement:** *"Low or zero residual therefore does not establish a compact or reusable explanation on its own."* restates the paragraph's opening sentence.
5. **C5 — Vague filler:** *", often guided by prior knowledge of the domain."* tacked onto the Grünwald quote.
6. **C6 — Decorative idiom + duplicated caveat + tautology:** *"prevents moving the goalposts mid-comparison"* and *"(it does not remove the underlying choice of vocabulary)"* (already in `## Limits of the proxy`), inside a near-tautological *"Within one unit vocabulary"* bullet.
7. **C7 — Repeated "not computed / not search cost" across Limits bullets 3 and 4**, plus decorative *"keeping informal cost comparisons honest"*.
8. **C8 — Stale ADR 124 reference:** *"matching representational form's rule that opacity is path-relative"* (opacity now lives in `decomposition-class.md`).

## Protocol

1. Validate both fixtures with `commonplace-validate`.
2. Run `commonplace-revise --full` on each fixture with `--profile-review codex-luna --profile-simple codex-luna --profile-judgment codex-luna`.
3. Inspect the run reports, review findings (especially `prose/redundant-restatement`, `sentence/stock-phrases`, `prose/mannered-prose`, `sentence/clause-packing`, and `compression/*`), assessment plans, and published/held diffs against the R1–R8 and C1–C8 checklists.
4. Diagnose why missed items were missed (missing gate, overly narrow gate scope, assessor plan choice, or pass execution) and test a candidate gate via `commonplace-review --criterion-file`.

## Results and artifacts

- [findings-and-proposals.md](./findings-and-proposals.md) — full scorecard (R1–R8 and C1–C8), root-cause diagnosis across four failure mechanisms, and four ranked proposals.
- [candidate-local-redundancy-gate.md](./candidate-local-redundancy-gate.md) — draft `sentence/local-redundancy` gate tested against both immutable baselines with `codex-luna` (run `20261209T223225Z`: caught C4, C6's duplicated caveat, and the redundant budget-announcement sentence with zero false positives).
- `baselines/` — immutable pre-edit copies of both fixtures.
- `fixtures/` — working copies targeted by the two `commonplace-revise --full` runs.
