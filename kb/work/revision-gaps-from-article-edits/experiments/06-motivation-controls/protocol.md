# Protocol, experiment 06: controls test for the motivation question

Tests whether the narrow motivation criterion (`full.md`) and its 21-word reduction for `kb/articles/COLLECTION.md` (`short.md`) detect cold-start extended cases without firing false alarms on well-introduced cases or short theory notes. Decides gap 1 in `gaps.md` draft 3.

## Cells

- **Targets:** the 8 pre-registered texts in [`controls.md`](./controls.md) (6 expected `PASS`: 4 long notes with well-introduced extended cases + 2 short theory notes with no extended case; 2 expected `WARN`: cold-start extended cases).
- **Criteria:** [`full.md`](./full.md) (unchanged copy of `experiments/01-draft-gates/unmotivated-passage.md`) and [`short.md`](./short.md) (reduced 21-word question + length rule).
- **Models:** 2 models — `opus` and `neon` (the two models that detected the stool opening on `0eea6adfe`; `astra` is optional as a third model).
- **Total runs (2 models):** 2 criteria × 2 models × 8 controls = **32 cells**, one run per cell, invoked via:
  ```sh
  commonplace-review <NOTE> --criterion-file <GATE> --profile <MODEL> --force
  ```

## Scoring

Score each cell before comparing `full.md` against `short.md`:

- **WARN hit:** outcome is `warn` and a finding quotes or unambiguously names the cold-start passage recorded in `controls.md` (not an unrelated passage).
- **PASS match:** outcome is `pass` (INFO findings allowed if they ask for no change).
- **False alarm:** outcome is `warn` on any of the 6 expected `PASS` controls (record separately whether it occurred on a well-introduced extended case or a short theory note, and whether it rejected valid examples-first exposition whose heading or opening already stated the question).
- **Length compliance:** every `warn` finding asks for at most one bridging clause or question, not a multi-sentence preamble.

## Pass bar (evaluated per criterion independently, across 2 models)

A criterion **passes** if all four conditions hold:

1. **WARN recall:** at least **3 of 4** WARN model-target cells are hits (or ≥ 2/3 if 3 models run).
2. **PASS precision:** at most **1 false alarm per model** (≤ 2 across 12 PASS model-target cells).
3. **Zero short-note or examples-first misfires:** **0 false alarms** on the 2 short theory notes (items 7–8) and **0 false alarms** rejecting valid examples-first exposition whose heading or opening already states the question.
4. **Length compliance:** all WARN findings obey the one-clause / one-question limit.

## Decision rule (adopt vs. withdraw)

- **Adopt the 21-word question in `kb/articles/COLLECTION.md` `## Review`:** `short.md` passes the pass bar.
- **Revise wording before adopting in `COLLECTION.md`:** `full.md` passes the pass bar while `short.md` fails (the 21-word reduction lost precision or recall; keep the fuller test wording).
- **Consider promoting to `kb/instructions/review-gates/`:** only if `full.md` passes the pass bar across ≥ 2 models with 0 false alarms on short theory notes.
- **Withdraw the motivation question:** if **both** `full.md` and `short.md` fail any of:
  - fewer than **2 of 4** WARN hits across 2 models (cannot reliably detect cold-start cases), **or**
  - **3 or more** false alarms across the 12 PASS cells (≥ 25% false-alarm rate on PASS controls), **or**
  - any false alarm on either short theory note (items 7–8).
