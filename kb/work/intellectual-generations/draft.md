---
description: "Astronomers who forget each day’s work illustrate how a successor can use a result without repeating the investigation behind it. Four proposed tests ask whether AI agents can keep doing it."
type: articles/types/article.md
brief: draft.brief.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/reference/commonplace-declared-frame.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md
  - kb/theory/shorter-learning-loops-can-accelerate-discovery.md
  - kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md
  - kb/theory/raw-accumulation-does-not-create-usable-memory.md
  - kb/theory/maintenance-capacity-must-match-harmful-artifact-inflow.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md
  - kb/theory/improvements-can-accumulate-without-compounding.md
  - kb/theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md
  - kb/theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md
  - kb/theory/removing-the-operator-can-hide-missed-problems.md
  - kb/theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/definitions/codification.md
  - kb/theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md
  - kb/theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md
  - kb/theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md
  - kb/theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md
  - kb/theory/discriminating-examples-may-outlast-principles-across-upgrades.md
  - kb/theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md
  - kb/notes/what-does-a-learning-system-gain-by-retaining-a-theory.md
  - kb/notes/what-would-count-as-a-better-improver.md
  - kb/notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md
  - kb/notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md
  - kb/notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md
  - kb/reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md
---

# Can fixed-weight AI agents sustain open-ended progress?

> **Working draft for discussion.** Everything may change. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Imagine a scientific community in which every scientist wakes up each morning with exactly the knowledge and abilities they had on the day they graduated.

Everything else survives. The laboratories, instruments, books, computer programs, experimental results and correspondence. The scientists can even leave instructions for their future selves.

How far could science progress under these conditions?

Until recently this would have been a rather impractical thought experiment. Today we can build something remarkably close to it. A language model with fixed weights starts every session with the same abilities; what it learned yesterday is gone unless something outside the model kept it. **Can fixed-weight agents keep making discoveries as the work they build on grows beyond what any one session can reconstruct?**

We don’t know. But some discoveries make it easier for the next scientist to reach the frontier. Could that happen often enough to keep the frontier within reach? We propose four hypotheses to test.

## Did the star really dim?

Imagine that our scientists run an observatory. One morning an astronomer notices that a star appears to have dimmed by one per cent for two hours during the night. Could a planet have passed in front of it?

First she needs to know whether she can trust a change that small. She finds that her predecessors spent months measuring how the camera responds to light. They wrote a program to correct the images and left her this result: *Under the conditions we tested, the camera and correction program together can measure changes in brightness to within a tenth of one per cent.*

She checks the observing conditions against their list. Satisfied, she searches the archive for earlier dips. They come at intervals of eleven days. She leaves a prediction of when to look for the next one.

**What the new work depends on can be much larger than what its author must understand.** The prediction depends on months of work on the camera. The astronomer needed to know how much error to allow for, but she could skip the details of how the program corrects each image.

## What a successor can skip

This is how [an abstraction can remove prerequisites for the next advance](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). It tells a successor what to rely on and under what conditions. The difficulty is knowing whether those conditions still hold.

Suppose the next dip arrives on time. This time a second telescope watches too. It sees no dip at all.

That morning’s astronomer has only the written prediction and the observatory’s records to go on. She compares the times of the dips with the log of where the telescope was pointing. At every dip, the star’s image fell on the same narrow strip of the detector. She looks up other stars whose images crossed that strip. They appeared to dim too.

The eleven-day rhythm came from the observatory’s new schedule of small shifts in the telescope’s aim. Once each cycle, the star’s image crossed a strip where the detector was less sensitive. The original tests had kept each star on the same patch of the detector. Nobody thought to put that condition on the list.

Suppose the astronomer maps the strip and changes the program to flag observations made there. The next astronomer can dismiss a similar false alarm in minutes. She spends the rest of the morning investigating another star and finds a dip that both telescopes recorded.

