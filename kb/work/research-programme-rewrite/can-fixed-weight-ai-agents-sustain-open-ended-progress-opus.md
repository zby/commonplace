---
description: "Commonplace's research program, told through scientists who forget each day's work: what a shared record and tools could let fixed-weight agents achieve, three untested bets, the case for weight updates, and stronger models."
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/reference/commonplace-declared-frame.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md
  - kb/theory/shorter-learning-loops-can-accelerate-discovery.md
  - kb/theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md
  - kb/theory/the-practical-scheduler-is-the-host-language.md
  - kb/theory/definitions/reflective-system.md
  - kb/theory/reflection-buys-addressability.md
  - kb/theory/reflection-makes-retained-lessons-second-order.md
  - kb/theory/improvements-can-accumulate-without-compounding.md
  - kb/theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md
  - kb/theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md
  - kb/theory/discriminating-examples-may-outlast-principles-across-upgrades.md
  - kb/theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md
  - kb/theory/questions/will-stronger-models-dissolve-off-weights-improvements.md
  - kb/notes/what-does-a-learning-system-gain-by-retaining-a-theory.md
  - kb/notes/what-would-count-as-a-better-improver.md
  - kb/notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md
  - kb/reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md
---

# Can fixed-weight AI agents sustain open-ended progress?

> **Working draft for discussion.** Everything may change. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Imagine a scientific community in which every scientist wakes up each morning with exactly the knowledge and abilities they had on the day they graduated.

Everything else survives. The laboratories, instruments, books, computer programs, experimental results and correspondence. The scientists can even leave instructions for their future selves.

How far could science progress under these conditions?

Until recently this would have been a rather impractical thought experiment. Today we can build something remarkably close to it. A language model with fixed weights starts every session with the same abilities. What it learned in the last session is gone unless something outside the model kept it.

## Why overcoming amnesia becomes a primary research program

Suppose each morning’s scientist reads the whole record from the beginning. On day two, yesterday’s notes take an hour. After a month, the morning goes to reconstructing why the lab abandoned three lines of experiment and kept a fourth. After a year, catching up takes the whole day, and nothing new gets done.

So the scientists need a way to build on work they have no time to reconstruct. Here is a small example of how that can happen. Three of them, on three mornings, build [an editor for a graph of prerequisites](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) that must never contain a cycle.

1. The first writes a query that tells whether one item can be reached from another.
2. The second proves that adding a link from A to B creates a cycle exactly when B already reaches A. They package an operation that adds a link if the graph stays free of cycles and refuses it otherwise.
3. The third wants to add many links at once. They apply the operation to each link on a private copy and publish the copy only if every addition succeeds.

The third scientist relies on the second’s guarantee. They need neither the proof nor any idea of how the query works. The second day’s work has become a starting point for the third’s.

Skipping the earlier work leaves two costs. The scientist must still **understand** the guarantee and the conditions under which it holds. They must also have **grounds to trust** it. Suppose someone has since replaced the query with a faster version that nobody checked. If the third scientist has to reopen the first two days’ work to find out whether the guarantee still holds, the guarantee may have saved them little.

Can the community keep producing such starting points, and keep them trustworthy, while the work they rest on grows? For these scientists, that is a research problem in its own right. They have to study how to pass on discoveries as well as how to make them.

## Replacing a lifetime with a day

Human scientists face the same constraint on a slower clock. Each generation starts without prior knowledge and has one lifetime to reach the frontier and extend it. Some inventions, such as algebraic notation and calculus, made earlier achievements cheaper to use. But human science has also coped by [dividing the prerequisites](../../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md) among narrower specialists and larger teams. Dividing the work, whether among people or among agent calls, limits what each one must learn. It does not reduce what the whole job requires, and it adds the cost of coordination.

It is hard to tell from human history how much of the progress came from the record. While the books and tools improved, scientists were also gaining decades of personal experience. Agents with fixed weights separate the two. If we also hold human help steady, we can observe how far a shared record and tools carry progress on their own.

That is our way into a more general question: **how can a community of bounded intellectual workers sustain open-ended intellectual progress?**

## Why keep the weights fixed?

