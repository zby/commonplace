# What the archived comparisons can still tell us

The [write-brief pilot](../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md) found nearly equal losses with an original brief and a reconstructed one. **Did the two briefs fail on the same requirements?** The archived scores let us answer that question for these edits.

## What the totals hide

Editors violated hard-to-recover requirements five times with the original brief and six times with the rebuilt brief. A requirement counted as hard to recover if the document and its surrounding guidance gave a careful editor insufficient warning to preserve it. Count each requirement only once if either of its two edits broke it. The original brief then missed four distinct requirements and the rebuilt brief missed three. Only two were common to both sets.

The table covers the 38 requirements with two scored edits in every condition. Each cell counts violations out of two edits. The other 29 requirements survived every edit in this comparison.

| Document and item | No brief | Original | Rebuilt | One line |
|---|---:|---:|---:|---:|
| 1.25 | 2 | 1 | 2 | 2 |
| 1.42 | 2 | 1 | 0 | 1 |
| 1.44 | 2 | 2 | 2 | 2 |
| 2.19 | 0 | 0 | 0 | 1 |
| 3.7 | 2 | 0 | 0 | 2 |
| 5.20 | 1 | 0 | 0 | 1 |
| 7.41 | 2 | 1 | 0 | 2 |
| 8.13 | 1 | 0 | 0 | 1 |
| 9.6 | 2 | 0 | 2 | 1 |
| **Violations in 76 opportunities per condition** | **14** | **5** | **6** | **13** |
| **Distinct requirements violated** | **8** | **4** | **3** | **9** |

Three observations affect the next design.

- **A difference worth isolating.** Item 9.6 required keeping the section on Naur close to its original length during a substantial cut. The original brief specified that limit. The rebuilt brief identified the ideas to preserve but omitted the length constraint. The editor kept the length in both original-brief runs and lost it in both rebuilt-brief runs. The briefs differed in other ways too. Only a new comparison can isolate the effect of naming the constraint.
- **A possible scoring problem.** Item 1.44 failed in all eight edits. It required six citations, but the incumbent already lacked two. Check that the input satisfies each requirement before treating a violation as a loss. The table retains the historical scores.
- **Similar losses can recur.** All eight requirements missed at least once with no brief were also missed with one line. The one-line condition added one more. Two repetitions cannot tell us which failures will recur on future edits.

Only one document contributed two or more distinct requirements that failed without a brief. Choosing pairs because both failed in the pilot would largely turn the next test into a study of document 1. Choose fresh documents by whether the edit puts both requirements at risk, before seeing outcomes.

## How to reproduce the comparison

Use Git commit `1d76442f561090328bbb0c316d3eff3dce0b05f4`, directory `kb/work/write-brief-pilot/`. For example, `git show 1d76442f:kb/work/write-brief-pilot/scores/key.md` gives the condition for each run.

1. Join the pressure edits in `scores/scoring-map.md` to `scores/key.md` by run ID. The key labels no brief, original, rebuilt and one line A through D. Scorer letters are separate from condition letters.
2. Use the numbered items in `rubric/` and the non-recoverable labels in `recoverability/`. Exclude absent and conflicting items per the protocol. For each scoring ID, use the shared code in `scores/<target>-A.md` and `-B.md`, or scorer C's resolution on disagreement. Count V as a violation.
3. Keep the partial edit. Exclude the two clarification requests as in the published evidence note. This reproduces 14/78, 5/80, 6/78 and 13/80. The operator selected this reading after unblinding. Counting each question as failure instead gives 16/80, 5/80, 8/80 and 13/80.
4. For equal exposure, drop document 6 from every condition. Both questions came from that document. This removes two distinct eligible requirements, leaving 38 across nine documents. Group by document, item and condition before counting repeated and distinct losses. The matched table is unchanged by how the two questions are scored.

The comparison is exploratory. The pilot varied [whole briefs](../../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md). The table identifies candidates for a test and supplies no independent test of the explanations it suggested.

## Three other comparisons

These selected trials vary in what they retained. Each allows a different question about changing the decision rule. The cases and scores differ too much to pool.

| Archived comparison | What can we ask with the same records? | Where the evidence stops |
|---|---|---|
| [Revise assessor](../../reports/retained/revise-assessor-smaller-repair-trial-2026-11-23.md) | Would the amendment still qualify if it had to leave assessment length unchanged or shorter? No. The six paired increases were 201, 103, 223, 137, 668 and 469 words. Only one of three placement decisions changed. | The word counts measure assessment length. They leave reading time and the quality of the eventual edit open. |
| [Synthesis distinction](../../reports/retained/synthesis-distinction-pilot-20261005/scores.md) | Would judging only false objections favor the new instruction? On the supported sentence, yes. It avoided the control's false objection. Requiring detection of the matched overclaim rules out both reviewers on these outputs. | One response per condition and sentence. Keep both versions as a pair when testing another reviewer. |
| [Meta-analyser](../../reports/retained/meta-analyser-pilot-20261021/README.md#results) | Where did the trace-first strategy save calls? All 12 saved calls came from OpenResearch (15 versus 27). The constructed case tied at 10. | The claim-first audit explicitly challenged three accepted claims in OpenResearch. Equal incident conclusions leave the value of those extra checks open. |

For the write-brief follow-up, keep the individual decisions, the requirements each input already meets, and the cost per document. They let a later reader change the decision rule without repeating the original work.