Even when the conditions are clear, someone has to keep the guarantee trustworthy. If a programmer rewrites the correction program for speed, who checks that it still meets the old error limit? If every astronomer has to repeat the calibration, the saving disappears.

However much knowledge the community accumulates, each scientist still has only a day to understand enough to contribute. A growing team can divide the work among more people. Our central conjecture is that the discoveries themselves can help too:

> **A community can turn earlier achievements into starting points that reduce what its members need to understand to make the next advance, often enough to keep the frontier within reach.**

## A day, a lifetime, or a larger team?

Human scientists have a lifetime rather than a day to catch up with their predecessors. They too must find a way to reach the frontiers of a growing science and still have time to extend them.

Suppose it takes a year to master everything a research project requires. There are three ways to start sooner:

- **Teach it faster.** A better textbook covers the same material in six months.
- **Divide it.** Two specialists each spend six months on different parts, then work together. Between them, [the specialists still spend a year studying](../../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md), plus time coordinating their work. Each must also understand enough of the other’s work to use it.
- **Need less of it.** Someone discovers a theorem that lets the researchers skip half the material.

The theorem does for the researchers what the calibration guarantee did for our astronomer: it reduces what they need to understand before they can begin.

The distinction matters when we ask what would count as progress. If we can hire more scientists every year, the community might keep advancing even as each discovery takes more work, as long as no scientist’s share outgrows what one person can learn. Can it keep advancing with the same number of scientists, the same working day and the same computing budget? That’s a harder question. The total cost of using and maintaining earlier work must then leave room for new work. Harder still: can the scientists improve their methods enough to make *more* progress with those resources?

For AI agents we have to count all the sessions, including failed attempts and upkeep. A task may fit comfortably into one session because a hundred others did the preparation.

## Why keep the weights fixed?

A model’s weights are the numbers that training adjusts. By keeping them fixed and starting each session afresh, we can study what better records and tools contribute without a model upgrade.

There is a practical reason too. We work with hosted frontier models whose weights we cannot change, so improving performance at that frontier means improving what happens outside the weights. Training a comparable model ourselves would cost far more than editing records.

Researchers working on continual learning aim to make weight updates fast and reliable. Editable records already give us a [tight feedback loop](../../theory/shorter-learning-loops-can-accelerate-discovery.md): we can revise an instruction after one task and try it on the very next one. That matters when the outcome of one experiment gives us the idea for the next.

