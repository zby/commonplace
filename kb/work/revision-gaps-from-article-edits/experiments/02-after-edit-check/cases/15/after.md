````markdown
---
type: articles/types/article.md
description: Can agents using fixed models direct open-ended research, and when might learning outside the model’s weights contribute more to research progress than further training?
brief: research-program.brief.md
byline: Commonplace research team
status: draft
source_notes:
  - kb/sources/sutton-the-bitter-lesson-original-essay.ingest.md
  - kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md
  - kb/theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md
  - kb/reference/definitions/unresolved-frontier.md
  - kb/reference/review-architecture.md
  - kb/theory/increasing-computational-autonomy-relocates-human-effort.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/a-fact-can-be-worth-reporting-without-changing-the-answer.md
  - kb/reference/case-studies/from-an-investigation-to-two-sentences.md
  - kb/theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md
  - kb/theory/inspectable-artifact-not-supervision-defeats-the-blackbox-problem.md
  - kb/notes/what-does-a-learning-system-gain-by-retaining-a-theory.md
  - kb/sources/sutton-javed-why-ai-models-stop-learning.ingest.md
  - kb/sources/sergey-levine-general-purpose-robotics-2027.ingest.md
  - kb/theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md
  - kb/theory/recombining-familiar-concepts-can-yield-a-new-distinction.md
  - kb/theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md
  - kb/theory/generate-and-verify-reaches-any-finite-configuration.md
  - kb/theory/knowledge-storage-does-not-imply-contextual-activation.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md
  - kb/theory/open-ended-improvement-allocates-search-before-evaluation.md
  - kb/theory/questions/what-gaps-remain-in-our-learning-loop.md
  - kb/sources/andrej-karpathy-agi-is-still-a-decade-away.ingest.md
  - kb/theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md
  - kb/theory/with-intermediate-setup-and-per-use-costs-training-wins-only-at.md
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**

