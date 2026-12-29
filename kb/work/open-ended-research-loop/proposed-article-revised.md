---
type: articles/types/article.md
description: Can agents using fixed models direct open-ended research, and when might revising shared explanations and programs contribute more to progress than further training?
byline: Commonplace research team
status: draft
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**

[Commonplace](https://zby.github.io/commonplace/) is a research program about how people and AI agents can organize intellectual work that exceeds their individual capacities. It’s also the wiki and software we use to do the research. We want more useful knowledge, with better reasons to trust it, for the human judgment we spend.

When we say *researchers*, we mean both people and agents. Today people direct the work. Our research team is making two bets.

**Agents could direct their own inquiry.** Agents using a fixed model could develop and criticize theories about their own research methods. They could use those theories to decide what to investigate next. People could still supply purposes, problems and objections without having to make each successive intellectual advance.

**Explicit methods could matter more than training.** Now allow training again. As teams start with better models, we predict that eventually they’ll lose more research progress by giving up revisions to shared explanations and programs than by giving up further training.

The first asks whether agents can direct inquiry without further training. The second asks where it pays to keep what was learned: in model weights or in shared explanations and programs. Either could fail while the other holds. People might still direct a laboratory that gains most from its written methods. Agents capable of directing themselves without training might still gain more from it.

## How can researchers build on one another’s discoveries?

Working out a distinction can take a whole investigation. Stating it can take two sentences.

Here’s a case from [one of our studies](../silent-question-shift/study/README.md#a-studio-can-be-free-and-too-small). A choir needs a studio for two rehearsals. The room is free at both times. On Friday it has eleven stools and the choir needs twelve. Is the studio available?

One model wrote a checklist that would say no. What would you need to know to judge that answer?

The study’s answer key took *available* to mean *free to book*. Is it then a mistake to mention the missing stool? Compare “Yes, it’s free. Bring another stool on Friday” with “No, it’s unavailable.” Both answers notice the shortage. Only one lets it decide the verdict.

That distinction suggests a test. Start with a free room and twelve stools. Remove one stool. The booking verdict should stay the same. Put the stool back and give Friday’s slot to another choir. Now the verdict should change. If the question is whether the room is both free and adequately furnished, either change should matter.

The next researcher doesn’t need the studio. They can take the method to a different task: find two cases that differ in just the fact whose relevance is in dispute.

A person [commissioned the investigation](../silent-question-shift/provenance.md). Research agents [prepared twelve tasks and an answer key](https://github.com/zby/commonplace/commit/3544cfeb9cede4af48e9ae7312353868d945a8fe) and [implemented the scoring](https://github.com/zby/commonplace/commit/a3b2538546ec685d5c1e877e71dcb2442255515f). That record doesn’t tell us who first thought of the test.

Three models turned rough notes into rules for judging one property or both. Two other models applied the rules to the cases. A [scoring program](../../../scripts/score_scope_cue_study.py) compared the recorded answers with the decisions specified in advance. It checked which changes affected each verdict and whether they should have.

**The program is part of what we know.** It encodes a way to distinguish two mistakes. An agent can run it on new results without having to work out that distinction again. Yet the program could compute a perfectly accurate pass count and the team could [lose knowledge](../../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md) by keeping only that number. Did a rule fail because it counted the stools or because it ignored a booking conflict?

A fresh session with an unchanged model has no memory of the previous session unless something carries information across. Each session can hold only so much text. Splitting a long investigation across sessions just distributes the work if every agent has to reconstruct every earlier argument.

An agent can search the Commonplace wiki or follow a link in its instructions. If it finds a checked result, the conditions under which it holds and the reasons to trust it, it may [start from that finding](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) with room to tackle a new problem. That can make a discovery cheap to reuse. It doesn’t tell the agent when to go looking, or explain how to make the discovery in the first place.

Richard Sutton and Khurram Javed argue that an agent must [keep learning](../../sources/big-world-hypothesis.ingest.md) because the world is far more complex than any model it can build. They make a [case for continuing to update model weights](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) to form new concepts. Could a team of agents using an unchanged model [develop a concept in writing](../../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) that none of them started with? Could another agent recognize when to use it?

## Can agents improve their own research methods?

A research team can accumulate findings without getting any better at making them. What would let the team improve its ability to discover things?

Every research method rests on claims about what its evidence establishes. An agent that can find counterexamples to claims about its subject might look for counterexamples to those claims too. The hard step is noticing which assumption deserves scrutiny when the method is reporting success.

Imagine a sequel to the studio study. Everyone agrees that *available* means free to book. The checklist gets every booking right. The choir director wants to know whether to send everyone to the studio. Is the booking check enough?

An agent could turn the team’s own test around. Keep the booking fixed, take away one stool and ask the director whether that changes the plan. If it does, the team still has a good booking check. It doesn’t have what the director needs to decide.

**The score tells us how often the rules agreed with the answer key. It can’t tell us whether we asked the right question.**

This sequel is hypothetical. The methodological advance would be for the agent to propose a change that other research teams could try: *Before settling on an answer key, look for two cases where the right answer stays the same but the decision it’s meant to inform changes.*

One counterexample can expose an assumption today. Whether the new practice catches enough consequential mistakes to justify the effort may take [several later investigations](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) to find out. The explanation of why the practice should help is itself a theory. Agents could put it to the same kind of test.

## Who directs the next investigation?

In that story we handed the agent the most important lead. Who would have thought to ask the director when every test was passing?

Here’s [a record from Commonplace](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md). An agent [drafted two notes](https://github.com/zby/commonplace/commit/d436752b3a77b09c44edcb3d18862e2da94dcb38) about how agents might discover new concepts. Another agent made 21 local repairs using automated reviews and corrections approved by a person. Then the person directing the review asked what the first draft was supposed to establish.

The authors separated questions the drafts had tangled together. What could a search find in principle? Would a limit on what a model could suggest also limit the search as a whole? Neither argument had to settle how much the model’s suggestions would speed up the search in practice.

Could agents step back like that? The same person commissioned a follow-up. Two agents in fresh sessions of the same model were asked to reconsider both original drafts. Both questioned whether the second draft argued against a conclusion its source actually drew. The pilot set a stricter test: did either agent explain how the demands on the two drafts interfered with each other? Neither did.

Two readings don’t show that a person was indispensable. The agents were given the drafts and asked for another look. **Would an agent have interrupted the repairs on its own?**

An agent directing its own inquiry has to decide where to spend its effort [before it has the evidence](../../theory/open-ended-improvement-allocates-search-before-evaluation.md) that would justify the choice in hindsight. It might stop polishing an answer to investigate a more important question. It might have to invent a way to answer it.

We’d say agents had closed the loop when they could also test their proposed methods, reject bad changes, put useful ones to work and reconsider their own criteria as problems change. Asking a person what they need is compatible with autonomy. Depending on a person to notice every mismatch isn’t.

In [*The Bitter Lesson*](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that general methods such as search and learning win in the long run because they can keep exploiting more computation. Could more computation improve the way agents search for problems and judge proposed solutions? Or would it just give people more candidates to sort through?

We haven’t demonstrated autonomous open-ended inquiry. We keep a list of [what still depends on people](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).

## Where would further learning pay?

Return to the study. The agent coordinating the study ran a comparison with and without one sentence in the request to turn notes into a rule: “Use the checks that are relevant to the assessment.”

When the request concerned a single property, like bookings, [more rules agreed with the intended decisions](../silent-question-shift/study/README.md#what-changed-across-the-twelve-tasks). When it concerned both properties, like bookings and seating, the same number passed under either wording. The study compared instructions, not training costs.

Now imagine a model developer uses the finding to improve training. The team tries the next model on fresh tasks. It gets them right with or without the sentence. We’d retire the sentence.

**We’d keep the test that told us when to stop.**

The developer could have used the same test to check the training. Agents might even do the research that tells the developer what to train for. Who directs the research and where to keep its results are different questions.

Why bet on shared methods? When a consequential decision recurs at a recognizable step, a team can put guidance there and test a revision before retraining would pay. If capable models can already follow new explanations, the same revision could help agents using several different models. That advantage could persist if important new problems keep arising. Finding, checking and maintaining the guidance costs work too.

For an exact procedure like scoring recorded decisions, a [small program can be cheaper](../../theory/cheap-programs-can-leave-no-range-of-uses-where-training-is-cheapest.md) to write, check and run than teaching a model to do the job. That comparison doesn’t settle the cost of research judgment.

Training might improve judgment across many unfamiliar problems, including occasions no procedure anticipates. The faster a team replaces particular tests, the more valuable a general ability to criticize tests might become.

## What would change our minds?

**On autonomy.** Across changing investigations, do agents using a fixed model identify important limitations without being told where to look? If people keep originating the decisive questions while agents improve within the limits they were given, that counts against the first bet. We’d ask separately whether the changes agents make help later work. A team can direct itself and still waste its effort.

**On economics.** Start with a team that can both train its model and revise its shared explanations and programs. Which loss would hurt more: no further training or no revisions to shared methods?

All three teams can report findings and write temporary tests for a study or a training run. The restriction on shared methods concerns what the team can carry into later work as reusable guidance or software.

Start each comparison with the same model, library and tools. Give each team the same budgets for time, computation and human help. Let it spend what it saves elsewhere. Compare the conclusions that withstand independent scrutiny and help further work, not the number of discoveries stored in each place. If losing training hurts more as starting models improve, our prediction points the wrong way.

Even if both bets fail, learning [what to teach a model and what to keep explicit](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) could still give people better grounds for judgment at less cost.

**When our present methods have answered every question we thought to ask, who will discover what we missed?**