Two other potential benefits are **interpretability** and **sample efficiency**. We can read a revised instruction and see exactly what changed. And when conditions change, revising a written explanation may take fewer new observations than working out the solution again. We return to this possibility in [Hypothesis 3](#3-does-keeping-an-explanation-help-when-the-problem-changes).

A system can already improve without changes to its model’s weights. In one experiment, Joel Niklaus left a model’s weights alone and "let an automated loop rewrite only the code around it" ([Niklaus](../../sources/niklaus-evolve-the-harness.ingest.md), verbatim). A different language model proposed the changes. On legal tasks the loop had never seen, the share of grading criteria met rose from 63.4% to 80.1%. The share of tasks completed in full rose from none to 5%. [People, often working with a coding assistant, repaired the loop itself](../../theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md) along the way, including how it kept its history and chose between candidates.

This is one practitioner’s experiment, and it leaves two questions open. Can such gains keep building on one another? And how many of those repairs could agents have made without a person directing them?

We have to account for what people contribute in our own work too. If the operator spots a problem and the agents fix it, it would be easy to credit the agents with the whole improvement.

## Doesn’t this run against the Bitter Lesson?

We spend much of our time writing instructions for agents. Why not let computation discover what works instead? In his essay *The Bitter Lesson*, reinforcement-learning researcher Richard Sutton asks which methods can keep taking advantage of more computation. His answer: "The two methods that seem to scale arbitrarily in this way are search and learning." ([Sutton](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md), verbatim)

Suppose we train a model on the observations, including where each star’s image fell on the detector, to predict which dips a second telescope will confirm. It might learn to discount dips on the faulty strip without anyone identifying the strip. Could agents instead discover the fault and write a rule for future observers? On [our reading of the Bitter Lesson](../../theory/the-bitter-lesson-selects-production-methods-not-representational.md), what matters is how the community discovers what works, not whether the result is retained in the model’s weights or in instructions for future agents.

So far we’ve asked how agents can keep building on earlier work when each can take in only so much. What would adding computers change? They could test an astronomer’s idea against more stars. **But if every new idea has to come from a person, how long will adding computers keep helping?**

## What might a lifetime of experience give us that a library cannot?

**Our scientists may be too generous a model of an AI agent.** We took for granted that a scientist with no memory of yesterday can still have a new idea. Can a language model? [Sutton and Khurram Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), who founded a lab to work on continual learning, argue that continual concept formation requires updating the weights. Vishal Misra, a computer scientist at Columbia University, says of today’s models: "these models navigate, they do not create" ([Misra](../../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim).

The astronomer’s hardest step was thinking to group the dips by where the light fell on the detector rather than by which star it came from. Perhaps an agent would never think of that. But [a program could try many ways of grouping the observations](../../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md). Two questions remain. Can the agents recognize a good idea they would not have had themselves? And can the search reach it in time?

**Even if agents can discover new ideas, how will they recognize when to use them?**

Consider an experienced programmer who hears a request for a new feature and immediately recognizes that the program already does the job. A newcomer could read the account of the existing feature and understand it perfectly. What would prompt the newcomer to look it up?

In [Peter Naur’s account of a compiler handover](../../sources/programming-as-theory-building.ingest.md#quotes), a motivated team with annotated code, extensive design documents and personal advice still proposed extensions that ignored documented facilities. The handover shows how recognition can fail even when the information is available. It leaves open [whether a different way of presenting that information would have helped](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md).

Each morning the scientists must notice which lessons apply, find them and keep enough of them in mind to do the work. An experienced scientist may recognize the situation at once. For an agent, even a free search leaves [the cost of fitting the relevant lessons](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) into the limited amount of text the model can consider at once.

Sometimes the community can build an instrument that does the recognizing. By [turning a rule into an automatic check](../../theory/definitions/codification.md), the astronomer spared every successor the trouble of remembering where the faulty strip was and when to check for it.

## Commonplace: a laboratory for the fixed-weight predicament

We use [Commonplace](../../index.md) to develop Commonplace. Our agents work on a wiki about building and running systems like their own. They also revise the instructions and programs they use to find related work, check claims and organize the wiki. Other teams can use the wiki purely as a reference without modifying it.

Take the apparently simple job of finding all the notes on a topic. We used to let authors [mark a topic page complete](../../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md). A program checked that readers could reach every note tagged with that topic, either from the page itself or through another topic page. An agent who saw the mark could skip a separate search.

Did agents skip it? [In the operator’s experience](../../reference/adr/140-tag-heads-are-selective.md), they often searched anyway. We retired the mark. A program still supplies the exact list on request. Authors now use the topic pages to recommend where to start reading.

The check worked as written. The mistake was assuming that passing it reliably saved a search.

Today [the human operator is part of the system we study](../../reference/commonplace-declared-frame.md#the-boundary). The operator helps notice problems, choose investigations and judge the results. Our [practical aim](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is to produce more useful, better supported work for the human judgment spent.

How could we tell whether Commonplace makes good use of more computation today? Suppose an editor asks why reviewers keep missing unsupported claims. With a larger computing budget, agents could try several revisions to the review instructions and compare them on fresh notes. Which changes caught more errors? Which led reviewers to question sound claims? Did two changes that helped separately interfere with each other?

Here training has an advantage. It offers a general way to use errors in a model’s predictions to adjust many weights at once. When a reviewer misses a claim, which of a thousand interacting notes, instructions and checks should change? We know of [no equally general method](../../theory/the-bitter-lesson-selects-production-methods-not-representational.md#the-machinery-asymmetry-explains-the-misreading) for answering that question.

An editor can choose the question without having to suggest every comparison. If agents find a better review procedure, every later session can use it. **A community in which people choose the questions and agents help improve the methods could still keep advancing.** We also want to know whether agents can take over more of those choices.

## Four hypotheses we have yet to test

Perhaps agents with good search tools, a full history of the work and working code can reconstruct whatever else they need as they go. That is the alternative against which we want to test the value of keeping explicit guarantees, explanations and instructions.

### 1. Can agents repeatedly reduce what their successors need to understand?

Our astronomer could use months of calibration work without repeating it. She then turned her own discovery into a check that spared her successors another investigation. **Could this process continue for a hundred generations of astronomers?** Or would the accumulated conditions, exceptions and checks eventually take up the whole working day?

To test one way of reducing prerequisites, we can limit the next step to one agent working for one session. Imagine two groups of agents working independently on the same sequence of problems, with the same total budget. Each morning, fresh agents inherit their group’s programs and searchable history. In one group the agents also pass on checked statements of what the programs do and when it is safe to use them. Making and maintaining those statements comes out of that group’s budget.

At intervals, give one fresh agent from each group the same new problem, one that depends on several earlier results. Keep going until the work behind those results is far more than one session could reconstruct. Can each agent still take the next step? Which earlier arguments does it have to reconstruct? Change the conditions, as the observatory did when it began shifting the telescope, and see whether the agents notice which results need checking again.

We expect that agents who inherit reliable guarantees will sometimes be able to take a step that the other group cannot finish in time. The important test is whether they can leave an equally useful starting point for their successors, even once the earlier work has outgrown a single session.

If the group with only programs and history keeps up, its agents didn’t need the explicit guarantees for these problems. They may already have inherited enough abstraction in the programs themselves.

If neither group can take the next step, we still need to find out why. Did the agents spend the session catching up, or did they get stuck on the new problem itself? One way to tell is to give a fresh agent the earlier results it needs, already selected and explained, and see how far it gets in one session.

### 2. Can knowledge accumulate faster than the cost of finding, using and maintaining it grows?

Raw history is never searched without some structure, and someone must still work out what the records mean. The question is whether [doing that work once](../../theory/raw-accumulation-does-not-create-usable-memory.md) costs less than repeating it at each lookup.

Does this note belong under this topic? A short rule and two borderline examples might spare a reviewer from reading a hundred past decisions. But someone has to choose the examples and [keep them up to date](../../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md). Reviewers may spend time reading examples that rarely apply. A misleading example may quietly distort many decisions.

We would compare the total cost of equally good decisions using inherited rules versus a history that’s easy to search. As the record grows, do the savings on recurring decisions outweigh the costs?

### 3. Does keeping an explanation help when the problem changes?

An agent [skips build tests](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) when only documentation changes. Then an edit to the README breaks the build because the program that packages the software reads that file.

The agent keeps a new rule: run the tests if an edited file appears on the build’s input list. It could also keep the reason: *What matters is whether the build reads the file. We rely on the list to name every file it reads.*

Later, a documentation snippet outside the list breaks the build. The explanation suggests a question: how does the build find files the list misses? If it reads every snippet in a folder, the agent can correct the whole list instead of adding one file and waiting for the next failure.

An agent with only the rule could find the same answer. When one assumption fails but the underlying relationship holds, we predict that agents with the explanation will need [fewer new observations on average](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) to recover their earlier performance. We would measure total cost separately, including time lost following [misleading explanations](../../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md).

### 4. Can one investigation make later investigations more productive?

Here is a hypothetical continuation we haven’t tested. Agents draw a lesson from the completeness mark and add it to their review instructions: *When a tool promises to save work, find out which step its users stopped doing.*

Later, the wiki supplies reviewers with borderline examples. Would agents check whether reviewers still read a hundred past decisions? Would they find a cheaper way to help?

To tell whether agents [got better at improving their methods](../../theory/improvements-can-accumulate-without-compounding.md), we’d examine [later investigations](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md). Did they use the lesson? How good were their proposals, and what did they cost, compared with the old procedure or a simple reminder to look for wasted work?

Who chose the problem is a separate question. If we ask agents to investigate the examples, we’ve already [chosen it for them](../../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). Would they have chosen it themselves?

In [one Commonplace case](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), the operator asked what job a draft was meant to do. That led the operator and authors to separate questions that two drafts had tangled together. Two fresh agent sessions missed the tangle even when asked to reconsider the drafts. Two misses don’t establish that human judgment was indispensable.

To learn what agents notice during ordinary work, we need [independent observations](../../theory/removing-the-operator-can-hide-missed-problems.md) of problems they pass over. A record of the investigations they start can never tell us that on its own.

## When a stronger graduating class arrives

Suppose a new class arrives one morning that understands in an hour what took its predecessors a day. Was the earlier work wasted?

We can try withholding parts of the record to see [what the new class still needs](../../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md). A stronger class might readily invent a better way to search for periodic dips. It could hardly deduce from first principles when this observatory changed the way it pointed its telescope. And the [hard-won pair of observations](../../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) in which only one telescope saw the dip could give the new class a quick test of its correction program.

Written advice can travel between model families. In [one experiment](../../sources/knowledge-centric-self-improvement-2607.19592.ingest.md#quotes), agents received a short memo for each new problem, drawn from another model’s accumulated experience. No matter which of the two model families supplied the advice, the memos helped on both coding problems and visual puzzles. In the experiment on legal tasks, [Niklaus reported](../../sources/niklaus-evolve-the-harness.ingest.md#quotes) that instructions tailored to one model hindered another, even as code for repairing tool calls helped it. The two were tested together, so we don’t know how much each contributed.

What happens when the new model is *stronger*? In [a comparison on 63 tasks](../../sources/freehand-the-bitter-lesson-comes-to-agent-harnesses.ingest.md#quotes), researchers tried both a simple setup that leaves most decisions to the model and the model provider’s usual setup. Averaged across two model families, the simpler setup fell behind on the less capable models but came out ahead on the stronger ones. So a stronger model may need less of the provider’s usual setup on the same tasks. The study didn’t test records built up from earlier work, or harder tasks.

For our scientists, that leaves two questions. On the same tasks, how much does each class gain from the inherited work over what it can do unaided or with searchable history alone? Then give each class the [hardest work it can reasonably attempt](../../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md). Which tools and checks still help there?

## How far could the scientists get?

All four hypotheses remain untested. Even four positive results could not establish that progress can continue indefinitely. A finite experiment can, however, take us past a point where we had good reason to expect progress to stop.

The result we would most like to see next is a chain of discoveries long enough that no single session could reconstruct it. An agent notices a problem its predecessors had overlooked, uses their work to solve it and leaves something that lets a successor go further. We want to see that happen repeatedly with the same model, while keeping account of the total work and identifying the decisions people still make.

Perhaps our scientists will eventually spend every morning checking yesterday’s results and every afternoon repairing the instruments. Perhaps they will encounter a problem that only someone with years of personal experience could recognize.

Or perhaps, given enough mornings, they could build a science that none of them could reconstruct in a lifetime.

## Where to go next

- **[What does a learning system gain by retaining a theory?](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md)** The build failure in more detail, with tests for what an explanation adds.
- **[What would count as a better improver?](../../notes/what-would-count-as-a-better-improver.md)** How to tell whether a change made later investigations more productive.
- **[How could we tell if language models lack a necessary capacity?](../../notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md)** What we can infer when an agent fails to choose a worthwhile problem.
- **[How can Commonplace bootstrap an autonomous improvement loop?](../../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md)** Which decisions people still make and [how to test for improvement separately from autonomy](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md).
