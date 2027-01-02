# What Git history suggests for the next trial

**Workshop discussion, 13 December 2026.** The operator asked how the [one-hour inquiry](one-hour-theory-trial.md) compares with work done together in Commonplace. The proposal below is the agent’s interpretation. The operator has not assessed the drafts here or commissioned another run through this record.

**Try giving someone responsibility for what happens to an idea after the first contribution.** Let them decide which results deserve more time, which should be considered together and which existing explanations need to change. Give them enough time to carry out one of those decisions.

The [first two trials](two-hour-conclusions.md) rewarded questions a fresh investigator could settle quickly. The third already allows a definition, a question, a counterexample or an unexpected form. It also lets authors change the question. What remains unusual compared with our history is that we assign the time before we see the ideas, and the four authors finish with separate contributions. Nobody owns the question of what those contributions change together.

## What happened after we wrote something

Of 34 theory files added in the first three weeks of the study, **18 received a sizeable edit within seven days of addition, 12 received at least two, and 12 were edited on a later calendar day**. Two files accounted for 23 of the 57 follow-up edits. One concerned judging improvement on balance. The other became the definition of [selection-based learning](../../theory/definitions/generate-and-test-learning.md), in which proposed changes to what a system retains can be rejected after evaluation.

Across all four weeks, 850 non-merge commits included 306 touching `kb/theory/`. Of those, 158 edited existing content and 36 added files above the threshold below. Ten did both. Counting each file once per commit gives a different view.

| Location in theory | Additions | Edits to existing files |
|---|---:|---:|
| Top-level notes | 31 | 221 |
| Definitions and their checks | 4 | 39 |
| Standing questions | 7 | 10 |

These are selected directories. One of the four additions under definitions restored a deleted file. Another supplied checks. Counting new definition files misses most of the work on definitions.

**How to interpret the counts.** The sample covers 15 November through 12 December 2026, Warsaw time, in the history of `11f0e7423`. Use Git’s non-merge log with rename detection. Compare old and new Markdown bodies under `kb/theory/`, excluding type specs, README, COLLECTION and brief files. Strip frontmatter, link destinations and the footer from “Relevant Notes” onward. Count lowercase word occurrences. Sum increases and decreases separately across words and keep a file change if either sum reaches 30. At thresholds of 10 and 75, the counts of commits editing existing files were 186 and 122 respectively, against 36 adding files at either threshold.

For follow-up, take additions through 5 December, follow detected renames and count subsequent edits through calendar day seven, including later commits on day zero. Git can treat a rewrite and move as a fresh addition. The measure misses rearrangements that preserve word counts and includes some prose cleanup. Commits show neither effort nor who proposed an idea. A mature library also gives us many more opportunities to revise than a one-hour trial does. These numbers motivate looking at sequences of decisions. They supply no target ratio for a trial.

## Three ways an inquiry changed direction

