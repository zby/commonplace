---
description: "Fixed-weight AI agents, inherited programs and checked guarantees: a proposed test of whether successive discoveries can reduce what each fresh session needs to understand."
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md
  - kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md
  - kb/theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md
  - kb/reference/commonplace-declared-frame.md
  - kb/theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/definitions/codification.md
  - kb/theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md
  - kb/theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md
  - kb/theory/discriminating-examples-may-outlast-principles-across-upgrades.md
  - kb/theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md
  - kb/reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md
  - kb/reference/adr/140-tag-heads-are-selective.md
---

# Can fixed-weight AI agents sustain open-ended progress?

> **Working draft for discussion.** Everything may change. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Imagine a scientific community in which every scientist wakes up each morning with exactly the knowledge and abilities they had on the day they graduated.

Everything else survives. The laboratories, instruments, books, computer programs, experimental results and correspondence. The scientists can even leave instructions for their future selves.

How far could science progress under these conditions?

Until recently this would have been a rather impractical thought experiment. Today we can build something remarkably close to it. A language model with fixed weights starts every session with the same abilities; what it learned yesterday is gone unless something outside the model kept it. **Can fixed-weight agents keep making discoveries as the work they build on grows beyond what any one session can reconstruct?**

We don’t know. But some discoveries reduce how much the next scientist has to understand before she can make a discovery of her own. Could that happen often enough to keep the frontier within reach?

## Did the star really dim?

Imagine that our scientists run an observatory. One morning an astronomer notices that a star appears to have dimmed by one per cent for two hours during the night. Could a planet have passed in front of it?

First she needs to know whether she can trust a change that small. She finds that her predecessors spent months measuring how the camera responds to light. They wrote a program to correct the images and left her this result: *Under the conditions we tested, the camera and correction program together can measure changes in brightness to within a tenth of one per cent.*

She checks the observing conditions against their list. Satisfied, she searches the archive for earlier dips. They come at intervals of eleven days. She leaves a prediction of when to look for the next one.

**What the new work depends on can be much larger than what its author must understand.** The prediction depends on months of work on the camera. The astronomer needed to know how much error to allow for, but she could skip the details of how the program corrects each image.

## What can the next scientist take for granted?

This is how [an abstraction can remove prerequisites for the next advance](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). It tells a successor what to rely on and under what conditions. The difficulty is knowing whether those conditions still hold.

Suppose the next dip arrives on time. This time a second telescope watches too. It sees no dip at all.

That morning’s astronomer has only the written prediction and the observatory’s records to go on. She compares the times of the dips with the log of where the telescope was pointing. At every dip, the star’s image fell on the same narrow strip of the detector. She looks up other stars whose images crossed that strip. They appeared to dim too.

The eleven-day rhythm came from the observatory’s new schedule of small shifts in the telescope’s aim. Once each cycle, the star’s image crossed a strip where the detector was less sensitive. The original tests had kept each star on the same patch of the detector. Nobody thought to put that condition on the list.

The astronomer maps the strip and changes the program to flag observations made there. The astronomers exclude those measurements from their search for planets.

**What might the observatory be missing?** The next morning, another astronomer plots the times of the flagged observations for each star. For some stars the gaps recur every eleven days. Suppose a planet passes in front of one of those stars every eleven days. If the first passage falls entirely inside a gap, every subsequent one could too.

She uses the map and the pointing schedule to predict the next gaps. Instead of asking the second telescope to confirm dips the first one *saw*, she asks it to watch for dips the first one *couldn’t see*.

## Can the frontier keep moving?

A large enough catalogue of stars could keep our scientists busy for centuries. Give each graduate a different star to study, and the community might make a discovery every day without ever going beyond what any one of them could have done on graduation day.

At the observatory, one discovery led to another. The calibration made it worth investigating a small dip. The disagreement between the telescopes led to the map of the faulty strip. The map let the next astronomer predict gaps in the observations and put the second telescope to a new use.

**Could a chain like that continue for a hundred generations of astronomers?** Here’s our conjecture:

> **A scientific community can repeatedly turn its discoveries into starting points that leave the next scientist less to understand and enough time to make a further advance.**

Saving work isn’t enough. Suppose it takes a year to understand what’s needed for the next discovery. A brilliant textbook brings that down to a week. Our scientists still have only a day.

