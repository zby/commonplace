---
description: "Commonplace’s research program: how fixed-weight agents might build on work they cannot reconstruct, test inherited explanations and improve how they choose what to investigate."
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/reference/commonplace-declared-frame.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md
  - kb/theory/shorter-learning-loops-can-accelerate-discovery.md
  - kb/theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md
  - kb/theory/improvements-can-accumulate-without-compounding.md
  - kb/theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md
  - kb/theory/discriminating-examples-may-outlast-principles-across-upgrades.md
  - kb/theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md
  - kb/reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md
---

# Can fixed-weight AI agents sustain open-ended progress?

> **Working draft for discussion.** Everything may change. We welcome [comments and counterexamples](https://github.com/zby/commonplace/discussions).

Imagine a scientific community in which every scientist wakes up each morning knowing exactly what they knew on graduation day. The instruments, books, programs and lab notebooks survive. The scientists can even leave instructions for themselves.

How far could science progress? If each scientist has to retrace every step from graduation to the latest result, eventually catching up takes the whole day.

A fresh AI agent session gives us a way to study this problem. We can keep the model’s weights fixed, start each session with an empty conversation and let successive agents change the records and tools they inherit. **Can they keep making discoveries even as the work they build on grows beyond what any one session can reconstruct?**

We don’t know. A successor can sometimes use a result without retracing the argument that established it. The harder question is whether the agents can keep finding such shortcuts, tell when they fail and decide what to investigate next.

## What the third scientist can skip

Suppose the scientists keep a list of which courses require which others. They want an editor that prevents circular requirements. Start with a list free of cycles and assume one editor at a time.

On the first morning, a scientist writes a program that follows the links to find out whether one course requires another, directly or indirectly.

On the second morning, a scientist uses that program to check a proposed addition. Can we make B a prerequisite for A? For distinct courses, the only way this could create a cycle is if B already requires A. The scientist also rules out a course requiring itself. The editor now offers a precise guarantee: **it adds a link exactly when the result would be free of cycles. Otherwise it leaves the list alone.**

On the third morning, a scientist wants to accept or reject a whole batch of additions. Suppose A and B have no prerequisites. The batch says A requires B and B requires A. Each link passes if checked against the original list, yet together they form a cycle.

The scientist makes a private copy of the list, asks the editor to add one link at a time and publishes the copy only if every addition succeeds. The editor’s guarantee makes every published list safe.

Will the editor accept every safe batch? Imagine the final list with all the proposed links. Every link on the copy belongs to that final list, and so does the next proposed link. If the final list has no cycle, no subset of its links can form one. So the editor will accept every addition.

The third scientist needed the [exact guarantee](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md). An editor that rejected every request would also prevent cycles. But the scientist could prove the batch procedure correct without knowing how the editor follows links or why the second scientist’s test works.

There’s still a question about the actual software. Suppose a trusted service verified the editor. The third scientist could check that the installed version matches the verified one and that the conditions of use still hold. If someone has since replaced the search with a table of results, the scientist may have to check that each edit updates the table. **Checking what to trust can take the whole day even when the new argument takes a minute.**

Human scientists have a lifetime instead of a day. They can also [divide the work among specialists](../../theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md). We can do the same with more agent sessions. When we measure how much work a shortcut saves, we need to count the work other participants took on and the cost of coordinating them.

## Who questions the test?

Agents can improve performance on a fixed test without changing the model’s weights. In [Joel Niklaus’s experiment](../../sources/niklaus-evolve-the-harness.ingest.md#quotes), a language model read past runs and proposed changes to the code around a frozen model. A program tested the proposals on a fixed set of development tasks and decided which to keep. On separate legal tasks that the program never saw, the share of individual criteria met rose from 63.4% to 80.1%. The share of whole tasks solved rose from zero to 5%.

During development the program once accepted a change that did worse on both measures and used more tokens. The developers had changed how heavily token cost counted. The program compared the new score with a score saved under the old formula.

[The project history](../../theory/evidence/niklauss-harness-loop-relied-on-an-outer-human-reflective-loop.md) shows who could fix that comparison. People working with a coding assistant revised the scoring procedure. The automated search could change the code being scored, but its own rules for choosing changes were out of bounds.

At [Commonplace](../../index.md) we ask whether agents can revise the rules they use to decide which changes to keep. Our first application is a wiki about building knowledge systems for agents. Other teams can use it as a reference. We also use it to develop the wiki itself, including the instructions authors follow and the checks that accept or reject their work.

We study two ways of passing on a discovery: [stating a claim or instruction for a reader to interpret, and writing a rule a program applies mechanically](../../theory/definitions/representational-form.md#applying-the-labels). Both let a successor point to a particular rule and revise it. Finding the rule can be much easier than working out all the consequences of changing it.

A retained change that alters later behavior counts as learning. We judge [improvement](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) by how useful and well supported the work is for the human judgment spent. Our [system](../../reference/commonplace-declared-frame.md#the-boundary) includes the human operator alongside the agents, repository and tools. The hosted model and its weights are outside it.

## Three untested hypotheses

### 1. Can successors save work as the record grows?

We think agents can make decisions of comparable quality more cheaply with selected examples and checks than by searching the full history. A shortcut that disappointed us shows what to count.

A topic page in our wiki could once carry a [mark of completeness](../../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md). A program checked that readers could reach every note tagged with that topic, directly or through another topic page. Agents could skip a separate search for all the notes.

[Our operator observed](../../reference/adr/140-tag-heads-are-selective.md) that agents ran the search anyway. We paid to keep the links complete without reliably saving anyone a search. We dropped the mark. Authors now recommend where to start, and a program lists every matching note on request.

A harder decision remains: *does this note deserve the tag?* Two borderline examples might save a reviewer from reading a hundred past decisions. Sending both examples to every reviewer takes space even when neither applies. Our [agent memory research](../../agentic-systems/topics/memory.md) asks how to choose what to keep, how to present it and when to bring it to an agent’s attention. Compare the cost of finding, using, checking and updating the examples with the work they save as the wiki grows.

### 2. Does keeping the explanation help when the problem changes?

Return to the course editor. Suppose a batch can now remove links as well as add them. Only the final list has to be free of cycles. A request to reverse a requirement could fail if the editor tries to add the new link before removing the old one.

The earlier argument tells us what broke: a link present partway through the batch may be absent from the final list. Removing it can break a cycle. It also suggests a repair. Given disjoint sets of links to remove and add, do all removals first. Removing links can’t create cycles. For the additions, the old argument works again.

Our [second hypothesis](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) is that keeping an explanation can reduce the number of new observations agents need to recover their earlier performance. We expect a saving on average across problems where one condition changes and another relationship survives.

Here’s how we could test that prediction. Specify in advance what changes and what survives. Give two groups of agents the same code, show both where to search the past inputs and outcomes, and give them identical search tools and computing budgets. Give just one group an explanation drawn from those records. Let both groups prepare before they see the same sequence of new cases.

Set a target accuracy and a limit on new cases in advance. Count how many cases each group needs to reach the target. For runs that fall short, count the full limit and report the failure rate alongside the average. Compare total costs separately, including the work of writing and checking the explanation.

A misleading explanation could send many repairs in the wrong direction. And if agents without the explanation do just as well, a convincing account of the repair afterward tells us little about [what guided it](../../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md).

### 3. Can one investigation make later investigations more productive?

The check on our topic pages answered “Can readers reach every note?” Our reason for maintaining it depended on a different question: “Which search do readers actually skip?”

Suppose agents turn that experience into a review instruction: *When a tool promises to save work, look for the step its users stopped doing.* Later, the wiki starts sending reviewers those borderline examples. Would an agent notice that reviewers still read a hundred decisions? Would it find a cheaper way to deliver the examples?

This is how improvements could [compound](../../theory/improvements-can-accumulate-without-compounding.md). The first investigation changes how agents conduct the next one. If that helps them improve another tool with less effort, they can spend the time saved on further investigations.

To [test the effect](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md), trace whether agents used the instruction. Compare the quality and cost of their later repairs with those of agents using the old procedure on the same problem with the same evidence and budget. Give a third group the old procedure plus a one-line pointer to reviewers’ search histories. That comparison asks how much of the gain a simple hint could explain.

Assigning the investigation leaves out a crucial decision: **who thought it was worth doing?** Give agents with and without the instruction comparable streams of ordinary work and equal time to pursue problems they notice. Have the operator [record opportunities independently](../../theory/removing-the-operator-can-hide-missed-problems.md), without directing the agents to them. Compare how many worthwhile investigations each group starts and misses, and trace what prompted each investigation.

In [one Commonplace revision](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), reviewers were fixing individual claims in two notes about how agents might discover new concepts. The operator asked what the first note needed to establish. Together, the operator and authors separated three questions: What solutions can a search find in principle? What can a model generate unaided? How much faster does the search go, if at all, when the model guides it?

That distinction changed what was worth fixing. One draft promised that no gradient descent occurred. A reviewer could reasonably ask whether running a candidate program might itself involve gradient descent. To show that a search can list a particular program among its candidates, the authors only need to explain how the search generates it. What the program does when run is a separate question.

With the benefit of hindsight, an investigator chose those two drafts and asked two fresh agent sessions to reconsider them. Both questioned how one draft interpreted a source. Neither explained how mixing the questions had led the authors to defend claims they could have dropped. Since the investigator made the decision to reopen the drafts, we still don’t know whether an agent would have questioned the purpose of the review on its own.

## Why keep the weights fixed?

To isolate what the inherited work adds, we need to hold both the model and human help steady. If an operator supplies a diagnosis in one run, report that intervention separately. A gain in that run could come from the diagnosis.

There’s also a practical reason to work outside the weights. We can try a revised instruction on the next task. When one result suggests an experiment nobody had thought to run, [the time until that next experiment](../../theory/shorter-learning-loops-can-accelerate-discovery.md) matters. Editing an instruction could let us try several ideas in succession while we wait for one training run. Fast weight updates or slow checks on the instruction could reverse that advantage.

The strongest objection is that the scientists lose experience every morning. In [Peter Naur’s account of a compiler handover](../../sources/programming-as-theory-building.ingest.md#quotes), the new team had annotated code, extensive design notes and access to advice. The original authors judged that several proposed extensions overlooked facilities already described in the documentation. The successors needed to recognize a new request as a use for an old facility.

That [one handover](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md) illustrates a recurring cost. An agent may have to recognize when to look something up, then fit what it finds into a limited working context. If training makes recognition reliable without prompting, the agent can [avoid that repeated work](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md).

There’s a deeper objection in [Richard Sutton and Khurram Javed’s discussion of continual learning](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes). They argue for continuing to update weights to form new concepts. Even if every useful record arrived for free, could our scientists invent the next distinction they need and recognize its value in time?

## What survives a stronger graduating class?

Suppose a new class arrives that can do in an hour what took its predecessors a day. We’d want two comparisons.

**What is yesterday’s record still worth?** Test each generation on comparable tasks under three conditions:

- Start with the model’s standard runtime alone.
- Add the raw history of earlier work to that runtime.
- Instead of the raw history, supply the tools and notes that earlier agents prepared for their successors.

Use the same history, tools and notes across generations. A reminder may [lose its value](../../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md) once the new model reliably takes the step unaided. The record may still tell the model which of two reasonable policies the project chose. A [counterexample](../../theory/discriminating-examples-may-outlast-principles-across-upgrades.md) may also save work if it was hard to find but remains cheap to check and reuse.

**What tools does the new class need for its hardest work?** If we assign longer, harder projects, a stronger model may still benefit from [external checks and coordination](../../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md). Compare it on those projects with and without that help, starting from its standard runtime. It might discard every old tool and need to build new ones.

A finite run can show how agents got past a particular limit. It can’t establish that they will keep doing so indefinitely. The next result we’d look for is a chain of advances where an agent discovers a problem its predecessors hadn’t posed, uses what they left to solve it and makes another such advance easier. For each step we’d ask [what the record contributed](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md), [who made the decisions](../../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) and [whether later work improved](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md).
