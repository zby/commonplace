# The Commonplace research program

> Draft for discussion · Astra

**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**

Imagine giving a team of agents a problem today. A year from now, we might be impressed by how much they’d found out. We’d be more interested in a different achievement. Could they show us what we’d missed in posing the problem, teach us a better way to investigate it and tell us what led them to question our methods in the first place?

We suspect they could. Even a succession of agents using the same model in separate sessions might suffice. They could develop theories about how they do research, criticize those theories and use what they found out to direct their next investigations.

We have a second, more ambitious conjecture. **As language models improve, agents may make more research progress by revising shared explanations and programs than by training further on their discoveries.** We’d expect this even if they could do both.

We could be right about either and wrong about the other. Agents capable of directing their own research might benefit enormously from further training. A laboratory where people still choose every important question might gain most from improving its shared methods.

[Commonplace](https://zby.github.io/commonplace/) is both the research program and the wiki and software we use to pursue it. Whatever the answers, we want more useful knowledge, with better reasons to trust it, for the human judgment we spend.

People and agents both work as researchers here.

## How can researchers build on one another’s discoveries?

Khurram Javed and Richard Sutton argue that an agent must [keep learning](../../sources/big-world-hypothesis.ingest.md) because the world is far more complex than any model it can build. We read their [discussion of how agents form new concepts](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) as a case for continuing to update the model’s weights.

How far could agents get by developing concepts in writing? Consider a distinction we needed in [a study of how agents turn rough notes into decision rules](../silent-question-shift/study/README.md).

A choir needs a studio for two rehearsals. The room is free at both times. On Friday the choir needs twelve stools and the room has eleven. Is the studio available?

One agent wrote a checklist that said no. What would you need to know to judge that answer?

We meant *free to book*. Now compare two replies:

- “Yes, it’s free. Bring another stool on Friday.”
- “No, it’s unavailable. You’re one stool short.”

Both replies notice the shortage. Only the second lets it decide the answer. If we’d simply told the agent to leave out anything we hadn’t asked about, we might have lost a useful warning.

**The distinction between extra advice and an extra decision criterion gives us a test.** Start with a free room and twelve stools. Take away one stool. The booking verdict should stay the same. Put it back and give Friday’s slot to another choir. Now the verdict should change. Ask about both bookings and seating, and either change should matter.

We could use the same test across quite different tasks. We specified in advance which changes should affect each decision. Models wrote checklists, scoring rules and other instructions. Other models applied the rules to the cases. Our [scoring program](../../../scripts/score_scope_cue_study.py) checked the resulting decisions against the ones we expected.

**The program is part of the knowledge we accumulated.** It checks separately for two mistakes: ignoring a fact that matters and letting an irrelevant fact change the result. A successor can run both checks on new rules. If we’d kept only the number of rules that passed, we could still report the score, but we’d have lost the information that tells us which mistake to work on.

An investigation can take up an agent’s entire working context and leave behind a test that takes a few sentences to explain. A fresh agent can use it without repeating the investigation. That’s ordinary context management. The harder question is whether agents can [invent a useful distinction and discover what else it lets them do](../../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md).

## Can agents improve their own research methods?

Imagine that everyone understood our request perfectly. The checklist gets every booking right. The choir director now wants to know whether to send everyone to the studio.

Keep the booking fixed, take away one stool and ask the director whether that changes the plan.

If it does, we still have an excellent booking check. But the director’s decision has changed and our test can’t tell the difference.

**The score tells us how often the models agreed with us. It can’t tell us whether we asked the right question.**

We can use the same trick twice. First we vary one fact to find out what the checklist treats as relevant. Then we vary it to find out what our own test overlooks.

That’s one reason we think agents might improve their own methods of inquiry. A research method rests on claims about what its evidence establishes. An agent that can find counterexamples to claims about its subject might turn the same skill on the assumptions behind its research.

There’s an important difference in how soon we can judge the result. One conversation with the director might expose the gap. Suppose we respond by asking agents to check with the people who will use their findings before settling on a test. How often would that catch a consequential mistake? How often would we interrupt someone to confirm what we already knew? We may need [several later investigations](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) to find out whether we’ve improved the way we work.

## Who decides when to look again?

We’ve just handed the agents the most important lead in the story. We told them to ask the director. Who would have thought of doing that when every test was passing?

In Commonplace, people still make decisions like this. Model reviewers once helped us make [21 local repairs to two drafts](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md). Then the human directing the work asked what the first draft needed to establish. We’d been qualifying a claim. Did we need to make it at all?

The human operator later commissioned a pilot. Two agents in fresh sessions of the same model were asked to reconsider the original drafts. Both questioned whether the second draft argued against a conclusion its source actually drew. Neither explained how the demands we’d placed on the two drafts interfered with each other. The agents were given a pair selected with hindsight. We still don’t know whether either agent would have interrupted the repairs on its own.

**That’s the loop we want to close.** We could automate a succession of studies and still depend on a person to recognize every opportunity for a different kind of investigation. Could agents themselves decide which problems deserve the effort, invent ways to investigate them and change their minds about what counts as a good test? Could they put the best of those changes to work and notice when they stopped helping?

People could still bring problems, offer criticism and explain what they need. Asking the choir director a question is compatible with directing your own research. [Depending on someone else to notice that you ought to ask](../../theory/questions/what-gaps-remain-in-our-learning-loop.md) is the limitation we’re interested in.

In [*The Bitter Lesson*](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that search and learning win in the long run because they can keep exploiting more computation. We could spend a great deal of computation improving checklists against an answer key. Could we also spend it finding out which of our own assumptions most deserve a challenge? If every promising idea needs a person to recognize it, more computation may just give us a longer reading list.

## What if the next model gets it right?

In the study we knew exactly when to intervene: when a model was about to turn notes into a decision rule. We added one sentence to the request:

> Use the checks that are relevant to the assessment.

In [our comparison](../silent-question-shift/study/README.md#what-changed-across-the-twelve-tasks), more rules agreed with our intended answers when we asked about a single property. When we asked about both properties, the same number passed under each wording. We could try a change and check its effect without waiting for a new model.

Now suppose a model developer reads our findings and uses them to improve training. We try the new model on fresh tasks. It gets them right with or without the extra sentence.

We’d drop the sentence. **We’d keep the test that told us we could drop it.**

In this story the training improvement draws on the earlier research. The research didn’t have to wait for the training improvement. That head start matters if new problems keep turning up and our best advice changes frequently. A model that can put a new method to work from a short explanation gives us a way to try several revisions before it would pay to train any one of them into the model.

But someone has to recognize when the advice applies, get it to the right agent and check whether it still helps. Training might improve judgment across thousands of unfamiliar investigations, including ones where nobody thought to ask for a second look. The faster we replace our tests, the more valuable a general ability to criticize tests might become.

Our study compared instructions. It didn’t compare the costs or benefits of further training. And a team that trains its models has as much reason as anyone to keep good tests.

## What would change our minds?

For the first conjecture, we want to know who originates the questions that change the course of an investigation. Suppose agents repeatedly improved their answers within the limits we set, while only people ever thought to question those limits. That would count against our bet on autonomous inquiry. We’d also want to know whether the changes agents made helped later researchers. An autonomous team can waste effort.

For the second, counting how many discoveries went into notes and how many went into weights would tell us very little. A single improvement in judgment might have made a thousand discoveries possible.

Instead, start with a team that can [retain new methods in both ways](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md). How much progress would it lose if it could no longer train on its discoveries? How much if it could train but could no longer revise its shared notes and programs?

Start each comparison with the same model, library and tools. Give the team the same time, computation and human help. Let it spend what it saves elsewhere. Ask which new conclusions survive independent scrutiny and prove useful in further work. Our prediction is that as starting models improve, losing the ability to revise shared methods will hurt more. If losing further training consistently hurts more, we’ve got the economics backwards.

One question would still interest us whichever way that comparison goes.

**When our present methods have answered every question we thought to ask, who will discover what we missed?**