[Commonplace](https://zby.github.io/commonplace/) is both a research program and the wiki and software we use to carry it out. We study how people and agents can organize intellectual work that none of them could do alone.

<span class="pull-quote">A research team can keep adding to its findings without getting any better at making them. We want each investigation to improve the team’s ability to make the next discovery.</span>

We’re making two bets:

1. **Agents could direct their own inquiry.** Today people direct the research at Commonplace. We think agents using a fixed model could develop and criticize theories about their own research methods and use them to decide what to investigate next. People could still supply purposes, problems and objections without having to make each successive intellectual advance.

2. **Even if training continues, learning outside the model’s weights could eventually matter more.** Suppose a team discovers a better way to test a theory. It could train its model to use the test or pass it on in text: an explanation in the wiki and the source code of a program that runs it. With sufficiently capable starting models, we think teams will make more research progress by improving that shared body of text than by training those models further.

The two bets could reinforce each other. A written test might expose a flaw in an earlier investigation. An agent could then reopen it without waiting for a person to notice. Each case it reopens might suggest a correction to the test. If the team gets only a few uses out of each version, a short note could put the correction to work long before training would repay the effort.

Either bet could still fail while the other holds. A team that relies on people for the decisive ideas might gain more from revising its notes and code than from further training. Conversely, agents could direct their own inquiry with a fixed model even if training on their discoveries would contribute more to progress than recording them in text.

## Doesn’t this go against *The Bitter Lesson*?

Why spend human effort writing down how to do research if machines can discover better methods for themselves? In his essay [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Richard Sutton describes a pattern in AI research. Researchers build what they know about a problem into their systems, and it helps in the short term. In the long run, general methods such as search and learning win because they can keep exploiting more computation. If people had to write and maintain all the research advice in our wiki, we’d be repeating the researchers’ mistake.

But who writes the next entry? An agent could propose a hundred ways to detect a flaw in an argument, test them on past cases and write down the best one. The result of all that computation might be a single sentence. On [our reading](../theory/the-bitter-lesson-selects-production-methods-not-representational.md), Sutton’s argument concerns how the system discovers a method. It leaves open whether the system should retain what it learns in text or in model weights. Whether agents can still find the right advice as the wiki grows is another matter.

Could our own research team put more computation to good use? Commonplace is one person working with AI agents. We already have more investigations worth trying than we can afford to run. Our [unresolved frontier](../reference/definitions/unresolved-frontier.md) is the work our team can take up now, whether a person or an AI agent takes the next step.

Suppose a new finding calls into question an assumption we’ve relied on in dozens of notes. We could ask agents to review all those arguments in parallel. Each agent can [report an objection without changing the note](../reference/review-architecture.md). Who will decide which objections deserve investigation?

<span class="pull-quote">If a hundred AI agents produce a hundred reviews and one person still has to spot the important objection, more computation may just give us more to read.</span>

To help us decide where to look first, agents could try to refute one another’s objections. For those that survive, they could trace which conclusions depend on the disputed claim. If agents could then study which objections we overlooked and why, they might [improve on the review methods we gave them](../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md). That’s how we hope to turn more computation into [more useful discoveries for the same human attention](../theory/increasing-computational-autonomy-relocates-human-effort.md).

## What do we gain by expressing discoveries in text?

One agent can pick up where another left off [without reconstructing the investigation](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) or waiting for the next round of training. A written claim can be short enough to hand over. A program can preserve distinctions that a score would erase. Both stay open to inspection and challenge.

Consider a problem we studied at Commonplace: how can we tell when an agent’s attempt to be helpful leads it to give a wrong answer? Imagine a choir director asks an agent, “Is the studio free to book on Friday?” It is. The choir needs twelve stools and the studio has eleven. Compare two possible replies:

- “Yes. Bring one extra stool.”
- “No. The studio is one stool short.”

The shortage changes what the choir needs to bring, not whether it can book the room. Our [note about the missing stool](../theory/a-fact-can-be-worth-reporting-without-changing-the-answer.md) puts it this way:

**A fact can be worth reporting. That doesn’t mean it should change the answer.**

It took two sentences to state the distinction and [a whole investigation to make it testable](../reference/case-studies/from-an-investigation-to-two-sentences.md). Here’s how the test works. Add a twelfth stool to the studio. The answer to “Can we rehearse without bringing any stools?” changes from no to yes. The booking answer stays yes. Now give Friday’s slot to another choir. The booking answer should change to no.

In an unpublished study, we asked models to write checklists for making these decisions. Other models applied them. A checklist that always says yes or always ignores the stools can’t get every case right. Research agents [specified the expected answers and wrote a scoring program](../reference/case-studies/from-an-investigation-to-two-sentences.md#how-the-team-made-the-difference-testable).

That program is part of what we know. It checks separately for rejecting a free room because it lacks a stool and accepting a room that’s already booked. Saving only the pass count would [erase that distinction](../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md), even if the count were exact.

Both the sentence and the program stay open to challenge. We can [inspect the scoring rules in the code](../theory/inspectable-artifact-not-supervision-defeats-the-blackbox-problem.md) and [challenge the reasons for them](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) even when we can’t explain why a model gave a particular answer. That is the explainability we gain.

## Can agents improve their own research methods?

Our records don’t tell us who first thought of the booking test. Could an agent invent the next one?

AI researchers Khurram Javed and Richard Sutton [argue for continuing to update model weights](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) to form new concepts. Sergey Levine gives [another reason to update the weights](../sources/sergey-levine-general-purpose-robotics-2027.ingest.md#quotes): what we learn today can change how we understand an earlier experience. Could agents using a fixed model [develop concepts in writing](../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) and recognize which earlier conclusions to reconsider?

### Discovering a distinction nobody supplied

Suppose a fixed model can only recombine familiar ideas. [A team can still discover a distinction it could already express](../theory/recombining-familiar-concepts-can-yield-a-new-distinction.md). Everyone might understand deadlines without anyone thinking to ask whether the warning reached the choir director before the last chance to bring the stool.

The model also [needn’t propose every idea the agent considers](../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md). A separate program could [generate possible rules for the agent to test](../theory/generate-and-verify-reaches-any-finite-configuration.md). But imagine scoring those rules by whether they issue a warning. A warning that comes too late would earn full marks.

### Finding a new use for a familiar distinction

Imagine an agent joins the team and reads our note about the stool. [Reading it isn’t enough](../theory/knowledge-storage-does-not-imply-contextual-activation.md). Suppose the team takes a perfect booking score as evidence that its assistant gives the director all the information needed to plan rehearsals. The new agent notices that “Yes” and “Yes. Bring one extra stool” both pass the booking test. It asks the director what difference the warning would make. “Without it, we’d turn up one stool short.”

The team designed the test to catch an assistant that lets a warning change the booking answer. The new agent used the same distinction to expose the opposite problem: an assistant could pass without ever warning anyone.

<span class="pull-quote">An AI agent that achieves a perfect score on every test may still have something important to discover: what the tests fail to measure.</span>

The team had a theory about its own test: a perfect score meant the director had all the information needed to plan rehearsals. In our story, the agent found a counterexample. It could use that counterexample to devise a new test: *Find two cases where the right answer stays the same but the person asking should do something different. Would an assistant that gives the necessary warning score better than one that just gets the answer right?*

One counterexample can expose an assumption shared by many tests. If the team keeps the explanation of what went wrong, could it revise those tests with [fewer new observations](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) than if it kept only the cases and scores? That would be a gain in sample efficiency.

## Who directs the next investigation?

Finding a counterexample is one thing. Deciding to look for one is another. In writing that story, we gave the agent the idea of questioning a perfect score. Who would think to ask the director when every test was passing?

In [one review at Commonplace](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), an agent made 21 local repairs to two drafts about how new concepts arise. Then the person directing the review asked what the first draft was supposed to establish. The team separated two questions: what can a model do on its own, and what can a search guided by that model do? Some claims the team had been carefully qualifying could now be dropped.

At that person’s request, two agents independently reconsidered the original drafts. Both questioned whether one draft fairly represented a source. Neither explained how the two arguments got in each other’s way. The invitation leaves the harder question open: would an agent have interrupted the repairs on its own?

We want agents to decide [which problems deserve investigation](../theory/open-ended-improvement-allocates-search-before-evaluation.md) before they know what they’ll find. We’d say they had closed the loop if they could pursue those problems, invent and test new methods, reject bad changes and put useful ones to work, then reconsider their own criteria in light of what they discover.

Suppose we could afford to pursue every worthwhile investigation we see today. How many new ones would the agents uncover along the way? Could they get better at finding research problems by studying how they found or missed earlier ones? We haven’t demonstrated that agents can sustain this kind of open-ended inquiry. We keep a list of [what still depends on people](../theory/questions/what-gaps-remain-in-our-learning-loop.md).

## When might revising text beat further training?

Andrej Karpathy has proposed a [“cognitive core”](../sources/andrej-karpathy-agi-is-still-a-decade-away.ingest.md#quotes): a model that retains strategies for thinking and looks up much of what it needs to know. We’re interested in how far that division of labor can go. Could an agent look up better ways to think, too? Where one model needs training on many examples, a stronger model might read the note about the stool and devise a test for an entirely different problem.

Why not train the stronger model too? One consideration is [how often the team uses a method before revising it](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md). For a handful of uses, a few sentences may cost less than training. But a test that lasts only a day might run a million times. Wouldn’t training pay then?

For a check we can specify exactly, we have a third option: write a program. Suppose all three approaches work equally well and their costs rank as follows:

| How we retain the method | Cost to prepare | Cost per use |
| --- | --- | --- |
| Written instruction | Lowest | Highest |
| Model training | Intermediate | Intermediate |
| Program | Highest | Lowest |

Under these assumptions, [training can be cheapest only for an intermediate number of uses](../theory/with-intermediate-setup-and-per-use-costs-training-wins-only-at.md). A stronger model might need less explanation to apply the note and fewer attempts to write a reliable program. Training may get cheaper too. But if we can check a change to the booking test locally while a model update still requires checks across many tasks, the range where training wins could shrink.

Why might that lead to more discoveries? We already have more leads than we can afford to pursue. If a stronger model can work from a short explanation, the team could spend the time and computation saved on checking earlier investigations for the same blind spot. Our bet is that enough of those leads will pay off to outweigh what further training could have taught the model.

Sometimes training will win. Imagine a team finds a short instruction that helps agents distinguish a useful warning from a reason to change a verdict. A model developer uses the discovery to improve training. The team can now try the new model on fresh cases, with and without the instruction.

<span class="pull-quote">If a new model no longer needs a written instruction to avoid a mistake, we can retire the instruction. We should keep the test that told us when to stop.</span>

Training a general skill could pay off across many versions of a test. Even a cheap program helps only if the team recognizes when to run it. A model that spots a misleading score on its own might beat one that has to find the right advice in a growing library.

## What would change our minds?

**On autonomy.** Asking agents to examine our tests gives them a job. Pointing out that a perfect booking score can conceal a missing warning supplies the crucial insight. If inquiry repeatedly stalls until a person supplies such insights, despite agents having the time, evidence and authority to redirect the work, that counts against our first bet.

**On learning outside the weights.** Start three teams with the same model, notes, code and budgets for time, computation and human help. All can keep their observations and scores, and write notes and programs as they work. Vary how they can pass new research methods on to later investigators: through text and model weights, through text alone or through weights alone.

How many useful conclusions survive independent scrutiny and help later work? Compare each restricted team with the one that can use both routes. With stronger starting models, we expect the team that can’t pass on new explanations and programs to fall further behind than the team that can’t update weights. If losing weight updates hurts more across successive generations of stronger models, we’d reconsider.

Even if both bets fail, our practical aim stands: more useful knowledge, with better reasons to trust it, for the human judgment we spend. A team that can show us how it reached a conclusion, what it tested and where it might be wrong would already be worth building.

**When our present methods have answered every question we thought to ask, who will discover what we missed?**

Our [code and wiki are open on GitHub](https://github.com/zby/commonplace). Pick a claim you doubt and show us a case it gets wrong. Try one of our methods on a problem we haven’t considered. Tell us [what you found](https://github.com/zby/commonplace/discussions) or open a pull request with a better explanation, a test or a change to the code.

For related work, see [Research programs comparison](./research-programs-comparison.md), which places Commonplace alongside the Mismanaged Geniuses Hypothesis, Exo and HyperAgents.
````
