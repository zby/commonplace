# What can an agent learn by changing its wiki?

> **Working draft for discussion.** Everything here is provisional, including our choice of the wiki and the three conjectures. We invite [comments and counterexamples](https://github.com/zby/commonplace/discussions).

[Commonplace](../../index.md) is a wiki maintained by people and agents. We tag notes by topic. Each tag has a page of recommended reading. If you need *every* note carrying the tag, can you stop at that page?

For a time, authors could [mark a page complete](../../reference/adr/superseded/026-tag-readme-type-with-completeness-and-coverage-marks.md). Software checked that the page linked to every member, so agents could skip the search. For large topics, a separate check verified that a set of narrower tags covered all the notes.

That second check [turned up a note our search had missed](../../theory/evidence/tag-readme-trace-observed-causal-connection.md#what-changed-afterward). The note listed its tags across several lines. The search pattern expected them on one. We corrected the instructions.

But did the completeness mark save anyone a search? The person maintaining the wiki, whom we call the operator, saw agents checking membership anyway. Maintaining all those links took work. We eventually [retired the shortcut](../../reference/adr/140-tag-heads-are-selective.md). Today a program lists every note carrying the tag, leaving authors free to recommend the most useful ones.

**Could an agent have noticed that readers were doing the work the shortcut was meant to save?**

## Why study a wiki?

In science and technology, people inherit a record of earlier work. They use it to solve new problems and revise it as they go. They also learn how to organize that record, challenge its claims and put it to use.

A wiki lets us study that process on a small scale. **The record includes the methods for maintaining the record.** An agent can correct a note, revise the instructions for reviewing notes or change the program that checks them. We can then follow a change into the next review to see how agents use it.

[Commonplace investigates open-ended learning in localized forms](../../reference/commonplace-declared-frame.md#research-focus). The old shortcut illustrates [both forms](../../theory/definitions/representational-form.md#applying-the-labels). An agent interpreted a natural-language instruction about when to stop searching. A validator applied a formal-symbolic rule to reject a false claim of completeness. We could point to each rule and edit it. That alone told us little about how the two worked together.

A stated rule can help answer [questions its authors never anticipated](../../theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md). Imagine importing a thousand notes. Which topic pages would we have to edit? Under the old rule we could set aside every page that made no coverage claim. Counting the links still needed would take a separate calculation.

A team can use Commonplace as a reference wiki and leave its methods alone. During [bootstrapping](../../articles/bootstrapping-autonomous-selection-based-learning.md), we use Commonplace to develop Commonplace. Agents powered by large language models (LLMs) work with the operator in a [proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md). Together they propose changes, criticize them and decide which to keep. Today’s change can affect how they judge tomorrow’s proposal.

We call it [learning](../../reference/vocabulary-collisions/learning.md) when a retained change alters later behavior. Improvement is a separate question. Our [objective](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is more useful, better supported knowledge work for the human judgment spent.

## How much must the participants themselves learn?

When the work improves, how much credit goes to the record and how much to the people who learned to use it? Consider what happens when the people change.

In [Peter Naur’s account of a compiler handover](../../sources/programming-as-theory-building.ingest.md#quotes), a second team had annotated code, design discussions and access to advice. Yet the original team judged that several proposed extensions damaged the design by ignoring facilities already described in the documentation. The successors needed to recognize when a new request was an instance of a problem the compiler already solved.

Naur argued that this understanding was bound to people. The [handover](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md) shows how a particular attempt to convey it failed. Even if nobody can spell out every criterion for recognizing a useful resemblance, [could a model exercise that judgment](../../theory/naur-equates-machine-execution-with-formulated-criteria.md) when given the relevant history?

In our wiki, the written rule told agents when they could skip a search. The [operator](../../reference/commonplace-declared-frame.md#the-boundary) recognized that their choice to search anyway mattered. Today that person is part of the system and keeps learning too.

**Can agents with fixed model weights take over the decisions about what to change and sustain improvement when they turn to other work?**

We can judge a particular change against [the work we expect it to serve](../../theory/defining-improvement-for-open-ended-work.md). The larger question includes discovering new problems and revising the standards by which we recognize success. We cannot yet specify the future work or what would count as sustained progress across it. This question directs the research. We have no test that settles it.

## Why might the weights have to change?

Richard Sutton and Khurram Javed argue that a learner must adapt to the small part of a complex world it encounters. They connect continued concept formation to continued weight updates. “So context can be in the state, too. It could be both, but you still need to be able to update the weights.” ([Interview with Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), verbatim)

Suppose an agent has already discovered a useful distinction. Even then, a change in weights could help in two ways.

It could influence what the agent notices before it decides to search. Would an agent investigating slow reviews think to look for a promise made to readers? Loading that promise on every review removes the need to look it up, at a [cost in context](../../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md).

A model that has internalized a concept may also use it without rereading its definition. When each new idea depends on several earlier ones, an agent that needs all their definitions and examples may [miss relevant information even when it all fits](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md).

A concise abstraction might replace a dozen examples. Where we can express a rule precisely, [a check can run on every relevant change](../../theory/oracle-accumulation-improves-the-selection-environment.md) without the agent reading the rule. Both help with the cost of using a concept. **How does the system form the concept in the first place?** Even perfect recall of the old instructions would leave it to someone to discover that recommending good reading and listing every member are different jobs.

## Three conjectures about learning from ordinary work

### 1. Retention — can the wiki stay useful as it grows?

Can the cost of applying knowledge grow much more slowly than the amount we retain? Adding a thousand unrelated notes makes that easy. The harder case comes when more of what we learn bears on the same decision.

Imagine that each new source of notes introduces another way to write tags. A reader could consult a growing list of exceptions. Or we could [encode the rules in a parser](../../theory/definitions/codification.md) and let readers ask whether a given note belongs to a topic.

**We expect that finding better abstractions and automating repeated judgments can keep the work per decision from growing in step with the number of cases it must handle.** Count the cost of running checks and investigating failures, plus the work of [keeping the rules current](../../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md), spread over their uses.

For comparable requests, do readers still get correct answers? How much must they read and how often must a maintainer intervene? If each new case still demands as much extra work as a separate exception, or if upkeep consumes the savings, the conjecture loses support in that setting.

### 2. Criticism — does stating a reason save work?

“The search missed a note” leaves many repairs open. “The pattern assumes all tags fit on one line” directs attention to an assumption and suggests other cases to check. Even a correct diagnosis can narrow the inquiry too far. Perfecting the search pattern would never tell us whether readers used the shortcut.

**We expect an agent to find reliable repairs at lower total cost when it records which assumption it suspects and why.** The comparison is with searching through variants using the same records, tools and checks, but selecting by results alone. An agent working from the raw records might infer the same cause on its own.

At comparable quality on later work, count diagnosis, false leads, trials, verification and regressions. If producing the diagnosis costs as much as the work it saves, the advantage disappears. [Two questions remain](../../articles/what-does-a-learning-system-gain-by-retaining-a-theory.md). Can the agent produce a useful diagnosis without a person supplying it? Does naming one premise help more than criticizing the procedure as a whole?

### 3. Transfer — who decides what to change?

In the [original decision about completeness](../../theory/evidence/tag-readme-trace-as-self-improving-loop.md), a maintainer saw the problem. An agent drew on an earlier argument about incomplete indexes and helped formulate the change. The maintainer judged whether the design was worth adopting. Software then checked the promise.

**We expect agents to take over successive kinds of decisions, including ones for which the operator has yet to establish a routine.** The wiki could preserve knowledge and help repair mistakes while still depending on a person to spot every new kind of problem.

Consider the next shortcut we build. An agent could check whether readers actually use it, identify the upkeep it requires and propose a simpler way to preserve exact lookup. Users still decide whether the savings are worth the cost to them.

In the [removal test](../../articles/bootstrapping-autonomous-selection-based-learning.md#the-bootstrap), the operator withholds one kind of decision. Suppose it is deciding what evidence to collect. The agent would have to discover which comparison matters, and the resulting update would have to pass its checks and take effect. Following a comparison scripted by the operator would demonstrate only that a routine had been automated. [Whether the update helped later readers](../../articles/testing-autonomous-selection-based-learning.md) requires separate evidence.

We can record which decisions move and which return to the operator. If repeated opportunities yield no further transfers, or only settled routines move, the prediction loses support. The hardest case is recognizing when the standard of success itself needs revision. Our validator checked coverage. The operator questioned whether coverage was enough.

An agent might have had the skill all along. To credit learning, we need to trace a change from one decision to the next. Did experience with the tag pages change how the agent chooses between writing guidance for readers and encoding a promise in an automated check?

## What the evidence can tell us

We [map agent memory systems](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) to find alternative ways to solve the problems above. Who decides which lessons reach the next task? When a rule changes, which readers get the correction? The map draws on 243 analyses. It identifies designs and helps explain how a lesson can go unused. It cannot tell us which design saves the most work.

Ordinary work gives us a record of what changed. The tag history shows a check catching an omission. In [a revision of the research program](../../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md), a model used project notes to develop alternatives and the operator rejected several formulations. Later work built on the revision. Without a full transcript we cannot isolate which notes influenced the choices.

To assess retention we need to follow recurring tasks as the relevant knowledge grows. For criticism we need comparable repairs with and without a recorded diagnosis, including the failed attempts. For transfer we need a history of who made each decision and what happened later. We have yet to establish how far our records support those comparisons or how long to follow them. **All three conjectures remain untested.**

For the design alternatives, start with [how memory reaches a decision](../../agentic-systems/topics/memory.md). For the harder question of who directs the work, see [what still depends on the operator](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).

The completeness check could tell us that a page listed every note. Who would think to ask whether anyone saved a search?
