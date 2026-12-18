# What can an agent learn by changing its wiki?

> **Working draft for discussion.** Everything may change, including the choice of the wiki as our research setting. We invite [comments and counterexamples](https://github.com/zby/commonplace/discussions), especially on whether the transfer of decisions deserves a conjecture of its own.

[Commonplace](../../index.md) is a wiki maintained by people and agents. We tag notes by topic. Each tag has a page of recommended reading. If you need *every* note carrying the tag, can you stop at that page?

For a time, authors could [mark a page complete](../../reference/adr/superseded/026-tag-readme-type-with-completeness-and-coverage-marks.md). Software checked that the page linked to every member, so agents could skip the search. For large topics, a separate check verified that a set of narrower tags covered all the notes.

That second check [turned up a note our search had missed](../../theory/evidence/tag-readme-trace-observed-causal-connection.md#what-changed-afterward). The note listed its tags across several lines. The search pattern expected them on one. We corrected the instructions.

But did the completeness mark save anyone a search? The person maintaining the wiki, whom we call the operator, saw agents checking membership anyway. Maintaining all those links took work. We eventually [retired the shortcut](../../reference/adr/140-tag-heads-are-selective.md). Today a program lists every note carrying the tag, leaving authors free to recommend the most useful ones.

**Could an agent have noticed that readers were doing the work the shortcut was meant to save?**

## What the wiki can retain

[Commonplace investigates open-ended learning in localized forms](../../reference/commonplace-declared-frame.md#research-focus). The old shortcut illustrates [both forms](../../theory/definitions/representational-form.md#applying-the-labels). An agent interpreted a natural-language instruction about when to stop searching. A validator applied a formal-symbolic rule to reject a false claim of completeness. We could point to each rule and edit it. That alone told us little about how the two worked together.

A stated rule can help answer [questions its authors never anticipated](../../theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md). Imagine importing a thousand notes. Which topic pages would we have to edit? Under the old rule we could set aside every page that made no coverage claim. Counting the links still needed would take a separate calculation.

A team can run Commonplace as a reference wiki without enabling it to learn from use. During [bootstrapping](../../articles/bootstrapping-autonomous-selection-based-learning.md), we use it to develop its own methods. Agents powered by large language models (LLMs) work with the operator in a [proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md). Together they propose, criticize and accept or reject changes. An accepted change can alter the instructions or checks used to judge the next proposal.

We call it [learning](../../reference/vocabulary-collisions/learning.md) when a retained change alters later behavior. Improvement is a separate question. Our [objective](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is more useful, better supported knowledge work for the human judgment spent.

## How much must the participants themselves learn?

Science and technology offer a warning about what we can infer from a growing wiki. Knowledge accumulates in writing, mathematics, procedures and tools. The people who use that record also learn. How much can a successor recover from the record alone?

In [Peter Naur’s account of a compiler handover](../../sources/programming-as-theory-building.ingest.md#quotes), a second team had annotated code, design discussions and access to advice. Yet the original team judged that several proposed extensions damaged the design by ignoring facilities already described in the documentation. The successors needed to recognize when a new request was an instance of a problem the compiler already solved.

Naur argued that this understanding was bound to people. The [handover](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md) shows how a particular attempt to convey it failed. Even if nobody can spell out every criterion for recognizing a useful resemblance, [could a model exercise that judgment](../../theory/naur-equates-machine-execution-with-formulated-criteria.md) when given the relevant history?

In our wiki, the written rule told agents when they could skip a search. The [operator](../../reference/commonplace-declared-frame.md#the-boundary) recognized that their choice to search anyway mattered. Today that person is part of the system and keeps learning too.

**Can agents with fixed model weights take over the decisions about what to change and sustain improvement when they turn to other work?**

We can judge a particular change against [the work we expect it to serve](../../theory/defining-improvement-for-open-ended-work.md). The larger question includes discovering new problems and revising the standards by which we recognize success. We cannot yet specify the future work or what would count as sustained progress across it. This question directs the research. We have no test that settles it.

## Why might the weights have to change?

Richard Sutton and Khurram Javed argue that a learner must adapt to the small part of a complex world it encounters. They connect continued concept formation to continued weight updates. “So context can be in the state, too. It could be both, but you still need to be able to update the weights.” ([Interview with Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), verbatim)

The interview gives an argument for continued adaptation but no comparison that settles where the changes must occur. Two difficulties for a fixed-weight system stand out to us.

First, a change in weights could influence the very first decision about what to look for. A lesson in a wiki may go unread because the agent misses the clue that would prompt a search. Would an agent investigating slow reviews think to look for a promise made to readers?

Second, a model that has internalized a concept may use it without rereading its definition. An agent that needs several earlier definitions and examples to apply a new idea may [miss relevant information even when it all fits](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md).

A wiki can supply [a check that runs on every relevant change](../../theory/oracle-accumulation-improves-the-selection-environment.md), before the agent chooses what to read. A better abstraction might replace a dozen examples. That still leaves the problem of inventing the check or the abstraction in the first place. Can an agent recognize a distinction its designers missed?

## Three conjectures about learning from ordinary work

### 1. Retention — can the wiki stay useful as it grows?

Suppose we keep adding reminders about search patterns that missed notes. Even if a search retrieves only relevant reminders, the agent must reconcile them. An alternative is to separate recommended reading from exact membership and [put the membership rule into code](../../theory/definitions/codification.md).

Give both agents the same reading budget per task. One retrieves relevant reminders from a growing archive. **We expect the agent using the reorganized wiki and automated checks to maintain reliable performance longer.** Any savings must cover the cost of [maintaining the new arrangement](../../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md).

Finding every member of a topic as the wiki grows is one candidate task. If targeted retrieval works just as long, or upkeep consumes the savings, the prediction fails for that setting. We have yet to fix the workload, reliability threshold, budget and growth period. Even a gain would leave open how much each change contributed.

### 2. Criticism — does stating a reason save work?

“The search missed a note” leaves many repairs open. “The pattern assumes all tags fit on one line” directs attention to an assumption and suggests other cases to check. Even a correct diagnosis can narrow the inquiry too far. Perfecting the search pattern would never tell us whether readers used the shortcut.

**We expect an agent to find reliable repairs at lower total cost when it records which assumption it suspects and why.** Consider recurring failures with outcomes we can check. The alternative agent starts from the same raw records and tools, generates variants without a recorded diagnosis and selects by their scores on the same checks. It might infer the same cause on its own.

At comparable quality on later work, count diagnosis, false leads, trials, verification and regressions. If producing the diagnosis costs as much as the work it saves, the advantage disappears. [Two questions remain](../../articles/what-does-a-learning-system-gain-by-retaining-a-theory.md). Can the agent produce a useful diagnosis without a person supplying it? Does naming one premise help more than criticizing the procedure as a whole?

### 3. Transfer — who decides what to change?

In the [original decision about completeness](../../theory/evidence/tag-readme-trace-as-self-improving-loop.md), a maintainer saw the problem. An agent drew on an earlier argument about incomplete indexes and helped formulate the change. The maintainer judged whether the design was worth adopting. Software then checked the promise.

**We expect agents to take over decisions for which the operator has yet to establish a routine.** We can track progress by recording which decisions move and which return to the operator.

Consider the next shortcut we build. An agent could check whether readers actually use it, identify the upkeep it requires and propose a simpler way to preserve exact lookup. Users still decide whether the savings are worth the cost to them.

In the [removal test](../../articles/bootstrapping-autonomous-selection-based-learning.md#the-bootstrap), the operator withholds one kind of decision. Suppose it is deciding what evidence to collect. The agent would have to discover which comparison matters, and the resulting update would have to pass its checks and take effect. Following a comparison scripted by the operator would demonstrate only that a routine had been automated. [Whether the update helped later readers](../../articles/testing-autonomous-selection-based-learning.md) requires separate evidence.

If repeated opportunities yield no further transfers, or only settled routines move, the prediction loses support. We have yet to set the observation period.

An agent might have had the skill all along. To credit learning, we need to trace a change from one decision to the next. Did experience with the tag pages change how the agent chooses between writing guidance for readers and encoding a promise in an automated check?

## What the evidence can tell us

Our [map of agent memory systems](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) draws on 243 analyses. It shows ways to select, supply and revise retained information. A route by which a note can reach an agent tells us little about whether the agent uses it well.

Ordinary work gives us a record of what changed. The tag history shows a check catching an omission. In [a revision of the research program](../../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md), a model used project notes to develop alternatives and the operator rejected several formulations. Later work built on the revision. Without a full transcript we cannot isolate which notes influenced the choices.

To assess the cost predictions from ordinary work, we would need records of comparable tasks handled both ways, including failed attempts and upkeep. We do not know whether our records can supply those comparisons. All three conjectures remain untested.

For the design alternatives, start with [how memory reaches a decision](../../agentic-systems/topics/memory.md). For the harder question of who directs the work, see [what still depends on the operator](../../theory/questions/what-gaps-remain-in-our-learning-loop.md). The completeness check could tell us that a page listed every note. Who would think to ask whether anyone saved a search?
