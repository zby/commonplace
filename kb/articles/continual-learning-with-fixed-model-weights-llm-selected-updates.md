---
description: "Can a proposal-selection loop over text, hypotheses, and code clear four continual-learning bars with fixed weights and no single score? Covers base-model demands, Bitter Lesson scaling, and hypothesis payoffs."
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/theory/definitions/self-improving-system.md
  - kb/theory/definitions/reflective-system.md
  - kb/theory/definitions/selection-based-learning.md
  - kb/theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md
  - kb/theory/definitions/representational-form.md
  - kb/theory/selection-based-learning-needs-only-a-local-comparison.md
  - kb/theory/base-llm-competences-for-autonomous-selection-based-learning.md
  - kb/theory/computationally-directed-self-improvement-is-a-reallocation.md
  - kb/theory/real-improvement-systems-are-open-coupled-networks-not-one-loop.md
  - kb/theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md
  - kb/theory/defining-improvement-for-open-ended-work.md
  - kb/theory/on-balance-judgment-with-an-llm.md
  - kb/theory/necessary-preference-can-guide-improvement-without-a-global-measure.md
  - kb/theory/reversibility-can-favor-a-change-by-limiting-future-loss.md
  - kb/theory/definitions/single-loop-and-double-loop-learning.md
  - kb/theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md
  - kb/theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md
  - kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md
  - kb/theory/the-bitter-lesson-applies-compute-to-design-not-execution.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/definitions/addressable-theory.md
  - kb/theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md
---

# Continual Learning with Fixed Model Weights: LLM-Selected Updates Without a Single Score

