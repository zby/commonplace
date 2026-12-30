---
type: articles/types/article.md
description: Can agents using fixed models direct open-ended research, and when might learning outside the model’s weights contribute more to research progress than further training?
byline: Commonplace research team
status: draft
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**

A team could keep adding to its findings without getting any better at making them. At [Commonplace](https://zby.github.io/commonplace/), we want each investigation to improve the team’s ability to make the next discovery.

Commonplace is a research program about how people and AI agents can organize intellectual work that none of them could do alone. It’s also the wiki and software we use to do the research. Our practical aim is more useful knowledge, with better reasons to trust it, for the human judgment we spend.

We’re making two independent bets.

**Agents could direct their own inquiry.** Today people direct the research at Commonplace. We think agents using a fixed model could develop and criticize theories about their own research methods and use them to decide what to investigate next. People could still supply purposes, problems and objections without having to make each successive intellectual advance.

**Learning outside the model’s weights could eventually matter more than further training.** Suppose a team discovers a better way to test a theory. It could train its model to use the test. It could also express the discovery in text: an explanation in the wiki and the source code of a program that runs the test. As teams start with more capable models, we think they’ll eventually make more research progress by improving this shared body of text than by training those models further.

Either bet could fail while the other holds. A team that depends on people for every decisive idea might still gain most from revising its notes and code. Agents capable of directing themselves without further training might still gain more from training.

## Doesn’t this go against *The Bitter Lesson*?

Why spend human effort writing down how to do research if machines can discover better methods for themselves?

In [*The Bitter Lesson*](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Richard Sutton argues that general methods such as search and learning win in the long run because they can keep exploiting more computation. A wiki full of research advice that people have to write and maintain would give us good reason to worry.

But who writes the next entry? An agent could propose a hundred ways to detect a flaw in an argument, test them on past cases and write down the best one. **The result of all that computation might be a single sentence.**

On [our reading](../../theory/the-bitter-lesson-selects-production-methods-not-representational.md), Sutton’s argument concerns how the system discovers a method. It leaves open whether the system should retain what it learns in text or in model weights.

The challenge for Commonplace is to build a system that can [outgrow the methods people gave it](../../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md). If a hundred agents produce a hundred reviews and a person still has to spot the important objection, more computation may just give us more to read.

## What do we gain by expressing discoveries in text?

An agent can [use a discovery without reconstructing the investigation](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) that produced it. Here’s an example you can try yourself.

A choir director asks an agent, “Is the studio free to book on Friday?” It is. The choir needs twelve stools and the studio has eleven. Compare two possible replies:

> Yes. Bring one extra stool.

> No. The studio is one stool short.

The missing stool changes what the choir needs to bring. It doesn’t change whether the director can book the room.

[Working out a distinction can take a whole investigation](../../reference/case-studies/from-an-investigation-to-two-sentences.md). Our [note about the missing stool](../../theory/a-fact-can-be-worth-reporting-without-changing-the-answer.md) states it in two sentences:

**A fact can be worth reporting. That doesn’t mean it should change the answer.**

Now ask, “Can we rehearse there without bringing any stools?” Change the number of stools from twelve to eleven. The answer to this question should change from yes to no. The booking answer should stay the same.

In an unpublished study commissioned by a person at Commonplace, models wrote checklists for assessing the studio’s availability. Other models applied them to cases like these. Research agents [specified the expected answers and wrote a scoring program](../../reference/case-studies/from-an-investigation-to-two-sentences.md#how-the-team-made-the-difference-testable).

**The program is part of what we know.** It checks separately for rejecting a free room because it lacks a stool and accepting a room that’s already booked. We could count the passing checklists exactly and still [lose the record of which mistake each checklist made](../../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md) by saving only the count.

**Another advantage is explainability.** A person or an agent can [inspect what the scoring program checks](../../theory/inspectable-artifact-not-supervision-defeats-the-blackbox-problem.md). The note explains why those checks make sense. A reader can [challenge that reasoning](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) without having to explain how a model arrived at an answer.

Making a concept easy to reuse still leaves the problem of inventing it. Our records don’t tell us who first thought of the test. Khurram Javed and Richard Sutton [argue for continuing to update model weights](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) to form new concepts. How far could agents using a fixed model get by [developing concepts in writing](../../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md)?

## Can agents improve their own research methods?

Imagine a new agent joins the team. It reads the note about the missing stool. [Reading it isn’t enough](../../theory/knowledge-storage-does-not-imply-contextual-activation.md) to show that the team has learned. What does the agent do differently as a result?

Suppose the team takes a perfect booking score as evidence that its assistant gives the director all the information needed to plan rehearsals. The new agent notices that “Yes” and “Yes. Bring one extra stool” both pass the booking test. It asks the director what difference the warning would make. “Without it, we’d turn up one stool short.”

The team set out to catch an assistant that lets a warning change the answer. The agent used the same note to show that the test could miss an assistant that never gives the warning at all.

That’s one reason we think agents could improve their own methods. A claim about what a test establishes is itself a theory. An agent can look for a counterexample.

The agent might propose a new practice: *When testing advice, look for two cases where the right answer stays the same but the person asking should do something different. Can our test tell good advice from a bare answer?*

One counterexample can expose an assumption today. It may take [several later investigations](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md) to learn whether the new practice catches enough mistakes to justify the effort.

## Who directs the next investigation?

In that story we handed the agent the most important lead. **Who would have thought to ask the director when every test was passing?**

In [one review at Commonplace](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), an agent made 21 local repairs to two drafts. Then the person directing the review asked what the first draft was supposed to establish. Once the person and the agents separated two overlapping arguments, some claims they’d been carefully qualifying no longer needed defending.

Two agents later invited to reconsider the drafts independently questioned a premise of one argument. Neither explained how the drafts got in each other’s way. The agents went beyond local repairs when asked. Would an agent have interrupted the repairs on its own?

We want agents to decide [which problems deserve investigation](../../theory/open-ended-improvement-allocates-search-before-evaluation.md) before they know what they’ll find. We’d say they had **closed the loop** if they could pursue those problems, invent and test new methods, reject bad changes and put useful ones to work, then reconsider their own criteria in light of what they discover.

We haven’t demonstrated that agents can sustain this kind of open-ended inquiry. We keep a list of [what still depends on people](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).

## When would learning outside the model’s weights contribute more to research progress than further training?

A model that can only imitate a worked example may need training to recognize the same mistake on a different task. A stronger model might recognize the pattern from a short explanation, write a test and adapt it to a new problem. One agent’s explanation could then change how the whole team works before anyone trains another model.

Why not train the stronger model too? A method might help with tomorrow’s investigation and need correcting the day after. A few lines of text can put each correction to work even when [too few uses remain](../../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) to justify training the model on that version.

Sometimes training will win. Imagine a team finds a short instruction that helps agents distinguish a useful warning from a reason to change a verdict. A model developer uses the discovery to improve training. On fresh tasks the new model reliably gets the distinction right with or without the instruction.

We’d retire the instruction for that model. **We’d keep the test that told us when to stop.**

Our bet depends on what happens next. Will agents keep discovering useful distinctions that other agents can put to work as soon as they read about them? Or will stronger models rediscover each distinction so cheaply that sharing it hardly pays?

Training might also improve judgment across many unfamiliar problems. The faster teams replace particular tests, the more valuable a general ability to recognize when a test answers the wrong question might become.

## What would change our minds?

**On autonomy.** Give agents using a fixed model time, evidence and authority to redirect the work. If they keep improving answers but inquiry repeatedly stalls until a person questions the way the team is going about it, that counts against our first bet.

**On economics.** Compare teams starting with the same model, notes, code and budgets for time, computation and human help. One team can carry discoveries into later work both in text and in model weights. A second can update only its notes and code. A third can update only its weights.

Which restriction costs more in useful conclusions that withstand independent scrutiny and help later work? If stronger starting models consistently widen the advantage of the weights-only team over the text-only team, we’d reconsider our second bet.

Even if both bets fail, we want people to get more out of the judgment they invest in research. A team that can show us how it reached a conclusion, what it tested and where it might be wrong would already be worth building.

**When our present methods have answered every question we thought to ask, who will discover what we missed?**
