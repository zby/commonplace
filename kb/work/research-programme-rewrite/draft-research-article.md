# Can an agent keep improving its methods with fixed model weights?

> **Working draft for discussion.** Everything here is provisional, including our choice of the wiki and the three conjectures. We invite [comments and counterexamples](https://github.com/zby/commonplace/discussions).

An agent can change how it works by editing the instructions it will read next time. Can it also discover when those instructions solve the wrong problem? We ran into that question while trying to save readers a search in [Commonplace](../../index.md), a wiki that people and agents maintain together.

We tag notes by topic. Each tag has a page of recommended reading. If you need *every* note carrying the tag, can you stop at that page?

For a time, authors could [mark a page complete](../../reference/adr/superseded/026-tag-readme-type-with-completeness-and-coverage-marks.md). Software checked that the page linked to every member, so agents could skip the search. For large topics, a separate check verified that a set of narrower tags covered all the notes.

That second check [turned up a note our search had missed](../../theory/evidence/tag-readme-trace-observed-causal-connection.md#what-changed-afterward). The note listed its tags across several lines. The search pattern expected them on one. We corrected the instructions.

But did the completeness mark save anyone a search? The person maintaining the wiki, whom we call the operator, saw agents checking membership anyway. Maintaining all those links took work. We eventually [retired the shortcut](../../reference/adr/140-tag-heads-are-selective.md). Today a program lists every note carrying the tag, leaving authors free to recommend the most useful ones.

**Could an agent have noticed that readers were doing the work the shortcut was meant to save?**

## Why study a wiki?

In science and technology, people inherit a record of earlier work. They use it to solve new problems and revise it as they go. They also learn how to organize that record, challenge its claims and put it to use.

A wiki lets us study that process on a small scale. **The record includes the methods for maintaining the record.** An agent can correct a note, revise the instructions for reviewing notes or change the program that checks them. We can then follow a change into the next review to see how agents use it.

[Commonplace investigates open-ended learning in localized forms](../../reference/commonplace-declared-frame.md#research-focus). The old shortcut illustrates [both forms](../../theory/definitions/representational-form.md#applying-the-labels). A natural-language instruction told agents when they could stop searching. A validator enforced a formal-symbolic rule by checking every required link. We could point to each rule and edit it. A distinction learned in model weights can be distributed across many parameters.

A stated rule gives us a starting point for [questions the authors never anticipated](../../theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md). Under the old rules, a validator could flag missing links after a bulk import. To find out whether the links saved anyone work, we had to look at what readers did.

We call it [learning](../../reference/vocabulary-collisions/learning.md) when a retained change alters later behavior. Improvement is a separate question. Our [objective](../../reference/commonplace-declared-frame.md#what-commonplace-chooses-to-count) is more useful, better supported knowledge work for the human judgment spent.

A team can use Commonplace as a reference wiki without asking it to learn from use. We use Commonplace to develop its own methods. We want those methods to work on other subjects too.

## What must the participants themselves learn?

Science and technology show what a growing record and people who keep learning can do together. How much of that ability survives when the people change?

In [Peter Naur’s account of a compiler handover](../../sources/programming-as-theory-building.ingest.md#quotes), a second team had annotated code, design discussions and access to advice. Yet the original team judged that several proposed extensions damaged the design by ignoring facilities already described in the documentation. The successors needed to recognize when a new request was an instance of a problem the compiler already solved.

Naur argued that this understanding was bound to people. The [handover](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md) shows how a particular attempt to convey it failed. Even if nobody can spell out every criterion for recognizing a useful resemblance, [could a model exercise that judgment](../../theory/naur-equates-machine-execution-with-formulated-criteria.md) when given the relevant history?

In our wiki, the written rule told agents when they could skip a search. The [operator](../../reference/commonplace-declared-frame.md#the-boundary) recognized that their choice to search anyway mattered. The operator is part of the system and keeps learning too. We hold the model weights fixed to ask how far the system can go by changing what its participants leave in the wiki.

**Can agents with fixed model weights take over the decisions about what to change and sustain improvement when they turn to other work?**

We can judge a particular change against [the work we expect it to serve](../../theory/defining-improvement-for-open-ended-work.md). The larger question includes discovering new problems and revising the standards for adopting changes. The objective stays fixed. Users still judge whether a result is worth what it costs them. We cannot yet specify the future work or what would count as sustained progress across it. This question directs the research. We have no test that settles it.

## Why might the weights have to change?

Richard Sutton and Khurram Javed argue that a learner must adapt to the small part of a complex world it encounters. They connect continued concept formation to continued weight updates. “So context can be in the state, too. It could be both, but you still need to be able to update the weights.” ([Interview with Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), verbatim)

The need to keep adapting leaves open where the changes must occur. Suppose the system has already acquired a useful concept. How much does it cost to recognize when it applies? An agent repairing the search pattern might never think to ask whether readers use the shortcut. A change in weights could influence that first decision without a lookup. We could also include a reminder in every review, at a [cost in context](../../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md).

A model that has internalized a concept may also use it without rereading its definition. An agent that needs several earlier definitions and examples to apply a new idea may [miss relevant information even when it all fits](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md).

A concise abstraction might replace a dozen examples. A [mandatory check](../../theory/oracle-accumulation-improves-the-selection-environment.md) can enforce a rule without the agent reading it. Both leave open the harder question of **how the system forms a concept**. Even perfect recall of the old instructions would leave someone to discover that recommending good reading and listing every member are different jobs.

## How could an agent choose a better method?

We want to find out how far a large language model (LLM) can go in proposing and judging changes without a person choosing each one. In this [proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md), an agent can investigate a failure, propose repairs and devise checks that distinguish them. It can reject every proposal or install a repair for later tasks.

Suppose an agent proposes dropping the completeness mark. Can readers still find every member? Can authors stop maintaining duplicate lists? If exact lookup survives and upkeep falls, the agent has a reason to prefer the change. If lookup becomes slower, the agent may need evidence about how often readers use it. This [local comparison](../../theory/selection-based-learning-needs-only-a-local-comparison.md) requires no single score for all possible designs. A reason to try a change is only a prediction. To judge improvement we need to see how later work fares with and without the change.

A wiki full of hand-written rules might seem to depend on people supplying expertise indefinitely. In [The Bitter Lesson](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md#quotes), Richard Sutton identifies search and learning as methods that can benefit from increasing computation. For us the key question is [how the rules get written](../../theory/the-bitter-lesson-selects-production-methods-not-representational.md). An agent could use more computation to search for a new check, compare alternatives and discard those that fail. If a person still has to supply the decisive insight for each new class of problem, the system remains [limited by what people put into it](../../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md).

## Three conjectures about learning from ordinary work

Three smaller predictions give us ways to make progress on the larger question. They concern the cost of using what we retain, the value of keeping a diagnosis and who can discover a distinction that earlier work missed. Even if all three hold, we still have to explain how agents could keep forming the concepts new work demands.

### 1. Retention — can the wiki stay useful as it grows?

Imagine importing notes from more and more sources, each with its own way of writing tags. A list of exceptions can grow until readers spend most of their time reconciling overlapping instructions. They may miss a rule even when the search finds it.

**We expect the work per decision to grow more slowly than the range of cases the system can handle reliably.** The question is whether we can sustain that advantage by merging related rules, retiring obsolete ones and automating repeated judgments.

A wiki can [encode tag formats in a parser](../../theory/definitions/codification.md). Readers could then ask whether a note carries a given tag without knowing its format. A harder case is deciding whether a note *deserves* that tag. Can we replace a growing list of precedents with a useful distinction that a reviewer can apply?

Count the work of running checks, investigating failures and [maintaining the rules](../../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md) across their uses. If that cost per decision keeps pace with the number of cases covered, if upkeep consumes the savings, or if reviewers read the new guidance but still misclassify notes, the conjecture loses support in that setting.

### 2. Criticism — does keeping a diagnosis help next time?

“The search missed a note” records an outcome. “The pattern assumes all tags fit on one line” suggests a prediction. Other searches that make the same assumption may miss notes too. An agent can check them before another reader reports a failure.

**We expect a retained diagnosis to lower the total cost of fixing related failures.** The comparison is with the same model using the same case records without the diagnosis, at comparable repair quality.

When a change breaks a search, the diagnosis points to a suspect instruction or line of code. If several procedures share the assumption, [one correction](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) may let the agent repair all of them after observing fewer failures. A [plausible explanation](../../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md) may have played no part in the repair. Would changing or withholding it alter what the agent does?

If producing and checking the explanation costs as much as the trials it saves, the cost advantage disappears even if fewer failures were needed.

### 3. Transfer — who decides what to change?

In the [original decision about completeness](../../theory/evidence/tag-readme-trace-as-self-improving-loop.md), a maintainer saw the problem. An agent drew on an earlier argument about incomplete indexes and helped formulate the change. The maintainer judged whether the design was worth adopting. Software then checked the promise. Today the operator still helps decide what to propose, reject and retain.

**We expect agents to take over successive kinds of decisions, including ones for which the operator has yet to establish a routine.** The wiki could preserve knowledge and help repair mistakes while still depending on a person to spot every new kind of problem.

The [base model’s job](../../theory/base-llm-competences-for-autonomous-selection-based-learning.md) depends on what the rest of the system can do. A program can try a list of search patterns. If all fail, the model may have to diagnose the failure and propose a new method.

Consider the next shortcut. In the [removal test](../../articles/bootstrapping-autonomous-selection-based-learning.md#the-bootstrap), the operator leaves one kind of decision to the agent for a stated period. Suppose it is deciding what evidence to collect. Could the agent notice that a coverage check overlooks the cost to readers? It might propose requiring evidence of time saved for future shortcuts. If a shortcut that passes the old check now fails for lack of that evidence, [the standard for adoption has changed](../../theory/definitions/single-loop-and-double-loop-learning.md).

Reports from outside readers give the system evidence. Human assistance enters the loop when a person makes an internal update decision. If the operator tells the agent which comparison to make, that decision is still human. To count a transfer, the agent must choose the comparison itself and the update must pass its checks and take effect. Other decisions can remain with the operator.

A transfer can reveal an ability the model had all along. To credit learning we need to trace what changed between decisions. Did a retained instruction or check from the tag episode change the decision? Would the operator have to step back in without it?

If repeated opportunities yield no further transfers, or only settled routines move, the prediction loses support.

## What the evidence can tell us

We [map agent memory systems](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) to find alternative ways to solve the problems above. Who decides which lessons reach the next task? When a rule changes, which readers get the correction? The map draws on 243 analyses. It identifies designs and helps explain how a lesson can go unused. It cannot tell us which design saves the most work.

Ordinary work gives us a record of what changed. The tag history shows a check catching an omission. In [a revision of the research program](../../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md), a model used project notes to develop alternatives and the operator rejected several formulations. Later work built on the revision. Without a full transcript we cannot isolate which notes influenced the choices. In both episodes the operator made key decisions. Neither shows autonomous selection or a gain over working without the operator.

To assess retention we need to follow recurring tasks as the relevant knowledge grows. For criticism we need comparable repairs with and without a recorded diagnosis, including the failed attempts. For transfer we need a history of who made each decision and what happened later. We have yet to establish how far our records support those comparisons or how long to follow them. **All three conjectures remain untested.**

## Where to go next

For the design space, start with [how memory reaches a decision](../../agentic-systems/topics/memory.md). Two companion articles ask [whether an LLM can judge a proposed change](../../articles/can-an-llm-judge-which-changes-are-worth-making.md) and [what keeping an explanation buys](../../articles/what-does-a-learning-system-gain-by-retaining-a-theory.md).

For [what still depends on the operator](../../theory/questions/what-gaps-remain-in-our-learning-loop.md), see how we propose to [transfer decisions to agents](../../articles/bootstrapping-autonomous-selection-based-learning.md) and [test whether their changes help](../../articles/testing-autonomous-selection-based-learning.md).

The completeness check could tell us that a page listed every note. Who would think to ask whether anyone saved a search?