They need a way to catch up before nightfall, with time left to do something new. Whether the community can keep advancing without adding people or computers is a harder question.

### How much does each scientist need to understand?

Human scientists have a lifetime rather than a day to catch up with their predecessors. But they face the same choice between learning faster, dividing the work and finding a way to skip some of it. Suppose an astronomer needs a year of study before she can contribute to a project. How could she start in six months?

- **Teach it faster.** A better textbook covers the same material in six months.
- **Divide it.** Two specialists each spend six months on different parts, then work together. Between them, [the specialists still spend a year studying](../../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md), plus time coordinating their work. Each must also understand enough of the other’s work to use it.
- **Need less of it.** If half the year would go into studying the camera, a calibration she can trust might save her those six months.

Only the third lets the researchers skip part of the material altogether. That’s the possibility our conjecture depends on.

### How much work did the community save?

Someone still has to keep the calibration trustworthy. If a programmer rewrites the correction program for speed, who checks that it still meets the old error limit? A morning saved by one astronomer might cost her colleagues weeks of work. For AI agents, too, a task may fit comfortably into one session because a hundred others did the preparation.

And what if the astronomers repeat the calibration anyway?

We encountered a smaller version of this problem in Commonplace, our research project on how people and AI agents organize knowledge work. We once let authors [mark a wiki page complete](../../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md). A program checked that readers could reach every note tagged with the page’s topic, directly or through another topic page.

Yet [the person directing the agents reported](../../reference/adr/140-tag-heads-are-selective.md) that they often searched anyway. The check worked as written. Our mistake was assuming it saved a search.

## A test with fresh agents

We already have evidence that an AI system can improve without changes to the underlying model’s weights. In [Joel Niklaus’s experiment](../../sources/niklaus-evolve-the-harness.ingest.md), an automated process revised the code around a fixed model. On legal tasks the process had never seen, the share of grading criteria met rose from 63.4% to 80.1%, though only 5% of tasks were solved in full. [People helped repair the process itself](../../theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md).

The astronomers face a different challenge. **Can they keep making discoveries once they can no longer reconstruct in a day the work they depend on?**

Here’s a test we haven’t run. Choose a sequence of problems in which each solution helps solve the next. As the chain grows, ask a separate set of fresh agents to reconstruct the earlier results from the original evidence. We want to find the point at which they can no longer do that reliably in one session.

We’d start with a harder test than our conjecture requires. We’d limit the community’s total resources as well as each agent’s time.

Give two groups of agents the same model, the same sequence of problems and equal budgets. Each fresh session inherits its group’s programs and searchable history. One group also passes on checked statements of what the programs do and when it is safe to use them. Preparing and maintaining those statements comes out of its budget.

At intervals, give a fresh agent from each group the same new problem, one that draws on several earlier results. Allow one session apiece. Occasionally change a condition, as the observatory did when it began shifting the telescope. Do the agents notice which results need checking again?

**Can either group keep advancing past the point where reconstruction breaks down?** Compare the fraction of follow-up problems each group solves correctly in one session on either side of that point. We expect the checked statements to let some agents keep advancing where their counterparts get stuck.

If the group with only programs and history keeps up, we have little reason to insist on separate guarantees for these problems. They may already have inherited enough abstraction in the programs themselves.

If neither group can take the next step, we still need to find out why. Did the agents spend the session catching up, or did they get stuck on the new problem itself? One way to tell is to give a fresh agent the earlier results it needs, already selected and explained, and see how far it gets in one session.

Choosing the problems ourselves lets us test whether the agents can take the next step. It leaves open whether they would have noticed the problem. An agent asked to look for gaps in the observations deserves only part of the credit for discovering the blind spot.

## Why not just train?

A model’s weights are the numbers that training adjusts. Holding them fixed lets us study what agents gain from the records and tools they inherit. But if we want the agents to get better at recognizing faulty observations, why impose that restriction?

In his essay *The Bitter Lesson*, reinforcement-learning researcher Richard Sutton asks which methods can keep taking advantage of more computation. His answer: "The two methods that seem to scale arbitrarily in this way are search and learning." ([Sutton](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md), verbatim)

