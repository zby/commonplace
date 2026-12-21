# What should one generation of AI agents leave for the next?

> **Working draft for discussion.** Everything may change. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Tomorrow’s language model might do in one pass what takes today’s agents a checklist and several rounds of review. You can retire the checklist. Should you also throw away the history of how you arrived at it?

One entry describes an edit that looked harmless until it broke an argument in another document. Given a dozen such cases, could the new model build a tool that warns authors *before* they break the next argument?

**How can we organize what agents leave behind so that each new generation can accomplish more than it could without that inheritance?**

That’s the question behind [Commonplace](../../index.md). We’re making a further bet: **even if models stopped improving tomorrow, today’s agents could keep extending what they can do by changing the knowledge, methods and tools they pass on.**

## What must the participants themselves learn?

Scientists inherit results, instruments and methods for testing claims. They also keep learning. How much progress depends on changes in the scientists themselves?

In [Peter Naur’s account of a compiler handover](../../sources/programming-as-theory-building.ingest.md#quotes), the successors had annotated code, design discussions and access to advice. Yet the original authors judged that proposed extensions ignored facilities already described in the documentation. [What seemed not to have carried over](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md) was the ability to recognize a new request as an instance of a problem the compiler already solved.

With agents we can hold the model weights fixed while the shared record and tools change. When a stronger model arrives, we can hold the record fixed instead.

## Our first attempt is a wiki

[Commonplace investigates open-ended learning in localized forms](../../reference/commonplace-declared-frame.md#research-focus). By [localized forms](../../theory/definitions/representational-form.md#applying-the-labels) we mean natural language and formal symbols. We can edit an explanation or a program without retraining a model. But as the opening example suggests, being able to edit a claim doesn’t mean we can [trace what depends on it](../../theory/definitions/system-decomposition.md).

We’re using Commonplace to develop Commonplace. Our first subject is how people and agents can build and use a wiki together. Why start there?

We once let authors [mark a topic page complete](../../reference/adr/superseded/026-tag-readme-type-with-completeness-and-coverage-marks.md). Software checked that the page linked to every note carrying the topic’s tag. Agents could then skip a separate search.

**Nothing checked whether anyone skipped it.** Our human maintainer, the operator, [saw agents searching anyway](../../reference/adr/140-tag-heads-are-selective.md). We retired the mark. Today a program lists every member and authors recommend what to read.

[We count the operator, agents, wiki and tools as one system](../../reference/commonplace-declared-frame.md#the-boundary). The model provider and weights sit outside. This system is [reflective](../../theory/definitions/reflective-system.md) about search: what happens during searches can change the instructions that guide later searches.

**The methods we use to develop knowledge can themselves be a subject of inquiry.** We can review our instructions for reviewing just as we review a claim about a compiler. Better instructions might then help us find further faults in those very instructions.

We’re building Commonplace for other work too. A team can use it as a knowledge base without asking it to improve itself. Agents that [build and maintain the software a new subject demands](../../theory/new-domains-can-turn-theory-builders-into-software-houses.md) would start doing the work of a software house.

## Why might the weights have to change?

[Richard Sutton and Khurram Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) argue that continued concept formation requires weight updates. We see a related difficulty even after a concept exists: the [recurring cost of using a lesson](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). An agent may need to recognize that a lesson matters before it knows to look it up, then retrieve several others to understand it. Maintaining shortcuts could consume the savings.

And who discovers what to record? Would a model [think to measure searches avoided](../../theory/questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md)? Could it [judge what a few redundant searches establish](../../theory/questions/can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md) about the shortcut’s value? Would it [recognize a wider use](../../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) for the distinction between permission to skip work and work actually saved?

## Three conjectures about learning from ordinary work

A retained change counts as [learning](../../reference/vocabulary-collisions/learning.md) when it alters later behavior. Our [objective](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is more useful, better-warranted knowledge work for the human judgment spent. We don’t know what problems future agents will face. Rather than test the whole ambition, we propose three narrower predictions.

### 1. Retention: can the wiki stay useful as it grows?

**As cases accumulate, we expect agents to make decisions more cheaply with inherited rules, examples and checks than by reconstructing the rules from the history.**

A validator can reject unregistered tags. That decision is easy to [codify](../../theory/definitions/codification.md). Does a note *deserve* a particular tag? A rule illustrated by two borderline cases might save a reviewer from reading a hundred earlier decisions. Our [comparison of agent memory systems](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) suggests a further choice: should agents look up those cases or receive them with every review?

Compare new decisions at equal quality. Count [upkeep](../../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md) and exceptions. Saving model calls by demanding more human judgment counts against the prediction. Even a clear saving could come from a rule a person supplied.

### 2. Criticism: does keeping a diagnosis help next time?

**We expect inherited explanations to help agents discover problems their predecessors didn’t anticipate.**

Imagine a tool that retrieves earlier objections to a claim. Its authors measure how often it finds the right objections. An agent reading why we retired the completeness mark might ask whether reviewers still reconstruct those objections themselves. Suppose it discovers the tool delivers them only *after* reviewers have written their assessments. The explanation suggested a question, not its answer.

Would agents given the cases alone or a reminder to question assumptions find the fault as cheaply, counting the work of producing the explanation? [Citing the explanation doesn’t show it guided the repair](../../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md). Count misapplied lessons too: rejecting a validator because nobody reads its reports would be a mistake if it already blocks invalid submissions.

### 3. Method change: can agents discover what to investigate next?

**We expect agents investigating their own methods to make changes that help their successors discover and correct further faults in those methods.**

While writing this article we [revised two notes about concept formation](./automated-vs-role-first-revision-episode.md). Automated reviewers suggested qualifications. The operator approved patches. Both notes grew harder to read. Then the operator asked what job each note should do. We could drop whole arguments along with their qualifications.

Here the operator noticed the problem. Could agents discover for themselves when their review procedure needs changing? Suppose they add a step to review: investigate edits that authors later undo. Could that reveal, for instance, that a rule rewarding brevity leads reviewers to cut necessary qualifications?

We’d look for [one improvement making the next easier](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md). During ordinary work, do successors find and correct more faults in the review procedure than they would with the old procedure and a reminder to question it? Compare at equal cost, including false alarms and upkeep.

If the operator still has to start each investigation, we may have improved how agents answer questions without improving how they choose them.

## What happens when a stronger model arrives?

Return to the checklist. Its instructions may be obsolete. Could a successor use [the cases that led to it](../../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) to build the dependency checker we imagined?

Ask [what the same record adds](../../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md) for **each** model on comparable work. Give both the original sources. Compare what each model can do with the organized record, with the raw history alone and without either. Count the cost of maintaining and using the record.

A stronger model might gain less because it can reconstruct the work cheaply. It might even do worse if our instructions force it through obsolete workarounds. And if we [assign harder work](../../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md), demand for help may persist while particular procedures become obsolete.

The two parts of the program can come apart. Years of fixed-weight progress might leave little of use to a stronger model. Or today’s agents might leave a record they can barely use, from which a successor makes a discovery none of them could afford to pursue.

## What the evidence can tell us

**All three conjectures remain untested.** Holding the model fixed rules out an upgrade as the explanation for progress. It leaves the operator’s contribution intact.

In a [replay of the two concept-formation notes](./historical-replay/README.md), two fresh readers using the same model independently questioned how one note treated its source. Neither identified the conflict between the notes’ purposes. Even our neutral request supplied the decision to look again.

**Any finite demonstration we construct could be met by a system specifically designed to pass it.** Plant a defect and we can test whether agents find it. We’ve already chosen [a kind of problem worth looking for](../../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). A stronger test commits to a method before new work arrives and follows what agents discover in ordinary work.

[The operator is part of the system’s error-detection mechanism](../../theory/removing-the-operator-can-hide-missed-problems.md). If we stop pointing out errors and count only investigations agents open, the record can look better because mistakes go unnoticed. We can keep looking independently and compare findings afterward.

For now we track [which decisions move from people to agents](../../articles/bootstrapping-autonomous-selection-based-learning.md#the-bootstrap) rather than predict that they will. We ask separately whether the record changed those decisions and [whether later work improved](../../articles/testing-autonomous-selection-based-learning.md).

Even writing this article poses an attribution problem. The operator asked what distinguishes our ambition from [Joel Niklaus’s search for better code around a fixed model](../../sources/niklaus-evolve-the-harness.ingest.md#quotes). Its [proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) could change the code but not the rule for choosing between versions. Could agents discover faults in that rule too?

In answering the operator, the drafting agent proposed [the sentence about finite demonstrations](./brainstorming/README.md#who-supplied-what). The operator picked it out and asked us to discuss the difficulty of writing this article in the article itself.

If we had kept only the finished article and the name of the agent that wrote it, who would we think had decided what mattered?