One of the first things our scientists might try to invent is a cure for amnesia. Why study what they can do without one?

Our immediate reason is practical. We can run experiments with a hosted model whose weights we cannot change, and we lack the computing resources to train a comparable model ourselves. But there is another reason, which would remain if we had the hardware: how quickly the scientists can act on what they find out.

Suppose a laboratory gets inconsistent measurements. The scientists revise the calibration procedure and try it that morning. The discrepancy persists, but now they notice that it follows the order in which they test the samples. They spend the afternoon reversing the order. Running more copies of the morning’s experiment in parallel would not have tested an idea they only got from seeing its results.

An agent can try a revised instruction on the next task. If changing its behavior through training takes days, the agent might get through several rounds of conjecture and criticism in the meantime. That is how [a shorter learning loop could accelerate discovery](../../theory/shorter-learning-loops-can-accelerate-discovery.md). The advantage disappears if training is fast or if the effects of an instruction are slow to check. The two can also be combined: a lesson first tried as an instruction can later be trained into a model.

## Commonplace: a laboratory for the fixed-weight predicament

Learning outside the weights already works on at least one hard benchmark. [Joel Niklaus](../../sources/niklaus-evolve-the-harness.ingest.md#quotes) left a model’s weights alone and let an automated loop rewrite the code around it. A language model read the history of earlier runs, formed a hypothesis and added one new mechanism at a time. On held-out legal tasks, the share of criteria passed rose from 63.4% to 80.1%, and the share of tasks completed in full rose from 0% to 5.0%. The gains depended on the model. One version from partway through the run, moved unchanged to other models, added 14.4 points to the share of criteria passed for a model from the same family but only 0.4 for one from another family.

The loop did not improve itself unaided. [The repository’s history](../../theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md) shows a second loop around the first, run by a person with a coding assistant. The inner loop was forbidden to change how it searched, validated or scored its candidates. When it kept rediscovering discarded ideas, the outer loop changed how past runs were summarized. When a change to the scoring formula let a worse candidate win, the outer loop repaired the comparison.

[Commonplace](../../index.md) asks what happens when that outer loop becomes part of the system that is being improved. Its rules, checks and explanations are written in [natural language and code](../../theory/definitions/representational-form.md#applying-the-labels), so people and agents can inspect, criticize and edit them without retraining a model. The system we study includes the people. It consists of the repository, its tools and checks, the agents that use them and [the human operator](../../reference/commonplace-declared-frame.md#the-boundary). The language model’s weights stay outside, as a fixed dependency.

We say the system has [learned](../../reference/vocabulary-collisions/learning.md) when a change it keeps alters what it does later. Whether that is an improvement depends on [our objective](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count): more useful and better-warranted knowledge work for the human judgment spent.

Our first implementation is a wiki about building agentic systems, together with the instructions and software checks that govern it. We use Commonplace to develop Commonplace. Other teams can use the wiki as a reference without changing it, and other domains may need agents that [build and maintain software](../../theory/new-domains-can-turn-theory-builders-into-software-houses.md) rather than a wiki.

One episode shows what revising such a system involves. Authors could once [mark a topic page as complete](../../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md) if its links led to every note on the topic. A program verified the mark, so that agents could skip a full search. Nothing verified that they did skip it. In the operator’s experience [they searched anyway](../../reference/adr/140-tag-heads-are-selective.md), so authors were maintaining complete lists for little benefit. We retired the mark. Agents who need every note can still get the list from a program, and authors now write selective reading guides. The check had worked as designed. The mistake was to assume that passing it would reliably save a search.

## Three bets about what a shared record and tools can buy

Perhaps none of this is needed. A capable model given the raw history and the working code might do as well. We are betting that adding explanations and checked abstractions will help later agents solve *different* problems and improve their own methods, at a lower total cost. The bet has three parts.

### 1. Can knowledge accumulate faster than the cost of finding, using and maintaining it grows?

Deciding whether a note belongs under a topic takes judgment. An agent could read a hundred earlier decisions and work out where the line was drawn. A short rule with two borderline examples might let it decide as well after reading a paragraph.

The saving is not free. Showing the two examples in every review costs something even when neither applies, one of the costs we study in [our research on agent memory](../../agentic-systems/topics/memory.md). Someone must [keep the rule up to date](../../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md), handle its exceptions and deal with false alarms. A faulty check that stays silent [can do more harm than no check](../../notes/what-would-count-as-a-better-improver.md), because it reassures people that nothing is wrong. To test this bet, we would compare what it costs to reach equally good decisions from the inherited rules and from the raw history. All of the costs above count. We would then repeat the comparison as the number of cases and rules grows.

### 2. Can retained explanations guide diagnosis and adaptation across different problems?

Suppose an agent [skips build tests](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) when only documentation has changed. An edit to the README breaks the build, because the packaging step reads that file. The agent could keep only a fix: check whether an edited file is on the build’s list of inputs. Or it could also keep the explanation: any file the build reads behaves like code, and the list names every file the build reads.

Later a documentation snippet that is not on the list breaks the build. An agent with only the fix can investigate and may find the same cause. An agent with the explanation starts with a stated premise to check: perhaps the list is incomplete. Whether that head start is worth its upkeep is what we would test. If the build turns out to reach the snippet through another file, correcting that one premise also changes what the agent expects of every other snippet included in the same way.

We conjecture that when part of a situation changes and the underlying relationship survives, [revising a stated explanation takes fewer new observations](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md), on average, than working the rule out again from raw records. The risk grows with the benefit. A broad explanation that is wrong misleads just as widely.

Our own records contain an explanation that was later cited in decisions about different problems. In May 2026 a note argued that [ordinary program code can coordinate agents](../../theory/the-practical-scheduler-is-the-host-language.md), and that a separate store of the run’s state is needed only when the run must outlive its process or outgrow its memory. Within six months, two decisions about different subsystems cited it. One concerned [how analysis agents are launched](../../reference/adr/119-analysis-workers-launch-through-workjig.md). The other [replaced a review database](../../reference/adr/127-review-runs-as-workflows-over-result-files.md) with programs and plain files. People took part in both decisions, and a citation does not show that the note [actually guided them](../../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md). To test that, we would withhold the explanation from some agents and compare what they do and what it costs.

### 3. Can reflective inquiry into the community’s own methods compound?

The scientists can also study how they work. A system is [reflective](../../theory/definitions/reflective-system.md) when it works from a description of how it operates, and a change in either the description or the operation can change the other. Commonplace’s instructions, checks and decision records are such a description. When we revised the rule for topic pages, we changed what the validator accepts and what later authors write. Training can also correct a system’s behavior. A written rule has the advantage that a later session can [single it out](../../theory/reflection-buys-addressability.md) and [reject, rewrite or limit it](../../theory/reflection-makes-retained-lessons-second-order.md) directly.

A better method of searching, criticizing or testing can help with the next improvement as well as the current task. That is why we expect [investment in our own methods](../../theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md) to compound. It may not. Improvements can [accumulate without making the next one any easier](../../theory/improvements-can-accumulate-without-compounding.md).

The evidence has to come from [later improvement work](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md), not from the test that accepted the earlier change. First trace whether the later work used the change. Then repeat that work without the change, to see how much it contributed. Finally, repeat the work with the old methods plus a one-line hint about where to look. If the hint does as well, the new method added little beyond the hint. The cost of building and maintaining the change counts against it.

## What experience in the weights might do that the library cannot

The strongest objection comes from the thought experiment itself. Perhaps becoming an experienced scientist does something that no library can replace at a reasonable cost.

Peter Naur described [a compiler handed over to a new team](../../sources/programming-as-theory-building.ingest.md#quotes). The team was motivated. It had the annotated code, extensive design documents and personal advice from the authors. Yet several of its proposed extensions ignored facilities that the compiler already had and its documentation discussed at length. The authors saw this at once. In Naur’s view, the new team lacked their insight into the design, which the text had failed to convey.

More documentation of the same kind would probably not have helped. But the case [tested only one way of keeping and using a record](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md). It did not test searchable links from each decision to its reasons, or a tool that brings up the relevant passage when someone proposes a change. How much of the gap such tools can close is an empirical question.

[Richard Sutton and Khurram Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes) argue that a system must keep updating its weights if it is to keep forming new concepts. There is also [a cost argument](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) that applies after a concept has been formed. An experienced scientist recognizes a familiar problem without looking anything up. A scientist with a library pays twice on each use:

- **To recognize the problem and fetch the lesson.** Someone or something must notice that a lesson applies, find it and deliver it.
- **To apply it.** The lesson takes up room in a limited context. When one lesson depends on several others, they can crowd the context or force the work to be split among calls.

If training absorbs a concept cleanly, both costs can disappear, though training and checking the model have costs of their own.

Our strategy is to turn routine checks into programs and keep explanations for cases that need judgment. A program can check every edit for broken links without anyone looking up the rule. An agent still needs the explanation to judge a bad argument whose links all work. Can this division keep the costs under control as the library grows? And even if every relevant lesson arrived for free, could a fixed-weight community come up with the next useful concept in time? The second question comes from Sutton and Javed’s objection, and lower costs do not answer it.

## When a stronger graduating class arrives

After years of this work, a new class arrives one morning that understands in an hour what took its predecessors a day. Was the earlier work wasted?

Some of it was made for weaker readers and is likely to lose its value: step-by-step checklists, general explanations, reminders of principles the new class applies without being told. We can check by withholding them on representative work. [What a note does for its reader](../../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md) decides whether it lasts. Two kinds of record have the best chance:

- **Decisions and history.** No general ability can derive what a project decided, which of several sound methods it chose, or what happened when it tried something.
- **Results of long searches.** [A telling example](../../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) can be hard to find and easy to check. A stronger reader can use it to test a better theory than the one it was collected for.

Even if the new class throws away the old files, it may need to write new ones. It finishes the old work in an hour, so it can be given harder work, until it reaches its own limits. [External structure keeps being useful](../../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) as long as the assigned work stretches the model and some function, such as checking results, remains cheaper, easier to inspect or easier to govern outside it. [Whether that will stay true](../../theory/questions/will-stronger-models-dissolve-off-weights-improvements.md) is open.

So there are two things to measure. What does the same inherited record add for each generation on comparable tasks, compared with the raw history or no record? And what do external checks and coordination add for each generation on the hardest work it is given? Progress with fixed weights does not settle either, because an upgrade changes the reader.

## Where we stand today

**All three bets remain untested.** Even if all three succeed, that would not show open-ended progress. For that, we would need to see a growing chain of discoveries, each depending on discoveries made by earlier sessions, as the third morning’s editor depended on the second’s guarantee.

We are still working out fair comparisons for the bets, and face two difficulties.

**A test can supply the discovery.** If we plant a fault and ask agents to find it, we learn whether they can [reach a target we chose](../../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). We do not learn whether they would have thought to look. [Producing a good question](../../notes/how-could-we-tell-if-language-models-lack-a-necessary-capacity.md) somewhere in a list of a thousand is also different from choosing it as the one worth an afternoon.

**People still ask some of the questions that matter most.** After approving local repairs to [two of our notes](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), the operator asked what the first note was for. The two notes had mixed separate questions, so each was being qualified to protect claims that belonged in the other. The operator’s question led us to separate them. Later we gave the earlier drafts to two fresh agent sessions and asked what they would change. Neither identified this problem. Two sessions cannot show that agents are unable to notice this. The episode does show why we track [which decisions have moved from people to agents](../../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) separately from [whether later work improves](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md). We also need [people watching independently](../../theory/removing-the-operator-can-hide-missed-problems.md), because a problem that no agent notices may leave no trace in the agents’ records.

## Where to go next

- **Why keep explanations?** [What does a learning system gain by retaining a theory?](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) follows the build failure through three tests.
- **How could agents take over?** [How can Commonplace bootstrap an autonomous improvement loop?](../../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) explains how decisions could move from people to agents, one kind at a time. [How can we test whether an agent improves its own methods?](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md) proposes a first experiment.
- **What would count as success?** [What would count as a better improver?](../../notes/what-would-count-as-a-better-improver.md) asks which later investigations a change made possible.
