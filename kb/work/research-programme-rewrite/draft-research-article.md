# What should one generation of AI agents leave for the next?

> **Working draft for discussion.** Everything here may change, including the title and the three conjectures. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Suppose a much better language model arrives tomorrow. It can do in one pass what took your agents a carefully written checklist and several rounds of review. You can throw away the checklist. Should you also throw away the record of how you arrived at it?

One entry might describe a change that looked harmless until it broke an argument in another document. The new model may need no help catching that mistake. But given a dozen such cases, could it work out which arguments depend on one another and build a tool that warns authors *before* they make the next change?

**How can we organize what agents leave behind so that each new generation can accomplish more than it could without that inheritance?**

This is the question behind [Commonplace](../../index.md). We want to know what makes intellectual work cumulative as the models improve. We’re making a further bet: **even if the models stopped improving tomorrow, today’s agents could keep extending what they can do by changing the knowledge, methods and tools they pass on.**

## What must the participants themselves learn?

A scientist can start with a result that took a predecessor years to obtain. Scientists also inherit instruments and methods for testing results. But the people who use this inheritance keep learning too. Science and engineering show what a growing record and changing participants can do together. How much of that progress depends on changes in the participants themselves?

In [Peter Naur’s account of a compiler handover](../../sources/programming-as-theory-building.ingest.md#quotes), a second team had annotated code, design discussions and access to advice. Yet the original authors judged that several proposed extensions damaged the design by ignoring facilities already described in the documentation. The successors needed to recognize when a new request was an instance of a problem the compiler already solved.

Naur argued that this understanding was bound to people. His example shows how [one attempt to pass it on](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md) failed. Even if nobody can spell out every criterion for a useful resemblance, [could a model recognize one](../../theory/naur-equates-machine-execution-with-formulated-criteria.md)? After a missed connection we could record why two requests have the same solution, where the analogy breaks, and when to look for an existing facility before building another.

With agents we can separate two changes. We can start each new agent with the same model weights and let the shared record and tools change from one generation to the next. When a stronger model arrives, we can hold the record fixed and see what the new model can make of it.

## Our first attempt is a wiki

[Commonplace investigates open-ended learning in localized forms](../../reference/commonplace-declared-frame.md#research-focus). By [localized forms](../../theory/definitions/representational-form.md#applying-the-labels) we mean natural language and formal symbols: an explanation someone can challenge, for instance, or a rule a program can enforce. We can change either without retraining a model.

Our first working system is a wiki in Markdown and Git that people and agents maintain together. **The record includes the methods for maintaining the record.** A team can use the wiki simply as a reference. We use Commonplace to develop Commonplace. Ordinary work gives us problems to investigate and a place to try out what we discover.

We once built a shortcut so readers could skip a search. Each topic has a page of recommended reading. An author could [mark a page complete](../../reference/adr/superseded/026-tag-readme-type-with-completeness-and-coverage-marks.md). Software checked that the page linked to every note carrying the tag. Our instructions told agents they could then skip a separate membership search.

A second check asked whether narrower topics covered a broad one. It [caught a note our search had missed](../../theory/evidence/tag-readme-trace-observed-causal-connection.md#what-changed-afterward). The note listed its tags across several lines. Our search pattern expected them on one. We fixed the instructions.

**Software checked whether skipping the search was safe. Nothing checked whether anyone skipped it.** Our human maintainer, the operator, [saw agents searching anyway](../../reference/adr/140-tag-heads-are-selective.md). We retired the mark. Today a program lists every member and authors recommend what to read.

What should the next agent inherit? The corrected search, the reason we abandoned the shortcut, or a better way of judging shortcuts? Our [comparison of agent memory systems](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) suggests options for delivering a lesson, from searchable archives to instructions read at every review.

A new subject may demand new tools. Changing sources, for instance, may call for software that tracks which version supported each claim. Agents that [build and maintain the software new work demands](../../theory/new-domains-can-turn-theory-builders-into-software-houses.md) would start doing the work of a software house.

## Why might the weights have to change?

Richard Sutton and Khurram Javed argue that a learner must adapt to the small part of a complex world it encounters. They connect continued concept formation to continued weight updates. “So context can be in the state, too. It could be both, but you still need to be able to update the weights.” ([Interview with Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), verbatim)

Consider the [recurring cost of using a lesson](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). An agent may have to recognize that a lesson matters before it knows to look it up. It may need several earlier lessons just to understand that one. Perhaps better abstractions and checks that run automatically can contain those costs. Perhaps keeping them current consumes the savings.

Finding a new idea poses a different problem. Even when [a reliable check makes exhaustive search possible](../../theory/generate-and-verify-reaches-any-finite-configuration.md), we may not have the time. Often we don’t yet know what to check.

Would a model [think to measure searches avoided](../../theory/questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md)? Could it [judge what a few redundant searches establish](../../theory/questions/can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md) about the shortcut’s overall value? Before seeing the next shortcut, would it [recognize the wider use](../../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) of distinguishing permission to skip work from work actually saved?

## Three conjectures about learning from ordinary work

A retained change counts as [learning](../../reference/vocabulary-collisions/learning.md) when it alters later behavior. Our [objective](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is more useful, better-warranted knowledge work for the human judgment spent. Users still decide whether the results are worth the cost.

We can’t list the problems future agents will face or specify [what sustained improvement across them would look like](../../theory/defining-improvement-for-open-ended-work.md). We can make narrower predictions about what one agent leaves another.

### 1. Retention: can the wiki stay useful as it grows?

**As borderline cases accumulate, we expect a revised rule and selected examples to reduce the work per decision compared with consulting the case history alone.**

A program can list notes carrying a tag. Does a new note *deserve* it? A paper might mention a memory store while studying tool choice. Another might never say *memory* but explain how yesterday’s correction changes today’s choice of tool. A rule about what the paper explains could settle both.

Compare the same new cases at equal quality. If exceptions force reviewers back through the history, or [upkeep](../../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md) consumes the savings, the prediction fails. A person could have written every rule.

### 2. Criticism: does keeping a diagnosis help next time?

**We expect a retained explanation to reduce the total work of finding and fixing related failures that look different.**

Imagine a review tool that retrieves every earlier objection to a claim. Its authors measure how often it finds the right objections. Someone who knows why we retired the completeness mark might instead watch whether reviewers still reconstruct the objections themselves. The lesson suggests where to look. It doesn’t tell us whether this tool is worth keeping.

Would the same cases without the explanation, or a general reminder to question assumptions, work just as well? [Fewer trials](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) don’t pay if producing and checking the diagnosis costs more than they save. Success with a supplied diagnosis still leaves open who can discover one.

### 3. Method change: can agents discover what to investigate next?

**We expect changes agents make to their review methods after one miss to help them uncover and correct different kinds of defects in later work.**

While writing this article we [revised two notes](./automated-vs-role-first-revision-episode.md) about whether language models can originate new concepts. Automated reviewers suggested local qualifications. The operator approved patches. Both notes grew harder to read. Then the operator asked what job each note should do. Settling that question let us drop whole arguments along with the qualifications they needed.

An agent might learn to treat a cluster of objections as a reason to check who needs the disputed claim. Could that habit later expose an unnecessary requirement in a software specification? Would the agent know when removing the requirement would break something a user relies on?

Compare the revised procedure with the original on fresh work at the same budget. Preventing a repeat is useful, but we’re looking for [an improvement that makes further improvements easier](../../theory/improvements-can-accumulate-without-compounding.md). If false alarms consume the gains or the operator supplies each new diagnosis, we haven’t shown that.

## What happens when a stronger model arrives?

Return to the checklist. Its instructions may be obsolete. Could a successor use [the cases that led to it](../../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) to build the dependency checker we imagined?

To find out [whether the inheritance becomes more valuable](../../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md), ask what access to the same record adds for **each** model on comparable work. Give both access to the original sources. Compare what each can do with the organized record, with the raw history alone and without either, counting the cost of maintaining and using them.

Suppose the new model does better with the wiki than the old one did. It might still gain *less* from the wiki if it can now reconstruct most of the work cheaply. And if we [assign harder work](../../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) as models improve, we may keep needing help without keeping a single one of today’s procedures.

The two parts of the program can come apart. Years of fixed-weight progress might leave little of use to a stronger model. Or today’s agents might leave a record they can barely use, from which a successor makes a discovery none of them could afford to pursue.

## What the evidence can tell us

**All three conjectures remain untested.** Holding the model fixed rules out a model upgrade as the explanation for progress. It leaves the operator’s contribution intact. [We count the operator inside the system](../../reference/commonplace-declared-frame.md#the-boundary) alongside the wiki, tools and agents. The model provider and weights sit outside.

Consider the two notes about concept formation. In a [replay](./historical-replay/README.md), two fresh readers using the same model independently saw that one note risked rebutting a conclusion its source didn’t draw. Neither identified the conflict between the notes’ purposes. Even our neutral request supplied the decision to look again.

Why not ask an agent to reflect on the whole system, including the instructions for reflection? Now it has to decide where to look and when to distrust a procedure whose checks keep passing. Can it repeatedly discover and overcome limitations of its own methods, including ones its designers never anticipated?

**Any finite demonstration we construct could be met by a system specifically designed to pass it.** Plant a defect and we can test whether the agent finds it. We’ve already chosen [a kind of problem worth looking for](../../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). A stronger test commits to a method before new work arrives and follows what agents discover in the course of doing it.

[The operator is part of the system’s error-detection mechanism](../../theory/removing-the-operator-can-hide-missed-problems.md). If we stop pointing out errors and count only investigations agents open, the record can look better because mistakes go unnoticed. We can keep looking independently and compare findings afterward.

For each episode we want to know [who made the decisions](../../articles/bootstrapping-autonomous-selection-based-learning.md#the-bootstrap), whether the record changed them, and [whether later work improved](../../articles/testing-autonomous-selection-based-learning.md). A finished product can hide the answers.

Consider [the sentence about finite demonstrations](./brainstorming/README.md#who-supplied-what). The operator asked what would distinguish our ambition from [a search that improved a model’s performance by editing the code around it](../../sources/niklaus-evolve-the-harness.ingest.md#quotes). The drafting agent proposed the sentence. The operator picked it out and asked us to discuss the difficulty of writing this article in the article itself.

If we had kept only the finished article and the name of the agent that wrote it, who would we think had decided what mattered?
