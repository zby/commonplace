# Does the note serve one reader task, and which parts earn their place?

Operator direction, 2026-12-19: test atomicity separately before considering
integration into automated revision. Start with existing briefs. The check
may question the commission but cannot change a note, brief or review status.

**Open as of 2026-12-25.** Asking about deletions separately surfaced
possible cuts in notes that served one reader task. All four notes flagged
for cuts have since been revised. Neither maintenance batch nor the historical comparison produced a split.
We still lack a case where we independently expect a split. The check
remains standalone.

### Parked: which qualifications earn their place?

On 2026-12-25 the operator parked a second line of inquiry here. Even in
one paragraph serving one task, a logically redundant contrast can help a
reader. See [defensive writing](./defensive-writing.md) for the judgment we
want to calibrate and [deletion experiments](./deletion-experiments.md) for
76 trials on one article. These tested review and revision prompts, not the
standalone atomicity check. The [split comparison](#proposed-next-comparison)
remains open independently.

## Pilot

Run the [draft criterion](./atomicity.md) once per owner, with its brief
and freshly grouped inbound passages. No full revision, separate role worker
or catalog change. Start with the [manifold reply](../../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md)
and [tool testing example](../../theory/unit-testing-llm-instructions-requires-mocking-the-tool-boundary.md).
The first tests whether the reviewer distinguishes a public reply from
the technical arguments it points to. The second tests whether the reviewer
mistakes an explicitly commissioned example and its limits for another job.

For one approved target, from the repository root in Bash:

```bash
note=kb/theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md
gate=kb/work/note-atomicity/atomicity.md
input=$(mktemp .atomicity-XXXXXXXX) || exit 1
trap 'rm -f "$input"' EXIT
uv run python -c 'from pathlib import Path; import sys
from commonplace.lib.review_workflows.inbound import collect
print(collect(Path.cwd(), sys.argv[1]))' "$note" > "$input" &&
commonplace-review "$note" --criterion-file "$gate" --input "inbound=$input" --input "brief=${note%.md}.brief.md"
```

Use a fresh input per target. For an unbriefed target omit the brief
argument. Follow the review skill's launch limits and check the run guard.
Record the run path, model, input versions, disposition, evidence and
operator assessment here; keep raw results in workflow state. Count
abstentions separately. A short note or agreement with its brief is not
a success measure.

## First walkthrough, 2026-12-19

Manual judgments by the procedure author, not independent reviews. Both
owners had four referring documents. The draft selector accepted both
notes; no model runs yet.

- **Manifold reply — REFOCUS.** The reply needs to explain why an external
  generator changes the inference without promising reliable verification.
  The relativity example answers the source on its own terms. But the
  discussion of inventing a terminal criterion and what a retrospective
  benchmark tests goes beyond that reply. The standing question already
  covers empirical evaluation. No new note is needed.
- **Tool testing — KEEP TOGETHER.** The worked example shows how an attempted
  write can escape an output check. Coverage of alternative write routes
  limits the conclusion a negative trace permits. Splitting that qualification
  from the example would invite a false assurance. The commission explicitly
  requires one example but does not require this particular implementation.

These are hypotheses to challenge. Supply only the criterion and case inputs
above, not this walkthrough, to independent reviewers.

## First maintenance batch, 2026-12-19

The operator chose to inspect older notes and fix useful findings rather
than run independent reviews of the walkthrough. Five unbriefed notes at
`17c6bd06b`, one `pi-astra-6-3` review apiece with the draft criterion and
fresh inbound passages. All guards were clean. Run IDs are relative to
`kb/workflow-state/data/current/review/runs/v2/`.

| Note | Run | Disposition and decision |
|---|---|---|
| [Workshop layer](../../theory/a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md) | `20261219T165021Z-4` | Keep together. The closing example shows how to preserve evidence without keeping the working copy. |
| [Overlap](../../theory/title-as-claim-makes-overlap-between-notes-visible.md) | `20261219T165021Z` | Keep together. The size comparison illustrates the same maintenance cost. |
| [Short notes](../../theory/short-composable-notes-maximize-combinatorial-discovery.md) | `20261219T165021Z-2` | Keep together. The briefing example distinguishes temporary assembly from a permanent merge. |
| [Resolution switching](../../theory/a-knowledge-base-should-support-fluid-resolution-switching.md) | `20261219T165021Z-3` | Keep together. The examples show what the navigation questions test. |
| [Traversal](../../theory/title-as-claim-enables-traversal-as-reasoning.md) | `20261219T165054Z` | Refocus. Removed the survey and research TODO; kept the origin and title-choice table. |

No splits or abstentions. This batch found a removable detour but did not
exercise the proposed split decision. No post-edit model review was run.

## Change after the first batch

The operator wants a deletion judgment even when the note serves one task.
The first batch used a single disposition. From the next batch, record the
task judgment and material findings separately. A note can stay together
and still need cuts. Check whether each proposed deletion would lose a
necessary explanation, qualification or use. Do not count the four earlier
KEEP TOGETHER results as judgments that nothing could be deleted.

## Second maintenance batch, 2026-12-19

At `e6d7b8d51`, the same five targets and `pi-astra-6-3` profile produced
five KEEP TOGETHER judgments and eight material findings. All guards were
clean. The captured inbound passages matched the first batch byte for byte.
Only the traversal note changed between runs. The table records the
reviewers’ recommendations, not the subsequent editorial decisions.

| Note | Run | Material judgment |
|---|---|---|
| Workshop layer | `20261219T171026Z-2` | Keep. Tracking unfinished work is distinct from suggesting lasting references. |
| Overlap | `20261219T171026Z-3` | Delete the default-failure claim. Shorten the index example to explain cost without asserting near-certainty at 40 titles. |
| Short notes | `20261219T171026Z` | Shorten the precedent survey. Delete two footer entries already explained inline. |
| Resolution switching | `20261219T171026Z-4` | Delete the sentence about an untyped jump between two explanations of the same cue. |
| Traversal | `20261219T171108Z` | Delete the slogans, type-conversion aside and two duplicated footer entries. |

Three of four unchanged notes drew cut recommendations despite retaining
one task. One run per version cannot isolate prompt effects from variation
between runs. The traversal result is a post-edit check, not a paired test
of the criterion alone.

## Editorial follow-through, 2026-12-19 to 2026-12-21

The four notes with suggested cuts were revised without splitting them:

- Overlap (`1522a9a19`): show how claim titles narrow the search for duplicates.
- Short notes (`a071793a8`): show which comparisons fit in context.
- Resolution switching (`38c9f8cde`): show how to check evidence and return to the overview.
- Traversal (`5209037af`, `9438369b6`): show how titles expose premises and where readers can stop following them.

These revisions went beyond the suggested cuts. The commits do not record
an accept or reject decision for each recommendation.

## Historical comparison, 2026-12-21

Four independent `pi-astra-6-3` reviews used the criterion at `bf4e4d252`
in detached worktrees. Each received the contemporary note and inbound
passages (six referring documents for reachability, four for manifold).
Only the revised manifold reply declared a brief. Reviewers did not see
later editorial decisions. Local run archives are under
`kb/workflow-state/data/current/review/atomicity-pilot-20261221/<revision>/<run>/`.

All four returned KEEP TOGETHER with WARN for cuts. All guards were clean.
There were no moves, splits or abstentions.

| Revision | Note | Run | What the reviewer would keep and cut |
|---|---|---|---|
| `8ad70cff8` | Reachability | `20261221T215153Z` | Keep objections that distinguish printing from selection and possibility from cost. Drop repeated scope bullets and shorten the efficiency discussion. |
| `0de1e8372` | Reachability | `20261221T215108Z` | Keep the acceptance conditions and limits on what enumeration proves. Trim repeated encoding examples and the duplicate referral to the manifold reply. |
| `8ad70cff8` | Manifold | `20261221T215108Z` | Keep the qualification about unrolling an algorithm: the counterexample does not refute the model limit. Drop the repeated concession and synthesis analogy. |
| `0de1e8372` | Manifold | `20261221T215156Z` | Keep the public claim, independent generator and open questions. Shorten the interview and verifier discussion to meet the brief’s 750-word limit. Drop the claim that checking is easier. |

The historical reachability reviewer noticed that the standing question
promised replies. It defended specific objections as conditions for using
the proof, not a separate FAQ. Both manifold reviewers kept the distinction
between judgment and search speed. The later one cited the brief assigning
test designs to the standing question. These are reasons to keep the
distinctions without importing the empirical investigation.

The comparison did not establish whether the criterion misses necessary
splits. Neither historical version had an independently established split
requirement. No cuts were applied.

The separate [referral comparison](../develop-skill/purpose-assessment-experiments.md#what-the-citing-note-changes)
held the historical draft fixed and removed only the citing question's
two promises of replies. With and without those promises, Revise kept
the seven exchanges and Develop folded the relevant distinctions into
the argument. That comparison tested editorial decisions, not this
standalone criterion. It did not establish that the replies serve a
second independent task.

## Proposed next comparison

Pair a known two-task note with a one-task note whose qualifications
are necessary. Establish the reader tasks independently of the review.
Check for both a missed split and an unnecessary one. Ask which passages
support each judgment. This comparison does not authorize edits.

Close when the operator decides whether to
adopt, revise or retire the check. Extract any adopted procedure and
evidence before removing this workshop and its index entry.
