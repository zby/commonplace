# Proposal: reader-position review questions for `kb/articles/COLLECTION.md` (revised after Experiments 1 & 3)

> **Pointer added 2027-01-02:** mostly withdrawn; see gap 7 in [gaps.md](../gaps.md).

**Status:** **Weakened by Experiments 1 (addendum) and 3 — withdraw the objection and claim-relation questions; replace with the single narrow question in [`unmotivated-passage-as-article-review-question.md`](./unmotivated-passage-as-article-review-question.md) (plus an optional untested transition check).**  
**Target file:** `kb/articles/COLLECTION.md` (`## Review`)

## Evidence disposition by question

1. **Sceptical first-objection question — WITHDRAWN.** In Experiment 3, `semantic/unanswered-first-objection` failed its pre-registered noise rule: it returned `WARN` on 3/3 expected `PASS` controls (5/6 targets overall), while missing the operator's `20e5541ca` and `6a946d65d` objections on the fixture. The length rule worked (all five findings asked for one sentence), so the failure is firing rate, not fix length. Keep only as an optional ad hoc critique prompt, not in `COLLECTION.md` `## Review`.
2. **Relation between multiple main claims — WITHDRAWN.** In Experiment 3, `structural/unstated-claim-relation` returned `PASS` on all 6 targets, including its expected `WARN` control (`the-forgetful-scientists.md`) and the research-program fixture (it accepted "The bets are independent" as a stated relation, missing that the impression was wrong). It detects only literal absence, not misleading relations.
3. **Broad missing-step question — NOT PROPOSED.** In Experiment 1 addendum, `prose/unsupplied-step` warned on 5/5 outside texts with 4–5 findings each; its verdict carries no discrimination as a gate.
4. **Unmotivated-passage question — MOVED.** The one criterion that hit its known operator case (`0eea6adfe` stool opening, 2/3 models, 1 finding each) and went quiet after the fix (`bcb3d43f3`) is broken out into [`proposals/unmotivated-passage-as-article-review-question.md`](./unmotivated-passage-as-article-review-question.md).
5. **Transition question (already required by `COLLECTION.md` line 12) — UNTESTED.** Kept below only as an optional alignment edit if the operator wants `## Review` to match line 12:

- Does each section follow from the last, so a reader reading in order knows why the subject changed? *(18 words; untested on its own)*

## Strongest reason not to adopt (the remaining transition bullet)

Adding an untested transition bullet to `COLLECTION.md` `## Review` risks the same always-WARN drift seen in `unsupplied-step` and `unanswered-first-objection` once reviewers are explicitly prompted to look for weak transitions. If only one question is added to `COLLECTION.md`, add the tested `unmotivated-passage` question first and leave transitions until tested on controls.
