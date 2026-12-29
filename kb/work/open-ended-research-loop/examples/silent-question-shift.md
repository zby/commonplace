# The missing stool: when does extra help change the answer?

[Examples](./README.md) · [Outline §2](../outline.md#2-how-can-researchers-build-on-one-anothers-discoveries)

**Role.** Show how a distinction becomes a reusable test. The first passage can stand alone. Add the study result only to show how the research team used the test. The choir’s decision and the model upgrade are separate extensions.

## Draft passage: the tracked study

> A choir needs a studio for two rehearsals. The room is free at both times. On Friday it has eleven stools and the choir needs twelve. Is the studio available?
>
> One agent wrote a checklist that said no. What would you need to know to judge that answer?
>
> We meant free to book. Is it a mistake to mention the missing stool? Compare “Yes, it’s free. Bring another stool on Friday” with “No, it’s unavailable.” Both answers notice the shortage. Only one lets it decide the verdict.
>
> This suggests a test. Start with a free room and twelve stools. Remove one stool. The booking verdict should stay the same. Put it back and give Friday’s slot to another choir. Now the verdict should change. If we ask about both bookings and seating, either change should matter.
>
## Optional result: what the team did with the test

> A person commissioned the investigation. Research agents prepared twelve tasks like this, each with two things to check. Three models wrote a rule for each task. When we asked about just one thing, like bookings, 17 of the 36 rules gave every answer we intended. We added one sentence to the request: “Use the checks that are relevant to the assessment.” This time 29 did.
>
> Had we simply taught the models to ignore the second thing? When we asked about both, like bookings and seating, 35 of 36 rules passed with the original wording and 35 with the extra sentence.
>
> The agents specified the intended decisions in advance. Other models applied the rules to the cases. Our software checked which changes affected the answers and whether they should have. A successor could run those checks again. A score alone wouldn’t say which changes a rule had wrongly counted or ignored.

## What does the choir need?

> Suppose everyone agrees that *available* means free to book. The checklist gets every booking right. Now the choir director wants to know whether to send everyone to the studio. Does the missing stool matter?
>
> Imagine an agent turning the test around. It keeps the booking fixed, takes away one stool and asks the director whether that changes the plan. If it does, we still have a good booking check. What we don’t have is enough information to make the director’s decision.

This is a hypothetical use, not a reported mistake. For attribution, distinguish the [human commission](../../silent-question-shift/provenance.md), the agents’ [task preparation](https://github.com/zby/commonplace/commit/3544cfeb9cede4af48e9ae7312353868d945a8fe) and [implementation](https://github.com/zby/commonplace/commit/a3b2538546ec685d5c1e877e71dcb2442255515f) from the undocumented origin of the test. The score tells us how often the rules agreed with us. It cannot tell us whether we asked the right question. Could agents notice that gap without someone assigning them the task?

## What the passage draws on

The two short answers and the reset between tests are illustrations. The [studio checklist and requests](../../silent-question-shift/study/README.md#a-studio-can-be-free-and-too-small) use *availability*. In the [pretest](../../silent-question-shift/study/ambiguity.md), two models asked directly to select relevant checks matched the designers on all twelve single-property requests. Three different models wrote the rules. Don’t infer a within-model discrepancy or how humans interpreted the wording. The [scoring program](../../../../scripts/score_scope_cue_study.py) compares recorded judgments with the key; it does not interpret the rules itself. Report agreement with intended decisions, not a count of unequivocal mistakes. The follow-up tested review of rules, not whether agents would independently challenge the brief.

If a second case is needed, use the [earlier learner task](../../silent-question-shift/screen/e4.md). A student finishes without hints or help after six minutes and one false start. Should taking more than five minutes lower a score for independence? A score can answer a broader question about performance even when every observation is accurate.

**The concept.** The [current paper plan](../../silent-question-shift/paper-plan.md#1-thesis) calls the error *conflated overreach*. A criterion from a neighboring task changes the requested result. *Separable overreach* is extra work that leaves the result intact; a separately offered suggestion need not even involve extra work on the task. The workshop’s older name, *silent question shift*, covers a wider family of responses. Ask whether removing the stool changes the availability verdict. A booking conflict should change it. If the question includes seating, the missing stool should change it too. This gives us both a test of the distinction and a check against a rule that ignores everything.

## How the investigation accumulated

This is a reconstruction of the argument, not the chronology of invention. The [early screen and pilots](../../silent-question-shift/experiment/README.md) preceded the studio study. The operator’s [later formulation](../../silent-question-shift/README.md#the-mistake) distinguished extra work from extra criteria that change a decision. Don’t imply that seeing the stool first caused the team to invent that distinction.

1. **A reusable test.** Specify the intended decisions before generation. Change one fact at a time. Does a required fact affect the verdict? Does an irrelevant fact leave it alone? The [protocol](../../silent-question-shift/study/protocol.md) applies across checklists, rubrics and scoring functions. A successor can use the test without replaying the pilots, but still needs to know which answers the requester intends.
2. **A finding about writers.** Across twelve constructed tasks and three models, add the sentence “Use the checks that are relevant to the assessment.” For requests about one property, rules matching all intended decisions rose from 17/36 to 29/36. For requests about both properties, 35/36 passed under each wording. These are paired counts, not a population estimate. [Results and saved answers](../../silent-question-shift/study/README.md#what-changed-across-the-twelve-tasks).
3. **A new question about reviewers.** The 144 rules now made it possible to ask whether reviewers can spot this mistake. In one robot task the requested score concerned following a route. The rule also awarded points for picking up the right block and delivering it to the right bin. One review correctly checked that each of five failures cost a point. It accepted the rule. A fresh session of the same model asked to check which criteria belonged rejected it. **You can test every part of a scoring rule without asking whether it scores the right thing.**

## How much weight can the robot carry?

The [follow-up record](../../silent-question-shift/decision-rule-evidence.md#3-follow-up-b-review-by-checking-relevance-versus-applying-cases) reports 11/31 defective rules rejected by ordinary review, 12/31 when reviewers constructed cases, 16/31 with supplied cases and 21/31 when asked which criteria belonged. The last condition also raised false alarms from 8 to 10 out of 113. A separate reference reader identified 31 defects; the original scoring identified 28. Do not mix the denominators.

The follow-up raw records are **not tracked**. Before relying on the robot episode or counts in a published article, recover the supporting record as the [study limitations](../../silent-question-shift/decision-rule-evidence.md#4-limits) require. Otherwise stop at the tracked studio study and pose the reviewer question prospectively. No experiment here isolates the contribution of retaining the concept, establishes who first invented it or shows an autonomous research loop.

## What if the next model fixes it?

The operator expects vendors could use the paper to improve training. Treat this as a prediction, not a report about vendors. The paper could supply contrasts: the missing stool should leave the bookings verdict alone but change the combined verdict. Test fresh tasks, not just remembered examples.

> Suppose we publish the study and a model developer uses it to improve training. We try the next model on fresh tasks. It gets them right with or without the extra sentence. We’d drop the sentence and keep the test: change one fact and check whether it changes the right decision. Could agents work out for themselves which facts to vary in the next investigation?

A stronger model might make the advice redundant. Recheck before retiring it: compare the new model with and without the instruction on fresh cases, including those where the extra criterion really matters. A fix for the studio alone would not establish a general fix. Even a general fix would leave the experiments valuable as a way to check a successor.

The more ambitious conjecture concerns a succession of problems. As people find new uses for models, they may keep encountering mismatches between what a model does well and what a particular investigation requires. The same room can be available for booking and unsuitable for rehearsal. If two users give identical inputs but intend different verdicts, a single unconditional verdict cannot satisfy both. A model could ask for clarification or use more context. This illustrates a limit on a fixed answer, not a proof that no model can learn a good general strategy.

**What would weaken the bet?** Training might generalize from a few such papers to many unfamiliar cases, including when to ask. If new mismatches become rare or cheap to resolve that way, maintaining special instructions may lose its value. If they keep appearing, compare how quickly teams discover and correct them, how widely the corrections travel and how much human judgment each route costs. The study alone cannot decide which route contributes more. An external investigation that improves a training set and a later weight update can both be indispensable.

## Return later

- **§3:** The question about purpose works even if everyone interprets the words identically. Don’t present ambiguity as the cause of the measured failures.
- **§5:** Introduce the one-sentence instruction before the vendor thought experiment, even if omitting the numbers. It goes into a known step: turning notes into a decision rule. The research team could check the intervention without waiting for the imagined training fix. The study compared prompts, not costs or weight updates.
- **Before publication:** agree what to report ahead of the [study’s own paper](../../silent-question-shift/paper-plan.md). The first passage needs neither the comparative figures nor the reviewer follow-up.
