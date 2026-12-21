---
description: "Commonplace’s research program asks what a shared record adds at fixed model weights and across upgrades. Three hypotheses concern retention, criticism and improving how agents investigate their own methods."
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/reference/commonplace-declared-frame.md
  - kb/theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md
  - kb/notes/what-would-count-as-a-better-improver.md
  - kb/notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md
  - kb/reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md
---

# What should one generation of AI agents leave for the next?

> **Working draft for discussion.** Everything may change. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Tomorrow’s language model might do in one pass what takes today’s agents a checklist and several rounds of review. You can retire the checklist. Should you also throw away the history of how you arrived at it?

One entry describes an edit that looked harmless until it broke an argument in another document. Given a dozen such cases, could the new model build a tool that warns authors *before* they break the next argument?

**How can we organize what agents leave behind so that each new generation can accomplish more than it could without that inheritance?**

That’s the question behind [Commonplace](../index.md). We’re making a further bet: **even if models stopped improving tomorrow, today’s agents could keep extending what they can do by changing the knowledge, methods and tools they pass on.**

## What must the participants themselves learn?

Scientists inherit results, instruments and methods for testing claims. They also keep learning. Science shows what a growing record and changing participants can accomplish together. How much progress depends on changes in the participants themselves?

In [Peter Naur’s account of a compiler handover](../sources/programming-as-theory-building.ingest.md#quotes), the successors had annotated code, design discussions and access to advice. Yet the original authors judged that proposed extensions ignored facilities already described in the documentation. [What seemed not to have carried over](../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md) was the ability to recognize a new request as an instance of a problem the compiler already solved.

Even if you doubt our bet, holding the model weights fixed lets us ask what changing the shared record and tools contributes. It rules out a model upgrade as the explanation for progress.

## Our first attempt is a wiki

[Commonplace investigates open-ended learning in localized forms](../reference/commonplace-declared-frame.md#research-focus). By [localized forms](../theory/definitions/representational-form.md#applying-the-labels) we mean natural language and formal symbols. We can edit an explanation or a program without retraining a model. But as the opening example suggests, being able to edit a claim doesn’t mean we can [trace what depends on it](../theory/definitions/system-decomposition.md).

We’re using Commonplace to develop Commonplace. Our first attempt is a wiki that people and agents maintain together. The wiki includes the instructions for maintaining it. Other teams can use the wiki as a reference without asking agents to improve it. Other subjects may require agents to [build and maintain new software](../theory/new-domains-can-turn-theory-builders-into-software-houses.md).

We once let authors [mark a topic page complete](../reference/adr/superseded/026-tag-readme-type-with-completeness-and-coverage-marks.md). Software checked that the page linked to every note carrying the topic’s tag. Agents could then skip a separate search.

**Nothing checked whether anyone skipped it.** Our human maintainer, the operator, [saw agents searching anyway](../reference/adr/140-tag-heads-are-selective.md). We retired the mark. Today a program lists every member and authors recommend what to read.

[We count the operator, agents, wiki and tools as one system](../reference/commonplace-declared-frame.md#the-boundary). The model provider and weights sit outside. This system is [reflective](../theory/definitions/reflective-system.md) about search: what happens during searches can change the instructions that guide later searches.

Could an agent have questioned the shortcut before seeing a single redundant search? The check would pass even if every reader repeated the search. That’s a reason to investigate, not yet a reason to retire the shortcut.

## Why might the weights have to change?

[Richard Sutton and Khurram Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) argue that continued concept formation requires weight updates. Even after a concept exists, there’s the [recurring cost of using a lesson](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). Training might let a model recognize a familiar problem without looking anything up. An agent searching a wiki may need to recognize the problem before it knows what to retrieve.

Our hope is to separate what must happen every time from what needs occasional reconsideration. A program can check every edit for broken links. An explanation of why the links matter might help an agent recognize a broken argument even when every link works.

But who would [think to measure searches avoided](../theory/questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md), [judge the evidence](../theory/questions/can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md) and [recognize a wider use](../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) for the distinction between work we could skip and work we actually saved?

## Three hypotheses about learning from ordinary work

We don’t know whether science and technology can keep yielding useful advances indefinitely. We can investigate particular limits of our method. Could agents discover for themselves what the operator noticed about the shortcut? One success could show that [a person didn’t have to choose that investigation](../notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md). It wouldn’t tell us whether the wiki helped.

To find out what helps, ask what successors lose if we leave them less. A retained change counts as [learning](../reference/vocabulary-collisions/learning.md) when it alters later behavior. Our [objective](../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is more useful, better-warranted knowledge work for the human judgment spent.

### 1. Retention: can the wiki stay useful as it grows?

**As cases accumulate, we expect agents to make decisions more cheaply with inherited rules, examples and checks than by reconstructing the rules from the history.**

A validator can reject unregistered tags. That decision is easy to [codify](../theory/definitions/codification.md). Does a note *deserve* a particular tag? Two borderline examples might spare a reviewer a hundred earlier decisions. But [delivering the examples](../agentic-systems/comparisons/memory/agent-memory-landscape.md) with every review costs something even when neither applies.

Compare decisions of equal quality. Do the savings survive [upkeep](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md) and exceptions? Saving model calls by demanding more human judgment counts against the hypothesis. Even a clear saving could come from a rule a person supplied.

### 2. Criticism: does keeping a diagnosis help next time?

**We expect inherited explanations to help agents discover problems their predecessors didn’t anticipate.**

Imagine a tool that retrieves earlier objections to a claim. Its authors measure how often it finds the right objections. An agent reminded of the completeness mark might ask whether reviewers still reconstruct the objections themselves. Suppose it discovers that the tool delivers them only *after* reviewers have written their assessments.

Would the cases alone or a reminder to question assumptions work as well, counting the cost of writing the explanation? [Citing it doesn’t show it guided the repair](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md). Count false alarms too. A validator can block invalid submissions even if nobody reads its reports.

But why would anyone investigating a review tool look up the history of a topic page? We could add a question to the review instructions: *What work does this tool actually save its users?* Now we’ve supplied the connection. Could agents learn from missed connections which questions to put to their successors, and when?

### 3. Method change: can agents discover what to investigate next?

**We expect agents to devise ways of investigating their own methods that help successors discover and correct further faults in those methods.**

A question in the instructions can prompt an investigation. So can a tool that draws attention to a pattern. Imagine an agent notices authors undoing approved edits and builds a tool that flags reversals. Successors discover that review agents following a rule favoring brevity keep cutting necessary qualifications.

What might the tool miss? An agent answering a reader’s question struggles through three paragraphs of exceptions. The author had kept a reviewer’s shorter definition and added the paragraphs to make it work. **How often do authors work around bad edits instead of undoing them?**

If the agent asks that question, it has spotted a limitation of the investigation itself. [Did the tool help it notice](../notes/what-would-count-as-a-better-improver.md), or would the reader’s difficulty alone have prompted the inquiry? A silent report might even have reassured the agent that the rule was working.

We’d look for [one improvement making the next easier](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md). On comparable work, do successors find and correct more consequential faults than they would with the old procedure or a reminder to inspect reversals? Count false alarms and upkeep.

## What happens when a stronger model arrives?

Suppose the old checklist allows only local edits because earlier rewrites broke arguments elsewhere. A stronger model might use [the cases behind the checklist](../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) to build the dependency checker we imagined. Following the checklist could prevent it from ever trying a rewrite.

Ask [what the same record adds](../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md) for **each** model on comparable work. Give both the original sources. Compare the organized record, the raw history and neither. A stronger model might reconstruct the work so cheaply that maintaining the record no longer pays.

The two parts of the program can come apart. Years of fixed-weight progress might leave little of use to a stronger model. Or today’s agents might leave a record they can barely use, from which a successor makes a discovery none of them could afford to pursue.

## What the evidence can tell us

**All three hypotheses remain untested.** The operator still helps choose what matters.

While writing this article we [revised two notes about concept formation](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md). Review agents kept adding qualifications. The operator approved patches, then asked what job each note should do. Once we separated what was possible in principle from what agents could find in practice, we could drop whole arguments along with their qualifications.

In a [replay](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md#what-two-fresh-readers-noticed), two fresh agents using the same model independently questioned how one note treated its source. Neither proposed separating the competing tasks. Even our neutral request supplied the decision to look again.

**Any finite demonstration we construct could be met by a system specifically designed to pass it.** Plant a defect and we can test whether agents find it. We’ve already chosen [a kind of problem worth looking for](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). A stronger test commits to a method before new work arrives and follows what agents discover in ordinary work.

Generating a good question among a thousand is different from choosing it for your one afternoon of investigation. Which alternatives did the agents pass over? What came of the questions they pursued? [Independent observations by the operator](../theory/removing-the-operator-can-hide-missed-problems.md) could reveal opportunities the agents missed.

We track [which decisions move from people to agents](./bootstrapping-autonomous-selection-based-learning.md#the-bootstrap) separately from [whether later work improves](./testing-autonomous-selection-based-learning.md). If the operator still initiates every fruitful investigation, we may have improved how agents answer questions without improving how they choose them.

Even writing this article poses an attribution problem. The operator asked what distinguishes our ambition from [Joel Niklaus’s search for better code around a fixed model](../sources/niklaus-evolve-the-harness.ingest.md#quotes). Its [proposal-selection loop](../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) could change the code but not the rule for choosing between versions. Could agents discover faults in that rule too?

In answering the operator, the drafting agent proposed the sentence about finite demonstrations. The operator picked it out and asked us to discuss the difficulty of writing this article in the article itself.

If we had kept only the finished article and the name of the agent that wrote it, who would we think had decided what mattered?
