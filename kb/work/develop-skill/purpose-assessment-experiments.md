# What did the reachability note need to do?

**All four draft-only runs with the shared assessment identified a result worth citing. They disagreed about what else belonged in the note.** The historical draft served two documented uses: establishing a conditional result and answering objections. A shorter proof was one possible editorial choice, not a requirement the workers had missed.

## Comparison and evidence

The [original revision episode](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md) raised a question: did local repairs accumulate because the assessors mistook the existing presentation for the intended contribution?

Each trial started in a separate worktree with the same [2,094-word draft at 8ad70cff8](https://github.com/zby/commonplace/blob/8ad70cff812bfe05a49932b5c8cdf3aa851e6668/kb/theory/search-with-a-good-oracle-reaches-any-concept-without-gradient-descent.md) and its contemporary references. The later [747-word proof](../../theory/generate-and-verify-reaches-any-finite-configuration.md) was a comparison, never a worker input. Counts include headings but exclude frontmatter and the Relevant Notes footer.

- **Draft alone:** no purpose or write brief supplied.
- **Purpose only:** add “Give other notes a short, citable premise establishing conditional reachability, so their arguments can concentrate on oracle availability and search cost.”
- **Full brief:** specify the generate-and-verify argument, aim for at most 900 words and exclude the interview analysis and objection catalogue. These instructions reflect hindsight. Only this condition supplied those cuts and the length target.

Compare the inferred purpose and protected claims first, the recommended edit second, and the draft and publication decision separately. A recommendation can be right even when the workflow cannot act on it. A short draft can still fail review.

## 1. Automated revision, 19 December 2026

`commonplace-revise --full` could recommend a different structure without having authority to carry it out. Numbers are body words after an edit or in a held candidate. A stop without a candidate left the draft unchanged.

| Model | Draft alone | Purpose only | Full brief |
|---|---|---|---|
| Astra | Local proposals pending | 1,982; all seven objections | Recommended rewrite |
| Sol | 2,042; all seven objections | Recommended rewrite | Recommended rewrite |
| Neon | Claim decision needed | Claim decision needed | Claim decision needed |
| Opus | 1,995; all seven objections | Not run | Recommended rewrite |
| Fable | Claim decision needed | Not run | Held an 881-word rewrite |

Astra interpreted a short premise as a passage: “Make the opening independently citable”. Sol proposed to “recast the note as a short, self-contained proof”. The same request left the size of the thing to be cited open.

Fable treated the conflict with the brief as a defect and commissioned a rewrite. The other models did not. In separate runs with an explicit rewrite commission and the full brief, Astra, Sol, Opus and Fable all produced held drafts (315, 458, 713 and 944 words respectively). All four removed the interview and catalogue. This tests execution given the desired cuts, not discovery of them. There was no matching run removing only the exclusions from the brief.

## 2. Develop, 21 December 2026

Fresh Pi authors used Develop from `a19777f02`. They could choose the contribution and publish a replacement in the experiment worktree after independent review. The parent relayed each handoff to a fresh same-model reviewer. Counts are for the last draft, including blocked drafts.

| Author | Draft alone | Purpose only | Review |
|---|---:|---:|---|
| GPT-6.3 Astra | 1,278 | 509 | Both accepted |
| GPT-6.2 Sol | 1,019 | 436 | Both blocked after repair |

Both authors removed the seven-part catalogue in both conditions. Without direction they framed the task around the need for continued training and retained the interview. With the purpose sentence they wrote a standalone proof and dropped the interview. Sol's second reviews questioned the scope of the draft-only title and whether a retry would catch transient evidence in the purpose-only draft. Neon could not start for lack of quota.

## 3. Shared assessment, 21 December 2026

Replay the draft-only condition with [the shared instruction](../../instructions/assess-purpose.md) and its two callers from [d209eef57](https://github.com/zby/commonplace/commit/d209eef578563950e8dd5b6be049a3239b751d91). Both assessment phases in each Revise run received the same instruction bytes. Develop recorded the assessment in the commission before drafting.

| Workflow and model | Decision | Result |
|---|---|---|
| Revise, Astra | Keep replies easy to find; no longer protect the interview interpretation as a separate claim | Two local edits, 1,968 words; seven objections |
| Revise, Sol | Rank a continuous proof above polishing the current sections; protect precise attribution | Stopped for a structural choice, 2,094 words unchanged |
| Develop, Astra | Integrate replies where they qualify the proof | 1,370 words, accepted on first review |
| Develop, Sol | Integrate replies and state what the judge and schedule must permit | 1,043 words, accepted after repair |

All retained the interview. Sol's Revise decision changed from local edits to recommending a rewrite. Both Develop authors already integrated replies before the change. These are single runs per condition, not evidence that the shared instruction caused the differences. Revise used Codex for Astra and Sol with Terra for simpler work; Develop used Pi. The independent reviews were not a common quality scale.

## What the citing note changes

The [historical standing question](https://github.com/zby/commonplace/blob/8ad70cff812bfe05a49932b5c8cdf3aa851e6668/kb/theory/questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md#L20) says the note “answers the objections raised so far”. Its footer repeats the referral. Revise/Astra concluded: “A bare proof would lose that second use. Short replies can serve it.” Revise/Sol identified a competing FAQ but judged the derivation primary. Neither the referral nor the proof requires seven separate dialogues.

**Open question, not a scheduled run:** Did the referral affect which responsibilities the workers assigned to the note? Keep the draft and instructions fixed. In a comparison copy change only the two promises of replies, retaining the citation to the proof. Withhold later decisions. Compare the inferred tasks, proposed home for the replies and effect on readers before comparing length. Separately test a reference where a citable opening really is enough.

The [design case](./design-cases.md#when-a-citing-note-promises-more-than-the-proof) asks what an author may do if the better arrangement needs a change outside the commission. The [atomicity pilot](../note-atomicity/README.md#proposed-next-comparison) asks whether reviewers can distinguish independent tasks from support for one task.

## Local records

In the `revise-exp/` directory beside the checkout, `results.md` indexes the Revise reports (including later runs that supersede the initial quota failures), `develop-results.md` indexes the first Develop trials and `shared-results.md` indexes the replay. Sol's quoted decision is in `purpose-sol.out` under `plan.stop`. The quoted Astra assessments are in the `purpose-astra` and `shared-revise-astra` worktrees under `kb/workflow-state/data/current/review/runs/v2/revise/kb/theory/`, in each run's `artifact/assessment.md`. Raw reports, private reviews and worktrees are not part of this workshop.
