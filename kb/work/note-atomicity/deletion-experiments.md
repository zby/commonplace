# Deletion experiments on the research program draft

Parked 2026-12-25. On the same draft, asking an editor to compare a named
deletion with the original sometimes produced a cut that neither the
suggestion nor the comparison instruction produced alone. We have not shown
that readers benefit. See [defensive writing](./defensive-writing.md) for
the operator’s correction to the original question and the next tests.

## What the counts mean

These were 76 exploratory Pi invocations, not 76 articles. Terra means
`gpt-6.1-terra:medium`, Astra `gpt-6.3-astra:medium`. Sessions were fresh;
we repeatedly used the same examples to design and test prompts. We checked
review findings, then planned edits, then actual candidate text in separate
trials. No trial ran the proposed workflow end to end. The article, inputs
and outcomes below are historical, not judgments on the current article.

## Detection

[Replay, 16 calls](./deletion-experiments/replay.tsv). The original Terra
review passed local redundancy. Replaying its six-gate prompt with the same
input files and paths, Terra flagged the successive-gains sentence in 0/4
calls and Astra in 1/3. Count by recorded model: one trial name resembling
`astra2x` launched Terra. The historical review is not counted. Terra alone:

- Removing the other five gates: 0/3 detections.
- Requiring an inventory of negative contrasts: 0/3. All three explicitly
  discussed the contrast, so not reporting it need not mean overlooking it.
- Asking for a case satisfying the positive wording but falsifying the
  denial: 1/3. One other answer gave a single lasting gain, which fails the
  positive condition. This tests reasoning about implication, not whether
  readers need the clarification.

[Contrast, 12 calls](./deletion-experiments/contrast.tsv). We inserted a
synthetic sentence: “We tested the procedure on ten documents, not on the
entire collection of several thousand documents.” When the preceding sentence
already gave the collection size, all six reviewers flagged the repetition.
Five cut the denial and one cut the preceding sentence. Without the preceding
sentence, Terra proposed no change in three trials. All three Astra reviewers
folded the scale into “ten documents from a collection of several thousand.”
Neither model flagged the two original examples in these trials. Repeating
the same numbers may have made this control unusually easy.

## Passing observations to the assessor

[INFO, 12 calls](./deletion-experiments/info.tsv). We changed only the
local-redundancy gate in three Terra bundle calls. Each returned PASS with
one or two INFO observations. All three identified the successive-gains
overlap. Two quoted the pilot disclaimer; only `gate3` identified the
specific overlap with the following sentence. The other linked the pilot to
the earlier distinction between learning and improvement.

At the time, Revise selected WARN and FAIL results for assessment, so we
supplied INFO separately. Three Astra assessments each used the original
prompt, a reminder to consider qualifications together, or that reminder
plus the corresponding Terra observations. None commissioned a change to
either passage. `info3` even listed the limitation about wise requirements
under `must-keep`. Protecting a proposition does not require keeping both
statements of it.

## Choosing between formulations

[Assessor, 20 calls](./deletion-experiments/assessor.tsv). All used the
same two `gate3` observations, six warning results, five reports, article
and brief. Score the scope in Astra’s plan, not an opinion in the report.
A fold retains the disclaimer’s content in another sentence.

| Prompt | No pilot change | Fold | Cut disclaimer |
|---|---:|---:|---:|
| Previous INFO prompt | 4 | 0 | 0 |
| Decide on each overlap | 3 | 1 | 0 |
| Also imagine each possible deletion | 4 | 0 | 0 |
| Compare two supplied paragraphs | 0 | 2 | 2 |
| Compare original with a named deletion | 1 | 0 | 3 |

No plan removed the successive-gains contrast. Silence is not an explicit
endorsement. The last row was a follow-up. Both comparison prompts varied
choice order, but the incumbent was visible in the article. Naming a deletion
may signal a preference as well as make the alternative easier to evaluate.

## Editing pass

[Pass, 16 calls](./deletion-experiments/pass.tsv). We simulated an assessor
routing three observations to Terra’s automatic `plain-wording` pass. We
scoped the pass to the three paragraphs and allowed reductions preserving
meaning. The first two observations came from `gate3`. We added a control:
removing the need for an actual weight-update comparison would lose a
limitation the wiki test alone does not state. We supplied the candidate
sentences ourselves. The gate did not have to find them unaided.

| INFO input and instruction | Cut pilot disclaimer | Kept explicit successive-gains contrast | Kept training limitation |
|---|---:|---:|---:|
| A. Observations only | 0/4 | 3/4 | 4/4 |
| B. Named alternatives in `reason` | 0/4 | 4/4 | 4/4 |
| C. Ask editor to compare | 0/4 | 2/4 | 4/4 |
| D. Both | 2/4 | 4/4 | 4/4 |

All kept the concrete warning about preserving mistakes. The three edits
losing the explicit contrast still stated successive improvement. D1 and D2
cut only the pilot disclaimer. D3 and D4 defended it: a general risk does
not explicitly state the pilot’s evidential limit. The trials do not decide
which reading is better. The assessor and pass used different models,
inputs and tasks; their rates do not isolate an effect of role.

## Evidence and recovery

- The [prompt variants](./deletion-experiments/prompts.md) and linked tables
  travel with the workshop. The article and brief were at `e0260c3d6` under
  `kb/work/intellectual-generations/research-program{,.brief}.md`. The article
  SHA-256 was `61f982ff60511b3fd8ce17324f8325f528905b984a7be215156ba4966e5affda`.
  The editor saw the later flow-pass output, not the current article.
- Original local run under `kb/workflow-state/data/current/review/runs/v2/revise/kb/work/intellectual-generations/research-program/20261223T230611Z/`.
  Review launch `reviews-phase-2/calls/launches/cde2d2e67feb43b39d10f097a805414b`;
  assessment and editing launches under `calls/launches/` beginning `6264099f`
  and `4b0cda0c` respectively.
- Local archive: `kb/workflow-state/data/current/review/deletion-pilot-20261225/`.
  Each table stem names a directory; each trial ID names a subdirectory with
  `prompt.txt`, `inputs/`, `cmd.json` and `writable/outputs/`. Examine the
  captured files, not the live checkout. The archive is ignored by Git.
  Scripts record historical invocations, not portable commands: they refer
  to the original checkout and temporary paths. Map the old `cp-info` root
  to `info/` for the assessor and pass. Never replay into the original
  writable paths. The original trials mounted isolated outputs and a
  read-only checkout. No production changes or new runs are authorized.
