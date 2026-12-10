# Do the draft gate's examples matter?

Run on 2026-12-10. The draft `sentence/local-redundancy` gate carries examples that paraphrase labelled defects in the two baselines (the "weakest stage" truism for R5, "Both halves of the check matter" for C2, "(rather than a heuristic score)" for C3, ", typically informed by experience with the system" for C5). This trial asks whether its hits depend on them.

## Variants

- **original** — [candidate-local-redundancy-gate.md](./candidate-local-redundancy-gate.md), unchanged.
- **abstract** — [variants/abstract.md](./variants/abstract.md): the five pattern descriptions without their inline examples, and no `## Example (fail)` section.
- **distant** — [variants/distant-examples.md](./variants/distant-examples.md): the same slots filled with examples that paraphrase no labelled defect.

Each variant ran on both baselines through `commonplace-review --criterion-file`. Scores come from `scripts/score_labelled_fixtures.py` against `tests/review-gates/labels/`, which assigns eight defects to this gate: R5, R7, C1b, C2, C3, C4, C5, C6b.

## Result

Defects flagged out of 8, one cell per run:

| Variant | `codex-luna` | `opus` |
|---|---|---|
| original | 2, 2, 3 | 4 |
| abstract | 3, 3 | 3 |
| distant | 1, 0 | 3 |

The first `codex-luna` original run is the 2026-12-09 trial, `20261209T223225Z`. The others are runs `20261210T070053Z` through `20261210T070702Z`.

- **The paraphrasing examples are not what produces the hits.** The abstract variant flagged as many defects as the original on `codex-luna` and one fewer on `opus`.
- **The examples bought two single catches.** R5 was flagged once, by `codex-luna` with the original. C5 was flagged once, by `opus` with the original. Both have a paraphrasing example; neither was flagged by any variant without it. C3 also has a paraphrasing example and was never flagged.
- **Distant examples did worse on `codex-luna`** (1 and 0), not on `opus`. Two runs cannot separate an anchoring effect from chance.
- **Runs of one configuration disagree on which defects they flag.** The three `codex-luna` original runs flagged {C4, C6b}, {C1b, C2} and {R5, C1b, C4}. A single run is not a score.
- **R7 and C3 were never flagged** in ten runs across both models. Either the test's wording does not reach them or the labels are wrong for this gate.
- **`opus` raised unlabelled findings on `recursive-decomposition`** in every variant, two of them consistently: *"The rules must still explain most of the behavior."* and *"Recovered source code, features inferred from weights, and a clause-by-clause reading of a prompt all face the same test."* They need adjudication before they count as catches or false alarms.

## Limits

One to three runs per cell. The abstract variant was still written by an author who had read the fixtures, so its pattern list is informed by them even without examples. The trial shows the examples are not needed for the hits on these two notes; it does not show the gate generalizes.