> **Draft.** The claims and structure of this article may change. Comments
> and counterexamples are welcome on
> [the repository's GitHub Discussions page](https://github.com/zby/commonplace/discussions).

Showing that a fixed-weight agent can learn *something* across tasks is easy—and
trivial as a claim. Existing agent memory systems already save notes, append
reminders to prompt files, or patch scripts and perform better on the next few
runs. The hard problem is long-horizon continual learning: why those systems
plateau so quickly. As local patches pile up, rules contradict each other,
context windows fill, retrieval misses the right entry, and the system stalls or
degrades unless a person cleans it up.

The need for ongoing adaptation is well established. When an environment is vastly
larger than any bounded agent, even growing compute does not yield one permanent
optimal solution; the agent must keep adapting to what matters now and discarding
what is no longer useful—"Learning things when they are needed and discarding
them when they are not is sometimes called tracking."
([Javed and Sutton](../sources/big-world-hypothesis.ingest.md), verbatim). Yet
the reason to keep adapting does not settle which
[representational form](../theory/definitions/representational-form.md) must
carry the updates. Because ordinary prompt-and-code memory stalls so early, most
researchers assume that sustained continual learning—and eventually closing a
self-improvement loop—must happen in **distributed-parametric** form (updating
model weights).

This article states a sharper empirical bet and two conditional arguments
about [learning with fixed model weights](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md).
The bet is that this low ceiling reflects weak initial instructions, checks, and
code for selection—not an inherent limit of fixed weights. On top of a capable
fixed-weight large language model (LLM), an autonomous
[proposal-selection loop](../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md)
over **[localized forms](../theory/definitions/representational-form.md#applying-the-labels)** (natural-language procedures and hypotheses paired with
symbolic checks and code) can be enough to close an internal improvement loop
for open-ended knowledge and software work without per-update human judgment and
without a single scalar score—clearing four bars that ordinary agent memory
misses:

1. **Sustained long-horizon growth without an accretion plateau**—pruning,
   refactoring, and synthesizing retained artifacts across long streams of
   work and shifting requirements rather than endlessly appending patches.
2. **New methods, abstractions, and executable tools**—acquiring reusable
   workflows, domain concepts, checks, and software that handle whole classes
   of work the starting system could not reliably do, rather than only saving
   facts or tips.
3. **Targeted credit assignment and criterion revision without a scalar
   reward**—tracing later failures back to specific retained entries, undoing
   bad changes, and revising working checks when those checks mislead.
4. **Outgrowing its hand-crafted bootstrap as experience and compute
   grow**—rather than remaining capped by the failure modes and rules a human
   initially wrote into the harness.

This is not a claim that a fixed-weight proposal-selection loop can learn
anything; it depends on whether the frozen model can
[make the decisions the rest of the loop leaves to it](../theory/base-llm-competences-for-autonomous-selection-based-learning.md).
If the bet holds, a fully automated loop can
sit on the compute side of the Bitter Lesson, and retaining testable
hypotheses alongside winning updates may buy sample efficiency under
structured shifts plus bounded, testable explanations of what the system
learned.

## One failure, two repairs

To see the difference between fixing a task, saving a reminder, and updating a
method, follow one concrete failure. Suppose an agent maintaining pipelines
across repositories misses a build failure because its instructions tell it to
skip tests on documentation edits, and a documentation edit changes a README
that the packaging step reads to generate the package description. Consider
two ways the agent could respond.

**The first repair fixes the work product.** The agent diagnoses the failure,
adds a test that builds the package, ships the fix, and closes the report.
That repository's pipeline is better. The agent system is not: its own
test-selection rule is unchanged, so the same kind of edit in another
repository will skip the same tests. Fixing an external output is not by
itself evidence that the system learned.

**The second repair updates the system's own method.** The failure is now
evidence about the agent's own workflow, and the same diagnostic capability
goes to work on it. Search produces candidate updates:

- run every test on every edit;
- add an exception for this one file;
- before classifying an edit, inspect which files the build reads, and treat
  any file it reads as code;
- leave the workflow unchanged.

Search also produces checks that discriminate among these candidates—for
example, replaying last quarter's edits under each rule and counting which
failures each would have caught.

Selection then compares the four candidates on missed failures against cost.
Running every test avoids misses caused by skipping a relevant test, but uses
more compute and delays feedback. The single-file exception is cheap but
catches nothing new. Dependency inspection costs one analysis per edit. The
judge can check the facts these trade-offs depend on: how often documentation
files feed builds across repositories, and what a full test run costs. Because
search reaches only these few alternatives, selection needs a
[local comparison among the candidates at hand](../theory/selection-based-learning-needs-only-a-local-comparison.md),
not a global score ranking every possible workflow.

In [on-balance judgment](../theory/on-balance-judgment-with-an-llm.md)—formalized
in one way by
[necessary preference](../theory/necessary-preference-can-guide-improvement-without-a-global-measure.md)—a
change counts as an improvement when no compatible way of weighing
consequences opposes it and at least one strictly favors it. Where compatible
weightings still disagree or evidence is incomplete, the comparison stays
open, and the judge can install dependency inspection on a bounded trial with
a scheduled review
([reversibility limits future loss](../theory/reversibility-can-favor-a-change-by-limiting-future-loss.md)).
Choosing a candidate is a decision on current evidence, not proof that the
edit helps.

Weeks later, in another repository, an edit changes a changelog that the
release script includes in its archive. The old rule would have classified the
edit as documentation and skipped the build tests. The retained method finds
the dependency, runs the tests, and catches a broken release. The later job
was causally changed by the selected update, not merely accompanied by a log
of the earlier failure. The check is to rerun the same job with and without
the retained method and see whether the outcome differs. No model weights
changed; what the deployed system retains for later work did.

**The same loop runs in non-code knowledge work, where the lack of a single
score is even clearer.** Suppose an agent maintaining a research knowledge
base repeatedly files unfinished working drafts into the collection reserved
for finished design proposals. Moving one misplaced draft fixes the document,
not the agent. Updating the agent's own routing instructions triggers the same
four-way choice: leave the instructions alone, add a one-off exception, add a
rule distinguishing finished proposals from in-flight drafts, or add a review
check before filing. Here the trade-off is between prevented misfilings and
diffuse reading or context cost on every unrelated task. Again, the test of
learning is whether withholding the retained update changes how fresh drafts
get filed later.

Notice where ordinary agent memory stops in both cases—and where the four bars
begin. An append-only memory system adds a reminder (*"remember README can
affect builds"* or *"watch out for drafts in proposals"*) and moves on. Over
hundreds of tasks, dozens of such reminders accumulate, overlap, and bloat
every prompt. Sustained continual learning requires turning recurring checks
into reusable procedures or code, pruning and merging redundant rules, tracing
a later regression back to the specific earlier edit that caused it, and
revising the admission check itself when bad edits keep slipping past it.

## What closes the loop

Any learning system can be read through a
[selection-based view](../theory/definitions/selection-based-learning.md) that
asks which alternatives are favored and what persists. The second repair in
both cases implements a specific mechanism—a proposal-selection loop—in which
a change to what the system retains for its later work is proposed, evaluated
on whether it makes that work better, and can be rejected. Unlike an unconditional
gradient step that adjusts weights to reduce a training loss, this loop admits or
rejects discrete updates to the system's retained store of instructions,
policies, notes, or scripts.

A deployed system can revise its retained knowledge, its methods or both.
In these examples it admits or rejects proposed changes to its methods in
response to evidence from use. That makes it a
[self-improving system](../theory/definitions/self-improving-system.md) for
this class of updates. It is [reflective](../theory/definitions/reflective-system.md)
because the instructions or scripts it inspects and changes govern its
later work. Both terms describe how the system changes; whether a change
helped must be tested on later work.

The boundary matters for what "closing the loop" means. Thought experiments
about recursive self-improvement often picture a single isolated cycle—machines
taking over the full R&D loop behind trends like Moore's Law and running it
faster. Real engineering and research systems do not form one self-contained
cycle; they sit inside
[open coupled networks](../theory/real-improvement-systems-are-open-coupled-networks-not-one-loop.md)
whose inputs arrive continuously from the wider economy—user requests, bug
reports, reader objections, new tools, upstream models, and external acceptance
decisions. Depending on those external inputs does not make the learning loop
human-assisted; sealing a system off from them would sever the reality checks
that keep adaptation grounded. The loop is human-assisted only when people
supply the internal update decisions inside the declared boundary: noticing
recurring failures, diagnosing causes, proposing remedies or checks, deciding
which candidate to install, or revising a misleading check. Closing the loop
means [contracting that internal human cut set](../theory/computationally-directed-self-improvement-is-a-reallocation.md)
on declared update pathways while the system stays open to the wider economy.

Two criteria must be kept apart. An object-level rule governs the work
itself—which tests an edit gets, or where a document is filed. An adoption
criterion governs revisions to those rules, such as "adopt a workflow change
if replay shows it catches the observed failure," or
"admit a new instruction line only if it stays brief." Editing a procedure under
a fixed adoption criterion is a single-loop self-edit.

Suppose instead that several revisions pass that adoption criterion and still
degrade work: workflow edits that pass replay but prove too costly across
projects, or brief routing lines that keep misdirecting adjacent document
types. Now suppose the system rejects even effective fixes if they impose
unacceptable costs on other projects, or requires every new routing rule
to state what it excludes. These are new requirements, not better ways to
enforce the old ones. The capacity to revise the standard for later decisions
of the same kind is [double-loop learning](../theory/definitions/single-loop-and-double-loop-learning.md).

## Testing the bet and identifying what the base model must supply

Testing the four bars does not require a benchmark against hypothetical
continual weight training for open-ended work. Each bar is directly testable
against concrete baselines on fresh streams of work:

- **Static starting system:** shows whether the loop delivers net gain over
  time once search, inquiry, upkeep, and rollback costs are counted.
- **Append-only agent memory:** isolates whether selection, pruning,
  refactoring, and tool or code creation avoid the accretion plateau.
- **Fixed-gate or score-only loop:** tests whether LLM on-balance judgment and
  criterion revision outperform a fixed check when trade-offs are non-scalar
  or the check misleads.
- **Human-assisted bootstrap:** tests how many update decisions actually move
  to computation without losing quality as operator involvement is withheld.

[Can an LLM Judge Which Changes Are Worth Making?](./can-an-llm-judge-which-changes-are-worth-making.md)
develops the judgment side—packet curation versus tool-using inquiry and a
three-arm diagnostic test—while
[Testing Whether an Agent Can Improve Its Own Methods](./testing-autonomous-selection-based-learning.md)
sets out the comparisons for admission, targeted correction, criterion
revision, and whole-loop net gain.

Whether the loop clears those baselines depends on what the base model has to
supply. A harness that can try every available patch within budget and recognize a
repair can fix a failure without diagnosing it. If none of those patches
can work, the model may need to diagnose the failure and propose a different
repair. The same distinction applies to interpreting a new prose instruction
or judging a trade-off no encoded rule settles. [What the base model must
supply](../theory/base-llm-competences-for-autonomous-selection-based-learning.md)
depends on which decisions the loop must make and which it can handle without
the model. Meeting those demands does not establish that the loop can keep
improving. The two arguments below are conditional on that bet holding.

## First argument: the loop can sit on the compute side of the Bitter Lesson

Rich Sutton's Bitter Lesson is that general methods using computation beat
methods built on researchers' domain knowledge: "The two methods that seem
to scale arbitrarily in this way are search and learning"
([Sutton](../sources/sutton-the-bitter-lesson-original-essay.ingest.md),
verbatim). An immediate objection is that a system editing its own prose
instructions, rubrics, and scripts looks like hand-crafted knowledge.

The lesson contrasts how knowledge is produced, not
[how it is represented](../theory/the-bitter-lesson-selects-production-methods-not-representational.md).
Looking at automation historically sharpens the same point: computers have
automated *intellectual execution*—accounting, compilation, numerical solvers,
and hand-coded game heuristics—for decades. What is new in the Bitter Lesson
is [applying computation to design](../theory/the-bitter-lesson-applies-compute-to-design-not-execution.md):
using search and learning to produce the method, representation, or check itself
rather than only executing procedures that humans designed. Because deep
learning solved credit assignment in distributed-parametric weights first,
compute-driven design was easily conflated with weight updates. Yet most
engineering, scientific, and organizational design is retained in localized
forms—natural-language instructions, hypotheses, checks, and code. Reading the
lesson this way is an interpretation; Sutton's own essay does not frame the
shift around design or representational form, and in a later interview he argues
that weight plasticity remains necessary for concept formation: "So context can
be in the state, too. It could be both, but you still need to be able to update
the weights." ([Sutton and Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim).

This loop fits the lesson only if additional computation does the
domain-specific discovery and selection: diagnosing recurring failures,
generating candidate methods and discriminating checks, and reaching verdicts,
rather than a person supplying each decisive step. Unattended scripts do not
meet that condition by themselves; a script that runs unattended while
encoding a person's diagnosis of each failure mode is still hand-supplied
knowledge. A system bootstrapped from hand-written instructions and checks
fits the lesson
[only if its learning outgrows that starting point](../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md).

Even then, scaling is not automatic. A key open challenge is
[**credit assignment without a chain rule**](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md):
credit assignment by debugging is far less scalable than backpropagation
across billions of coupled weights, yet coding agents already automate much of
that debugging on large deterministic codebases. The open question is whether
automated debugging remains reliable when the store mixes code with
natural-language instructions whose traces, coupling, and failures are softer.

## Second argument: retained hypotheses may buy sample efficiency and explanation

Keeping only winning updates—such as "inspect build dependencies" or "exclude
unfinished drafts from design proposals"—leaves the system to rediscover why a
rule worked whenever a new failure appears. A stronger design also retains a
revisable hypothesis with its predictions, evidence, and checks. In the build
case: "a file the build reads behaves as code for testing purposes; the
build's configured input list names every such file." That hypothesis predicts
which future edits need build tests, cites the README failure as evidence, and
names the replay test that checks it.

The hypothesis narrows the next inquiry and helps with credit assignment.
Suppose a later failure comes from a snippet that the build reaches through an
include and that the configured input list does not name. A system that kept
only the patch might add another exception or rediscover the dependency from
scratch. The retained hypothesis gives the system a specific premise to test:
does the input list name every dependency, or only the entry points? If it
names only entry points, the system can revise that single premise—updating
predictions for other included files that have never failed yet.

The same mechanism applies in any knowledge base or policy store: revising the
shared premise behind a family of review rules or research procedures updates
every downstream case that rests on that premise rather than patching failures
one by one. This works because the hypothesis is
[addressable](../theory/definitions/addressable-theory.md): its assumptions
and scope can be inspected and revised one at a time.

The conditional payoff is
[sample efficiency](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md).
Under a task shift that preserves structure, a system with retained hypotheses
may need fewer new target observations to reach comparable performance than
the same model working from the same history kept only as case records. This
is not a claim of lower compute; maintaining and checking hypotheses costs
compute too.

The second payoff is a bounded kind of explanation. A retained hypothesis
claims that a particular rule governs the system's behavior. That claim can be
tested by intervention: run the next task with and without the hypothesis, or
edit the premise it states and check whether behavior moves as predicted.
Readable text is legible, but
[legibility is not faithfulness](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md):
plausible prose need not be what drove the behavior. Even a faithful rule
explains the deployed system's operative method, not the model's weights.

## What would refute the bet, and current evidence

Once human curation is removed across capable base models and clean evidence
interfaces, the bet fails if any of four ceilings holds: the store plateaus or
degrades because credit assignment, pruning, and refactoring break down under
accretion; the loop stays confined to narrow exceptions instead of
synthesizing reusable methods or executable tools; model judgments and
criterion revisions introduce more rework and silent regressions than a fixed
check; or additional experience and compute stop improving retained methods
beyond the hand-crafted bootstrap.

The conditional claims can also come apart from the base bet. A loop could
beat its static and append-only baselines on fresh work while gains stop
growing with added compute; that supports a bounded proposal-selection loop but
not the Bitter Lesson scaling argument. Systems with and without retained
hypotheses could need the same number of new observations, leaving the base
loop intact while counting against the sample-efficiency conjecture in that
setting. Intervening on a retained hypothesis could fail to change behavior,
making its explanations unfaithful even where improvement occurred.

Commonplace, the agent-operated knowledge-base framework behind this article,
is a live human-assisted setting for developing these ideas on knowledge work:
human maintainers still sit inside the boundary for both search and
selection—noticing recurring problems, diagnosing failures, shaping candidate
revisions, and accepting updates. No end-to-end autonomous loop has cleared
these four bars yet. The bet and both conditional arguments remain untested.

## Where to go next

- [Can an LLM Judge Which Changes Are Worth Making?](./can-an-llm-judge-which-changes-are-worth-making.md)
  — develops the judgment bet in detail: packet curation versus tool-using
  inquiry, a three-arm diagnostic test, and separating working definition,
  judge competence, and framework prompting.
- [Testing Whether an Agent Can Improve Its Own Methods](./testing-autonomous-selection-based-learning.md)
  — sets out the wider experimental program: admission, targeted correction,
  criterion revision, whole-loop net gain, and the current evidence record.
- [Bootstrapping an Autonomous Improvement Loop in Commonplace](./bootstrapping-autonomous-selection-based-learning.md)
  — explains how Commonplace moves update decisions from the human operator
  to computation one kind at a time, tested by withholding the operator.
- [Selection-based learning](../theory/definitions/selection-based-learning.md)
  and the [proposal-selection loop](../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md)
  — the view and the particular mechanism the experiment requires.
- [A proposal-selection loop needs only a local comparison](../theory/selection-based-learning-needs-only-a-local-comparison.md)
  — why the evaluator need not rank every possible change.
- [What a fixed-weight selection loop still needs from its base model](../theory/base-llm-competences-for-autonomous-selection-based-learning.md)
  and
  [Credit assignment without a chain rule is a debugging problem over an interdependent store](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md)
  — what work falls to the base model and how debugging governs credit assignment as the store grows.
- [Real improvement systems are open coupled networks, not one feedback loop](../theory/real-improvement-systems-are-open-coupled-networks-not-one-loop.md)
  and
  [The Bitter Lesson applies compute to design rather than intellectual execution](../theory/the-bitter-lesson-applies-compute-to-design-not-execution.md)
  — why "closing the loop" means contracting internal human cut sets inside an
  open economy-fed network, and how localized continual learning applies compute
  to open-ended design rather than merely intellectual execution.
- [Defining Improvement for Open-Ended Work](../theory/defining-improvement-for-open-ended-work.md),
  [On-balance judgment with an LLM](../theory/on-balance-judgment-with-an-llm.md),
  and
  [Necessary preference can guide improvement without a global measure](../theory/necessary-preference-can-guide-improvement-without-a-global-measure.md)
  — what a usable improvement standard needs to handle, how an LLM compares
  remedies, and asymmetric necessary preference as one formalization.
