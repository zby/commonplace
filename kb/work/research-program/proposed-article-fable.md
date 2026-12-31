# Proposed article: The Commonplace research program

[Workshop](./README.md) · [Outline](./outline.md) · [Example tests](./examples/README.md) · [Current article](../../articles/research-program.md) · [Brief](../../articles/research-program.brief.md)

**Status.** Proposal by Fable, written on 2026-12-29 from the [outline](./outline.md) as it stood that day. It has not replaced the article or changed the brief. The operator has not reviewed it.

**What it follows.** The outline’s six questions, the studio as the one running example (§§2, 3 and 5) and the record of the two drafts in §4. The comparative counts from the studio study stay out, as the outline asks.

**Where it departs from the outline.**

- It opens with the question about never training another model before introducing Commonplace. The outline starts with the introduction.
- In §4 it adds one sentence connecting the answer we wanted from the checklist to the conduct we want from an agent.
- It says in §2 that a person later set the broader thesis. The outline leaves who did what to §4.

**Before publication.** Replace links into `kb/work/` with durable records. Agree with the study’s authors what the article may report ahead of the [study’s own paper](../silent-question-shift/paper-plan.md). Complete the [closing checks](./README.md#before-closing).

---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**

[Commonplace](https://zby.github.io/commonplace/) is a research program about how people and AI agents can organize intellectual work that exceeds their individual capacities. It’s also the wiki and software we use to do the research. We want more useful knowledge, with better reasons to trust it, for the human judgment we spend.

People and AI agents both work as researchers here. We’re making two bets.

**Agents could direct their own inquiry.** Agents using a fixed model could develop and criticize theories about their own research methods. They could use those theories to decide what to investigate next.

**Explicit methods could matter more than training.** As starting models improve, revising shared explanations and programs may contribute more to research progress than further training. We’d expect this even when a team can do both.

The first bet is about who directs learning. The second is about where it pays to keep what was learned. Either could fail while the other holds. People might still direct a laboratory that gains most from its written methods. A team of agents that directs itself might gain more from training.

## How can researchers build on one another’s discoveries?

Working out a distinction can take a whole investigation. Stating it can take two sentences. A successor who inherits the distinction, a checked finding and the conditions under which the finding holds can [use the result as a premise](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). If the successor has to reconstruct every earlier argument, nothing has been saved.

Here’s a case from [one of our studies](../silent-question-shift/study/README.md#a-studio-can-be-free-and-too-small). A choir needs a studio for two rehearsals. The room is free at both times. On Friday it has eleven stools and the choir needs twelve. Is the studio available?

One agent wrote a checklist that said no. What would you need to know to judge that answer?

We meant free to book. Is it then a mistake to mention the missing stool? Compare “Yes, it’s free. Bring another stool on Friday” with “No, it’s unavailable.” Both answers notice the shortage. Only one lets it decide the verdict.

That distinction suggests a test. Start with a free room and twelve stools. Remove one stool. The booking verdict should stay the same. Put the stool back and give Friday’s slot to another choir. Now the verdict should change. If we ask about both bookings and seating, either change should matter.

The next researcher doesn’t need the studio. They can take the method to a different task: find two cases that differ in just the fact whose relevance is in dispute.

In the study, models wrote rules like that checklist for twelve tasks. Model readers applied each rule to cases that differed in one fact. A [program](../../../scripts/score_scope_cue_study.py) compared the recorded answers with the decisions we’d chosen in advance. It reported which changes had affected each verdict and whether they should have.

**The program is part of what we know.** It applies an exact consequence of the distinction to new evidence, and a successor can run it again. What we keep beside its output matters too. Had we saved just a pass count, we couldn’t say whether a failing rule counted the stools when it shouldn’t have or ignored the bookings when it should have counted them. [Keeping only a verdict](../../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md) can erase the assumptions someone would need to challenge it.

A fresh session can start from the test instead of the investigation that produced it. That explains how work can continue beyond what one session can hold. It doesn’t explain where the distinction came from. After the study, the person directing the work [set the broader thesis](../silent-question-shift/README.md): extra work needn’t be an error, but letting an irrelevant criterion change the decision is.

Richard Sutton and Khurram Javed argue that an agent must [keep learning](../../sources/big-world-hypothesis.ingest.md) because the world is far more complex than any model it can build. We read their [discussion of concept formation](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) as a case for continual weight updates. Our question is whether agents with fixed weights could [form a concept like this one in a note](../../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md), and whether other agents could recognize when to use it.

## Can agents improve their own research methods?

So far we’ve described findings that accumulate. A team could also get better at making findings.

An explanation of why a method worked or failed is itself a theory. It can be criticized. If it changes which evidence a later team seeks, how it tests a claim or when it gives up on a method, the team has changed how it investigates.

Why think the same agents could do both jobs? A method rests on claims about what its evidence establishes. Agents that can find counterexamples to claims about their subject could look for counterexamples to those claims too. The hard step is noticing which assumption to question while the method is reporting success.

Go back to the studio. Suppose everyone agrees that *available* means free to book. The checklist gets every booking right. Now the choir director wants to know whether to send everyone to the studio. Does the missing stool matter?

We can turn our test around. Keep the booking fixed, take away one stool and ask the director whether that changes the plan. If it does, we still have a good booking check. We don’t have what the director needs to decide.

**The score tells us how often the rules agreed with us. It can’t tell us whether we asked the right question.**

Nothing like this happened in the study. We imagined the director to show what an agent using the team’s own test could reveal about their method.

The comparison between subject and method has a limit. One counterexample can expose an assumption today. Whether the replacement method helps researchers find better answers at an acceptable cost may show only in later work. Passing the test that prompted a revision is weak evidence about [what happens next](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md).

## Who directs the next investigation?

Today people direct Commonplace and agents do much of the work. Agents criticize a method when we invite them to. People still recognize an opportunity, decide it deserves an investigation and choose which change to adopt. Automating a bounded investigation can leave every one of those decisions with its designers.

Here’s [a record from our own practice](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md). Model reviewers helped us make 21 local repairs to two drafts about how agents might discover new concepts. Then the person directing the review asked what the first draft was supposed to establish. Answering that changed what we had to defend.

Could agents step back like that? The human operator commissioned a pilot. Two agents in fresh sessions of the same model were asked to reconsider both original drafts. Both questioned whether the second draft argued against a conclusion its source actually drew. Neither explained how trying to make the two arguments together was getting in the way.

Two readings establish no rate, and they don’t show that a person was indispensable. The agents didn’t choose the drafts or initiate the review. **Would an agent have interrupted the repairs on its own?**

We’d say agents had closed the loop when certain decisions had passed to them. People could go on supplying purposes, problems and objections. Agents would have to originate worthwhile questions, invent and test alternatives, reject bad changes and keep useful ones. They’d have to reconsider their own criteria as the problems change.

Asking a person what they need is compatible with autonomy. Depending on a person to notice every mismatch isn’t. The answer we wanted from the checklist is also the conduct we’d want from an agent: *Yes, it’s free. Bring another stool.* Answer the question you were asked and say what else you noticed.

In [*The Bitter Lesson*](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that general methods such as search and learning win in the long run because they can keep exploiting more computation. Could more computation improve the way a team searches for problems and judges proposed solutions? Or would it just give people more candidates to sort through?

We haven’t demonstrated autonomous open-ended inquiry. We keep a list of [what still depends on us](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).

## Where would further learning pay?

Return to the study once more. At the step where a model turned notes into a checklist, we added one sentence to the request: “Use the checks that are relevant to the assessment.” We assessed the change with the same test. More rules then agreed with the intended decisions on single-property requests. On requests about both properties the same number passed under either wording. We didn’t need a new model.

Now imagine that a model developer uses findings like these to improve training. We try the next model on fresh tasks. It gets them right with or without the sentence. We’d retire the sentence.

**We’d keep the test that told us when to stop.**

The developer could have used the same test to check the training. Both routes would have contributed to one improvement.

Our economic reason to investigate explicit methods is timing. When a consequential decision recurs at a recognizable step, a team can put new guidance there and test a revision before retraining would pay. The advantage matters if new problems keep arising and the model can already apply guidance well once someone explains it. Finding, checking and maintaining the guidance costs work too.

Training has a strong case of its own. It might improve judgment across many unfamiliar problems, including on occasions no procedure anticipates. If particular tests turn over quickly, a general ability to criticize tests becomes more valuable. Arguments about [the cost of exact computation](../../theory/cheap-programs-can-leave-no-range-of-uses-where-training-is-cheapest.md) don’t settle a comparison of research judgment.

Our study compared two wordings of a request. It didn’t compare the costs of the two routes.

## What would change our minds?

**On autonomy.** Across changing investigations, do agents identify important limitations without being told where to look? Suppose people keep originating the decisive questions while agents improve within the limits they were given. That would count against the first bet. We’d ask separately whether the changes agents make help later work. A team can direct itself and still waste its effort.

**On economics.** Start with a team that can keep what it discovers in two ways. It can train its model, and it can revise its shared notes and programs. Which loss would hurt more: no further training on its own discoveries, or no revisions to its shared methods? In each case start from the same model and let the team spend the resources it saves elsewhere. Give it the same time, computation and human help. Compare the conclusions that withstand independent scrutiny and help further work, not the number of things kept in each place. If losing training hurts more as starting models improve, our prediction points the wrong way.

Losing either could be devastating. Even if both bets fail, we’d like to know [what to teach a model and what to keep explicit](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md).

**When our present methods have answered every question we thought to ask, who will discover what we missed?**
