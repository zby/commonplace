# Experiment 1 addendum: the untested fixture and five control texts

Run 2026-12-31 after [the first results](./results.md), to close two holes
those results named. One run per cell. Scored by Fable from the findings'
frontmatter, not by a second scorer.

## Unmotivated passage on the article at `0eea6adfe`

This is the text before `e168235f9`, the commit in which the operator asked
for motivation before the stool case.

| Trial | Findings | What it flagged |
|---|---:|---|
| `unmotivated-passage`, Opus | 1 | The stool case opening ("Consider a problem we studied at Commonplace"): the reader cannot tell what to take from it or how it follows |
| `unmotivated-passage`, Neon | 1 | The same passage, same reason |
| `unmotivated-passage`, Astra 6.3 | 0 | Pass |
| `riddle-and-suspense`, Opus (baseline) | 2 | The stool *test* inside the case, and the 21-repairs case. Not the case opening |

Two of three models found the one passage the operator raised by hand, with
one finding each and nothing else. The existing gate did not flag that
passage. On the later fixture (`bcb3d43f3`, signpost present) the same
criterion produced one finding across three models, so it did not go on
finding the passage once the signpost was there. This reverses the first
results' verdict that the criterion failed: it had not been run on its
known case. It is still one passage in one article.

## Unsupplied step on five texts outside the research program

The five texts are the controls Neon chose for experiment 3, selected for
other criteria. No expectation was registered for this criterion.

| Text | Outcome | Findings |
|---|---|---:|
| `kb/articles/what-an-automated-reviewer-should-measure.md` | warn | 5 |
| `kb/notes/are-searchable-raw-logs-enough-for-agent-memory.md` | warn | 5 |
| `kb/theory/ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md` | warn | 4 |
| `kb/theory/ad-hoc-prompts-extend-the-system-without-schema-changes.md` | warn | 4 |
| `kb/articles/the-forgetful-scientists.md` | warn | 5 |

The criterion warns on every text and returns four or five findings each
time, as it returned eight, six and four on the research program fixture.
Its verdict therefore carries no information. Several findings read as real
(an unclear "that attribution", a "neither" with no pair), but nobody has
judged them. As a gate it fails. As a report it hands the author about five
candidates per text to filter, and experiment 1 found that two of nine
distinct hits were needs the operator had raised.

## Reading

- A narrow criterion with a small trigger (an extended case that starts
  without saying what it is for) found its known case and stayed quiet
  elsewhere.
- A broad criterion (any step the reader must supply) finds something
  everywhere. The same happened to the objection gate in experiment 3.
- This matches Neon's warning in `neon-1.md`: a reviewer asked to find a
  class of omission will find one.

Run directories:

- `codex-astra-6-3-unmotivated-0eea`: `kb/workflow-state/data/current/review/runs/v2/20261231T172756Z-2`
- `neon-unmotivated-0eea`: `kb/workflow-state/data/current/review/runs/v2/20261231T172756Z`
- `opus-riddle-0eea`: `kb/workflow-state/data/current/review/runs/v2/20261231T172756Z-4`
- `opus-unmotivated-0eea`: `kb/workflow-state/data/current/review/runs/v2/20261231T172756Z-3`
- `opus-unsupplied-control1`: `kb/workflow-state/data/current/review/runs/v2/20261231T173018Z-3`
- `opus-unsupplied-control2`: `kb/workflow-state/data/current/review/runs/v2/20261231T173017Z`
- `opus-unsupplied-control3`: `kb/workflow-state/data/current/review/runs/v2/20261231T173018Z-4`
- `opus-unsupplied-control4`: `kb/workflow-state/data/current/review/runs/v2/20261231T173018Z-2`
- `opus-unsupplied-control5`: `kb/workflow-state/data/current/review/runs/v2/20261231T173018Z`
