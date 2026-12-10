# Labelled fixtures for review gates

These fixtures answer one question after a review gate's text or its judging
model changes: does the gate still flag the defects a person marked? Each run
launches paid model workers, so nothing here runs in `pytest` or CI. Run the
fixtures a change affects, when you make the change.

A **labelled fixture** is a frozen note in `notes/` plus a label file in
`labels/`. It is not the `commonplace-review --fixture` kind, which replays
one retained review with its criterion pinned; here the criterion is the thing
under test. The design question behind this directory is the
[calibration proposal](../../kb/reference/proposals/calibrating-semantic-gates-against-labelled-fixtures.md).

## What a pass shows

A gate that flags every labelled defect has cleared these cases under one
model. It has not been shown to work on other notes. A gate that misses
labelled defects is a finding about the gate, the model, or the label, and the
run does not say which.

A fixture is weaker evidence for a gate that was written or tuned while looking
at it. Record that in the label file's `tuned-gates` list, and judge such a
gate on fixtures it has not seen.

## Run and score

Run the gate on the frozen notes, then score the run directory it reports:

```
commonplace-review tests/review-gates/notes/<note>.md --criteria <gate-id> --force --profile <profile>
uv run python scripts/score_labelled_fixtures.py <run-dir> [<run-dir> ...]
```

For a draft gate use `--criterion-file <path>` in place of `--criteria`; it
never publishes a result. A catalog run with `--criteria` stores a current
result for the fixture note, which is harmless but shows in
`commonplace-review status`.

One run does not settle a case: the same gate and model can flag a defect in
one run and miss it in the next. Repeat a run before reading a single miss or
hit as a change.

The scorer launches nothing. For each review it prints which labelled defects
some finding quoted, and lists the findings that matched no label. An
unlabelled finding is a real catch or a false alarm; a person decides, and the
decision becomes a new `defects` or `clean` entry.

## Label files

```yaml
note: tests/review-gates/notes/<note>.md
aliases: [<other paths holding the same snapshot>]
snapshot-of: <source note and commit>
labelled-by: <who marked the defects, and who assigned gates>
tuned-gates: [<gate ids written or tuned against this fixture>]
defects:
  - id: C4
    kind: <what is wrong>
    quotes: ["<shortest text that identifies the defect>"]
    gates: [<gate ids expected to flag it>]   # empty: no gate is expected to
clean:
  - id: K1
    quotes: ["<text a person judged not a defect>"]
    gates: [<gate ids that must not flag it>]  # omitted: no gate may
```

A defect with `gates: []` is a design judgment or belongs to no current gate.
Keeping it stops anyone from tuning a gate toward it. A finding matches a label
when one quote contains the other after case, whitespace and markdown marks are
normalized.

## Adding a fixture

Copy the note as it stood before the correction, rewrite its relative links
for this directory, and leave the text otherwise unchanged. Label only what a
person judged: an accepted edit shows the change was wanted, not which gate
should have asked for it. Links in a frozen note point at live files, so what a
reviewer reads through them can drift.

## Current fixtures

| Note | Source | Labelled for |
|---|---|---|
| `recursive-decomposition` | definition before the 2026-12-09 operator edits | `sentence/local-redundancy` (1), seven design, wording or bridging judgments with no gate |
| `comparing-explanation-lengths` | theory note at `5438ee035` | `sentence/local-redundancy` (6), `compression/core-claim-obscured` (1), `sentence/concept-attribution` (1) |

Both carry no `clean` entries yet. The operator-edited versions of the same
notes are candidate clean cases once someone confirms no defect remains.

## Recorded results

Labelled defects flagged, one number per run, both notes together. Compare a
changed gate or a new model against these, on several runs.

| Gate | Date | `codex-luna` | `opus` |
|---|---|---|---|
| `sentence/local-redundancy` (7 defects) | 2026-12-10 | 1, 2 | 4 |

`opus` flagged C1b, C4, C5 and C6b. `codex-luna` flagged C1b in both runs and
C6b in one. The gate's first version carried examples that paraphrased these
notes' defects; on the same seven defects it scored 2, 2, 2 with `codex-luna`
and 4 with `opus`, so the examples did not produce the hits. Runs of one
configuration flagged different defects each time.

Open label questions for the operator:

- R7 and C3 were flagged in none of sixteen runs across both models and four
  wordings of the gate. They may be judgment calls that belong to no gate.
- `opus` flags *"Agreement on sampled inputs is not enough."* in
  `recursive-decomposition` as a denial of what the bullet already excludes.
  The operator's edit left the sentence unchanged. It is not yet labelled.
- The idiom defects (R3, C6a, C7b) are assigned to no gate. `prose/mannered-prose`
  and `sentence/stock-phrases` passed them in the full-pass runs of 2026-12-09.
