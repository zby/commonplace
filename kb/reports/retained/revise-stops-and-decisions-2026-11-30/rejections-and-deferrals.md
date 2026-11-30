# Per-item rejections, deferrals and finding triage through 2026-11-30

The current-state inventory contains **one rejected edit proposal, two approved
edit proposals and zero deferrals**. All three decisions concern the
`abstractions` pass on two notes. The operator who rejected one proposed
replacement preferred a more direct wording for the same concept. The
inventory contains zero finding decisions across all criteria.

## Scope and counts

This record covers the 11 revise runs and one rewrite run under
`kb/workflow-state/data/current/review/runs/v2/` at the 2026-11-30
14:20:34 UTC cutoff. I matched the per-item rows from
`commonplace-revise decisions --json` to the items in the two kept
`answers/*.json` files. The listing deduplicates copies with the same
answers-file origin and text hash. I read the kept answer text for the full
proposals and the optional reason, resolution, revisit and carry fields.
Older records beside `data/current/` fall outside this snapshot.

| Per-item pass | Answers records | Fresh approvals | Fresh rejections | Fresh deferrals | Carried decisions |
| --- | ---: | ---: | ---: | ---: | ---: |
| `abstractions` | 2 | 2 | 1 | 0 | 0 |
| `plain-wording` | 0 | 0 | 0 | 0 | 0 |
| **Total** | **2** | **2** | **1** | **0** | **0** |

The CLI returned 11 rows overall. In addition to the three above, it
reported four completed publications, one overtaken publication, two
overtaken stops and one pending stop. A carried decision here means a
kept item bearing `carried-from`. Two later runs stored earlier decisions
as context, including the rejection below. Those copies contribute zero
additional decisions.

## Abstractions

### Rejected replacement for “subroutine”

[How do we value notes?](../../../theory/questions/how-do-we-value-notes.md)
was at `kb/notes/how-do-we-value-notes.md` when run `20261125T052020Z`
asked for the decision. The kept record is
`abstractions-answers-800fa331.json`, item `1`.

The worker quoted “propagate value from them down through answering notes
and their subroutines” and proposed replacing “their subroutines” with
“the notes that answer their sub-questions.” It also proposed replacing
“subroutine reuse” with “sub-question reuse.” The worker argued that
“subroutine” was undefined and duplicated the note’s ordinary wording
for answers to local sub-questions. The recorded operator reason at
07:45:00 UTC on 2026-11-25 was:

> The operator preferred the more direct alternative: reuse of answers to sub-questions.

The item bundled both replacements. The operator disputed the second
replacement’s wording. The run’s episode records operator approval of
an alternative and the manual application of both agreed phrases.
The later publication’s input and output show the worker’s wording
“the notes that answer their sub-questions” in the first passage and
the operator’s preferred “reuse of answers to sub-questions” in the
second. The kept item has no `resolution` or `revisit` field.
The later publication, from run
`20261125T080149Z` at 08:02:38 UTC, records a `readability-and-flow` edit.
Its diff shows that both wording changes were already present before that
pass. The earlier decision is visible in the later run’s context.

### Two approvals for comparison

- **How do we value notes?** The same record’s item `2` approved
  “demand-root coverage” → “root-question coverage” at 07:47:51 UTC on
  2026-11-25. The worker identified “root questions” as the phrase the note
  already used for the same referent. The episode records a manual edit
  following approval because the answers referred to the pre-edit text.
  The later readability publication already had the approved wording
  in its input.
- **Credit assignment without a chain rule bounds selection-based
  learning.** Proposal run `20261124T133328Z` asked to change
  “accelerating store bloat into an accretion plateau” to “accelerating
  store bloat until further additions stop improving the system.” The
  worker judged the term unexplained in this note and acknowledged its
  use in the linking article as a reason to keep it with a gloss. The
  operator approved the replacement at 04:52:24 UTC on 2026-11-25.
  Apply run `20261125T045238Z` kept the answer as item `1` of
  `abstractions-answers-5f74709e.json` and published at 04:53:52 UTC.
  The later run `20261125T050920Z` stored the approval as earlier context.

Both approvals have empty reason, resolution and revisit fields in the
kept answers. The worker rationales describe the proposals.

The two proposal observations recorded Claude Code with launch model
`opus` and medium effort for `abstractions/propose`. Both pin
`kb/instructions/simplification-passes/abstractions.md` at SHA-256
`66c1e66712553330a826d33689fc281147d52ac6c08ae6f8510f4eb0cd9238a4`.
The prompt hashes were
`39caef6c6148eccc9101b3c50d478c09c9b234f556dcdc0e9156ed84099c51c6`
for the note-value proposal and
`5ae636731a7054250003a8ffea0092bbc79e65f3dd16e8132f660c8f1890cecb`
for the credit-assignment proposal.

## Finding triage

| Criteria with a kept decision | Approved | Rejected | Deferred | Carried |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 |

The listing contained no `finding` rows, and the two kept answers records
both came from edit proposals. A finding mentioned in an assessment does
not supply an operator triage reason or resolution. This snapshot therefore
provides no evidence about which review criteria the operator disputed or
how those disputes were resolved.