**A definition gave up material that became theory elsewhere.** After adoption in `b80dd9c53`, `51712408b` removed readable storage as a requirement, changed two case verdicts and moved the distinction between revising a rule and revising its criterion into a separate definition. Commit `47cd91034` extended the account beyond self-improvement. In `3cde980a9`, proposing and evaluating had to play distinct causal roles even when one act did both. Then `f173a04f4` extracted [why local comparison can suffice](../../theory/generate-and-test-learning-needs-only-a-local-comparison.md) without changing any case verdict. Commit `85582968f` clarified when a single score cannot capture the comparison. The [original findings](findings.md#reflection-under-weak-feedback) now use that extracted claim as a premise for a different inquiry.

**The objects of comparison changed.** The question started with LLMs and programs (`1c0e30a49`). Comparing executors led to interpreters and compilers (`2c5b0ad2f`). The next rewrite compared deployed systems (`06480a739`), then worked through examples (`8d2670365`). A reader of the [resulting question](../../theory/questions/how-do-llms-differ-from-interpreters-and-compilers.md) can ask which differences belong to the executor and which arise from the surrounding machinery.

**A difficult case let us keep parts of two competing accounts.** A refund service enforces a JSON flag. A language model interprets the same field as an instruction. Classifying by notation alone gives both the same treatment. An earlier alternative could change the classification of an unchanged prompt merely because someone adopted the model package as the standard of correctness. [ADR 147](../../reference/adr/147-classify-representational-form-on-the-consumption-path.md) kept the difference between consumers and separated it from the choice of standard. A useful challenge to either account was to recover what the other got right.

## What the operator contributed

The [five recorded rulings](../../reports/retained/definition-rulings-replay-index-2026-11-21.md) let us attribute specific interventions. The operator wanted a fixed measure admitted as a special case, distinguished stored content from the act of changing it, imported the time horizon from related definitions, challenged whether openness to criticism needed to be a separate condition, and ended repeated outside readings by choosing adoption. Agents qualified the fourth ruling. Making stored content individually accessible permits correction without guaranteeing it.

In a [second episode](../replaying-operator-rulings/case-5-harness-offload-competences/design.md), the operator asked which apparent model requirements the harness could satisfy and how much confidence the remaining list deserved. The common move was to question what the author had taken as fixed. Sometimes it was the system boundary, sometimes the purpose of the definition, sometimes the value of continuing.

The [replays](../replaying-operator-rulings/README.md) suggest separating invention from recognition. Only 1 of 64 proposals admitted fixed measures. In a different case, 1 of 15 proposed removing a membership condition and 3 of 4 chose the revision when shown both versions. These are selected cases with different prompts and models. Other replays found presentation-order effects. Agreement with a historical ruling alone would be a poor measure of research ability.

## What the trial gives us to develop

The first comparison used C and D’s drafts and B’s opening question. The completed run (`theory-trial/README.md`) subsequently made a second comparison possible.

**Selecting and withdrawing work.** C (`theory-trial/distinction/when-can-a-fixed-ranking-pick-two-findings-that-work-together.md`) gives a condition for a fixed ranking to deliver a sufficient pair whenever one is available. If two reports each have a partner the other cannot use, different available sets can force opposite priorities. D (`theory-trial/connection/if-any-one-audit-can-be-skipped-how-many-do-we-need.md`) shows how each audit can be dispensable while dropping all of them loses every warning. Which audits can replace each other depends on when they could discover the dependencies.

Take these together with the earlier link-removal case (`field-trial/research/link-check.md`). Can we say when judging one item at a time suffices for acquisition, retrieval or withdrawal? Try applying C to [how we value notes](../../theory/questions/how-do-we-value-notes.md) and [the proposed citation tie-breaker](../../reference/proposals/ranking-link-candidates-under-a-fixed-inspection-budget.md). The latter chooses one more note in context. C’s result about a fixed order for pairs may leave that choice intact. A useful outcome would identify exactly where the analogy breaks.

D also suggests a check on this experiment. Let investigators inherit the KB developed with operator input. Then look for a difficulty arising after the handoff that requires revising the inherited account. Using an earlier operator distinction successfully tells us little about who will notice the next missing distinction.

**Update after completion.** B’s initial objection (`theory-trial/assisted/question.md`) was that someone who cannot inspect a rule might still isolate a repair by wrapping the old mechanism. B’s final account (`theory-trial/assisted/final.md`) asks what an independent checker needs to receive. A detail that identifies the right repair may give the checker no cheap way to verify it. B’s handoff (`theory-trial/assisted/handoff.md`) traces changes prompted by E and F. This is evidence that the trial already supported substantial redirection within one inquiry.

A (`theory-trial/solo/what-a-blind-second-review-costs.md`) shows how the question sent to a supposedly blind reviewer can reveal which version is already in use. Together A and B suggest another problem. What can we tell a reviewer that makes the decisive check affordable while keeping the reviewer blind? Construct a case in which the cheapest way to direct the check gives away precisely what must stay hidden. The drafts use constructed examples. They do not measure costs or bias in live reviews.

## A commission to try next

> Improve our understanding of the problem. You may change the question, the concepts used to state it and the assumptions that make an answer seem necessary. Decide which contributions deserve another round, including combinations nobody was assigned to investigate. Follow one decision through to a revised account.
>
> Work through a case where the revision matters. What else would we reconsider if it were right? When two accounts compete, try to explain the successes of both. Keep a distinction only if losing it costs us something. You may conclude that the existing account should stand.

Give several investigators short starts. Reserve time for someone who can read across them, redirect effort and pursue a consequence for existing theory. Let that person originate a question. Keep proposed revisions in the workshop. An alternative use of the same time is to let the original authors continue independently from the same drafts.

Compare what each continuation lets a reader do. Which belief changed? Which cases can we now settle? Did two problems become one, or did an attempted unification reveal a distinction we need? What further inquiry became possible? Retain the operator’s original test of whether the result would still matter if the experiment disappeared. Use these questions to judge the work afterwards rather than requiring every author to fill in a form.

The conjecture worth testing is that the operator supplies continuity across inquiries. Someone who remembers why the larger problem matters can interrupt a successful local investigation, put it together with another one or decide that a premise deserves the remaining time. The history gives us examples of those decisions. Whether an investigator can make them well without the operator remains open.