Suppose we train a model on the observations, including where each star’s image fell on the detector, to predict which dips a second telescope will confirm. It might learn to discount dips on the faulty strip without anyone identifying the strip. Could agents instead discover the fault and write a rule for future observers? On [our reading of the Bitter Lesson](../../theory/the-bitter-lesson-selects-production-methods-not-representational.md), what matters is how the community discovers what works, not whether the result is retained in the model’s weights or in instructions for future agents.

Training has one considerable advantage. It gives us a general way to use prediction errors to adjust the model’s weights. Our astronomers face a different problem. When the telescopes disagree, should they revise the calibration, the observing procedure, the correction program or their interpretation of the dip? We know of [no equally general method](../../theory/the-bitter-lesson-selects-production-methods-not-representational.md#the-machinery-asymmetry-explains-the-misreading) for deciding which of their earlier conclusions to revise.

In our story, someone had the idea of comparing the dips with the pointing log. More computers could test that idea against more stars. **But if every new idea has to come from a person, how long will adding computers keep helping?**

## What might a lifetime of experience give us that a library cannot?

We took away the scientists’ memories of yesterday but left them their inventiveness. **Have we granted our AI agents too much?**

[Sutton and Khurram Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), who founded a lab to work on continual learning, argue that continual concept formation requires updating the weights. Vishal Misra, a computer scientist at Columbia University, says of today’s models: "these models navigate, they do not create" ([Misra](../../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim).

The astronomer’s hardest step was thinking to group the dips by where the light fell on the detector rather than by which star it came from. Perhaps an agent would never think of that. But [a program could try many ways of grouping the observations](../../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md). Two questions remain. Can the agents recognize a good idea they would not have had themselves? And can the search reach it in time?

**Even if agents can discover new ideas, how will they recognize when to use them?**

Consider an experienced programmer who hears a request for a new feature and immediately recognizes that the program already does the job. A newcomer could read the account of the existing feature and understand it perfectly. What would prompt the newcomer to look it up?

In [*Programming as Theory Building*](../../sources/programming-as-theory-building.ingest.md#quotes), Peter Naur describes a team taking over a compiler. Despite annotated code, extensive design documents and personal advice, the new team proposed extensions that ignored documented facilities. The original team could see how to use those facilities at once.

An AI agent might search the documentation quite differently. But both the newcomers and the agent face the same problem: the request describes what the user wants, not which existing feature could provide it. Naur’s case leaves open [whether a different way of presenting the information would have helped](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md).

Each morning the scientists must notice which lessons apply, find them and keep enough of them in mind to do the work. An experienced scientist may recognize the situation at once. Even if an agent could find the right lesson instantly, it would still have to [fit that lesson alongside everything else it needs to consider](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md).

Sometimes the community can build an instrument that does the recognizing. By [turning a rule into an automatic check](../../theory/definitions/codification.md), the astronomer spared her successors the trouble of remembering where the faulty strip was. The flags also gave them a way to find the gaps in their observations.

## When a stronger graduating class arrives

There’s a practical objection to the whole thought experiment. Why worry about the limits of today’s model if a better one will arrive before we reach them?

Imagine a new class of scientists arriving at the observatory. They understand in an hour what took their predecessors a day. Was the earlier work wasted?

We can try withholding parts of the record to see [what the new class still needs](../../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md). A stronger class might readily invent a better way to search for periodic dips. It could hardly deduce from first principles when this observatory changed the way it pointed its telescope. And the [hard-won pair of observations](../../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) in which only one telescope saw the dip could give the new class a quick test of its correction program.

We can ask two different questions about the new graduates. On their predecessors’ problems, how much of the old guidance can they now do without? And when we give them the [hardest work they can reasonably attempt](../../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md), which tools and checks do they need then?

## How far could the scientists get?

We don’t know whether the astronomers can keep advancing indefinitely. No finite experiment could establish that. But we can try to take them past a point where we had good reason to expect progress to stop.

The result we would most like to see in [the Commonplace research program](./research-program.md) is a chain of discoveries long enough that no single session could reconstruct it. An agent notices a problem its predecessors had overlooked, uses their work to solve it and leaves something that lets a successor go further. We want to see that happen repeatedly with the same model, while keeping account of the total work and identifying the decisions people still make.

Perhaps our scientists will eventually spend every morning checking yesterday’s results and every afternoon repairing the instruments. Perhaps they will encounter a problem that only someone with years of personal experience could recognize.

Or perhaps, given enough mornings, they could build a science that none of them could reconstruct in a lifetime.
