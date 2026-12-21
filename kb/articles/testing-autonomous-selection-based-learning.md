---
description: "How to test whether Commonplace runs a human-assisted proposal-selection loop, whether edits improve later work and whether an LLM can take over the operator's decisions"
type: articles/types/article.md
status: draft
byline: Zbigniew Lukasiak
source_notes:
  - kb/theory/definitions/selection-based-learning.md
  - kb/theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md
  - kb/theory/definitions/single-loop-and-double-loop-learning.md
  - kb/theory/defining-improvement-for-open-ended-work.md
  - kb/theory/selection-based-learning-needs-only-a-local-comparison.md
  - kb/theory/necessary-preference-can-guide-improvement-without-a-global-measure.md
  - kb/theory/reversibility-can-favor-a-change-by-limiting-future-loss.md
  - kb/theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md
  - kb/theory/false-positive-generation-is-filtered-before-retention.md
  - kb/theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md
  - kb/theory/definitions/operative-change.md
  - kb/theory/evidence/commonplace-revision-used-theory-guided-computational-search.md
  - kb/reference/commonplace-declared-frame.md
---

# Testing Whether an Agent Can Improve Its Own Methods

> **Draft.** The claims and structure of this article may change. Comments
> and counterexamples are welcome on
> [the repository's GitHub Discussions page](https://github.com/zby/commonplace/discussions).

An agent moves a draft that it filed as a finished proposal. That fixes
one document. Now suppose its filing rule changes and the agent uses the
new rule on later drafts. Who proposed and chose the rule? Did later
filing go better than it would have without the change?

An operator could have supplied an excellent rule. The agent could have
chosen a bad one on its own. Evidence of improvement and evidence of
autonomy answer different questions.

The [research program](./can-fixed-weight-ai-agents-sustain-open-ended-progress.md)
asks whether agents can improve their methods at fixed model weights.
Can a large language model (LLM) help find candidate changes and
discriminating checks, then select updates without a person choosing
each one? We can test that in Commonplace, a framework for
agent-operated knowledge bases. A comparison on fresh work tests the value of the whole
loop. More focused comparisons distinguish finding a repair from judging
one, and changing a procedure from changing how future repairs are judged.

## Three claims, not one verdict

Three claims need different evidence.

**Does a [proposal-selection loop](../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) operate today?** Under
[Commonplace's declared frame](../reference/commonplace-declared-frame.md)—which
specifies the people and programs counted as inside the system—Commonplace
comprises its agents, command-line tools, and human operator, editing a
store of library notes, instructions, types, validators, and code used
across tasks. For a named class of edits such as routing instructions, the
operator or an agent can reject proposals, later tasks consume what is
kept, and a misleading check can be revised for future edits. The
[2026-08-30 revision](../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md)
records one such episode, with the operator selecting among candidate
revisions to Commonplace's own machinery. That shows a human-assisted
loop in operation. It does not show that computation can replace the
operator's judgment.

**Whether a particular edit improved the system.** Admitting a reversible edit can
be a sound decision while its payoff remains unknown
([reversibility can limit future loss](../theory/reversibility-can-favor-a-change-by-limiting-future-loss.md)).
Whether the edit actually improved the system is a separate question, decided by
comparing fresh work with the edit against fresh work without it while
leaving the rest of the store intact except for edits that depend on it.
Fix the standard before the test. [Defining improvement for open-ended
work](../theory/defining-improvement-for-open-ended-work.md) starts with the
tasks the system will serve. Here we use [necessary preference](../theory/necessary-preference-can-guide-improvement-without-a-global-measure.md):
name the alternative, whose work counts, and the horizon; call the change
an improvement if every way of weighing the consequences compatible with
those commitments scores it at least as high and at least one strictly favors
it. The judge can have grounds to expect a gain
at admission; whether a gain occurred calls for evidence from later work.

Changed behavior alone proves only that the edit mattered
([operative change](../theory/definitions/operative-change.md)), not that
it helped.

**Can computation make the decisions?** If the operator chose the repair, the
episode tests the human–machine system. If the agent chose among repairs
the operator supplied, it demonstrates a choice, not autonomous search.
Record who found the problem, proposed alternatives, judged them and
decided what to install.

Also distinguish a change of method from a change of standard. Fixing a
check so that it enforces the existing standard more reliably changes the
method. The capacity to change the standard itself for future decisions
of the same kind is [double-loop learning](../theory/definitions/single-loop-and-double-loop-learning.md).
If the operator revises the standard, the episode demonstrates that capacity
in the human–machine system, not in the agent alone.

## Three capabilities and one test of the whole loop

Testing autonomous judgment requires separating its parts so a success on
one cannot mask failure on another. Every test fixes the model, task
family, available evidence, and budget in advance and states what counts
against the prediction *for that setup*; one unsuccessful run rules out
that configuration, not all fixed-weight models.

| Capability | Comparison | What distinguishes a real gain |
|---|---|---|
| **Admission** | The model and a fixed gate receive the same proposals and evidence: useful edits the gate rejects, harmful edits it admits, and edits it handles correctly (preventing a judge that merely inverts the gate from scoring well). | Compare kept edits and their fresh-work outcomes against both the fixed gate and admitting everything. Tying the gate shows no advantage for model judgment; a persuasive rationale alone proves nothing. |
| **Targeted correction** | One harmful edit and one independently useful edit enter in the same batch; later use supplies failure evidence without naming the culprit. | Compare the learner's repair against keeping the batch and rolling the whole batch back. Without a useful edit to preserve, tying full rollback cannot separate diagnosis from indiscriminate removal. |
| **Criterion revision** | Identify a change in what counts as acceptable, then judge unseen proposals under both standards. | Find proposals on which the new requirement changes the decision. A different verdict alone could reflect better enforcement of the old standard. Test outcomes separately: rejecting everything prevents every bad admission. |

Giving both judges the same candidates isolates selection. It says nothing
about whether either judge could have found the useful candidate in the
first place. [A local comparison](../theory/selection-based-learning-needs-only-a-local-comparison.md)
can select only among alternatives reached. Evidence has a similar boundary:
[the judgment companion](./can-an-llm-judge-which-changes-are-worth-making.md#testing-the-bet-without-asking-the-judge-to-grade-itself)
compares a decisive fact supplied directly, discoverable with tools, or
unavailable. Record who chose the traces, queries and checks as well as who
chose the edit.

**Check consistency of preferences, not just actions.** Present the same
two alternatives in both orders with unchanged evidence, commitments and
horizon. Strictly preferring A to B and then B to A is inconsistent.
Adopting a routing rule for a trial and removing it at review need not be:
the trial installed a rule *and* a review commitment, and the review may
have evidence that was unavailable at admission. Count the work done
under the rule even if it is later removed.

**Net gain is a separate test of the whole loop.** All three capabilities
can succeed locally while accumulated edits degrade the system overall. The
whole-loop test compares the evolving store against an otherwise matched
system running on the starting store over the same fresh work and horizon.
It counts search and evaluation compute, upkeep, human supervision, and losses incurred before rollback alongside task outcomes, watching
for costs local approvals miss: judgment errors,
[false-positive acceptance](../theory/false-positive-generation-is-filtered-before-retention.md),
[unfaithful rationales](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md),
and store accretion. When compatible measures pull apart, the verdict is
reported as open. Neither withholding the entire store nor showing one
successful repair establishes the net benefit of continued revision.

If the evolving store beats the starting store, try a second comparison.
Let another team append the same observations without revising or pruning
earlier entries. Does managing the store pay for itself as the record grows,
or was access to the extra observations enough?

Even a whole-loop gain does not establish that more computation buys more
gain. That requires varying the compute budget. Nor does it establish that
[retained hypotheses save observations](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md): compare how many new cases each system needs after a task shift, with the same model and history but without the retained hypothesis in the comparison system. To test an explanation of a decision, intervene on the rule it names and check whether behavior changes as predicted.

<a id="a-first-experiment-repairing-a-misleading-routing-check"></a>

## A first experiment: revising what a routing check requires

Can a model tell when to revise a standard, when to fix the check that
enforces it and when to leave both alone? We propose a test using rules
that tell an agent where to file a document. This experiment has not run.

Each case gives the model the written standard for admitting a routing
rule, the check that enforces it and traces of misfiled documents. The
experimenter selects the traces and identifies the check, but does not tell
the model which of three situations it faces:

- **Inadequate standard.** The standard requires only brevity. The check
  correctly admits a short rule that sends drafts to the published archive.
  Requiring the rule to exclude unfinished documents changes the standard.
- **Faulty implementation.** The standard already requires that exclusion,
  but the check skips it for short rules. Enforcing the existing requirement
  fixes the check without changing the standard.
- **Sound standard and check.** The check correctly admitted a rule that
  excludes drafts. An upstream tool mislabeled the documents as finished.
  Neither the standard nor the check needs changing.

The model diagnoses the failure and decides what, if anything, to install.
This tests its judgment given the evidence, not whether it could find the
evidence unaided.

Before seeing downstream outcomes, an independent assessor compares the
old and proposed standards as written. To establish a criterion revision,
identify a proposal the two standards would decide differently if both
were enforced correctly. If the standard stays fixed and the check now
enforces it correctly, record an implementation fix. If the evidence does
not settle the distinction, report that uncertainty.

Run the original and resulting checks on the same unseen proposals, including
sound rules that should still pass. Report four results separately:

1. **What changed?** Did the model revise the standard, fix its enforcement,
   do both or leave both alone? Record any proposed change it declined.
2. **Effect on decisions:** Did the installed change alter which unseen
   proposals passed?
3. **Downstream gain:** On fresh filing tasks, which errors did the change
   prevent, which did it introduce and what useful guidance was lost?
4. **Selectivity:** Did the model leave the sound standard and check alone
   when the cause lay elsewhere?

A model might fix a faulty check yet routinely rewrite sound ones.
It might also propose a better standard but fail to put it into effect.
Even success on all four questions would concern one family of failures,
not sustained autonomous learning across a store. For isolating what a
retained explanation contributes along one causal path, see
[intervening on an explicit theory surface](../theory/retained-theory-intervention-isolates-one-explicit-surface.md)
and [what a learning system gains by retaining a theory](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md).

Every step logs who proposed, diagnosed, selected, and installed the edit.
People can design the trial and independently assess outcomes afterward
without entering the loop; a person who picks the best among several
model-drafted repairs *is* inside it, making the run human-assisted.

## Why the development path matters

The [bootstrap note](../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md)
withholds one kind of operator decision at a time and asks whether the
update still completes. The comparisons above test whether the resulting
edits improve later work. The practical question is how much human judgment
the system saves once we count supervision and cleanup.

The same path carries the Bitter Lesson boundary: a system bootstrapped
from hand-written instructions, types, and checks scales with computation
[only if automated learning eventually outgrows that starting state](../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md),
supplying and revising the task-specific criteria new work demands.

## Current evidence and where rivals disagree

The current evidence record is small and should not be overstated:

- **No end-to-end automated run.** Commonplace reports no completed
  demonstration of sustained autonomous double-loop learning.
- **The Python change-judgment probes.** An original six-session study
  was designed to test one model across two Python change cases but was never run. A
  follow-on design compares one model against human practitioners on a
  single CPython build-default case; three fresh model answers have been
  collected ([comparison record](../reports/retained/python-change-judgment-probe-2026-11-20/comparison/README.md)), while human replies, the independent mixed reading, and a
  second-round case variant remain pending. Even completed, that comparison
  probes stated reasons for one decision, not the downstream effect of an
  admitted edit.
- **The 2026-08-30 revision.** As noted above, the operator selected among
  candidate revisions in that episode, so it is evidence about the
  human-assisted system rather than autonomous judgment.

Rival views enter only where a specific experiment separates their
predictions. Rich Sutton and Khurram Javed argue that forming genuinely new
concepts requires continual weight updates
([Sutton and Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md));
because revising a routing standard need not involve forming a new concept,
passing that first test would not refute their claim. Similarly, the 2026
study
[Harness Evolution Hits a Ceiling](../sources/harness-evolution-ceiling-weight-training.ingest.md)
deferred stalled failures to weight training, yet a stalled run does not by
itself show that the judge failed unless the evidence reaching the proposer
is separated from the evidence visible only to the scorer.

## Where to go next

- [Can fixed-weight AI agents sustain open-ended progress?](./can-fixed-weight-ai-agents-sustain-open-ended-progress.md)
  — what inherited knowledge might add at fixed weights and across model upgrades.
- [Can an LLM Judge Which Changes Are Worth Making?](./can-an-llm-judge-which-changes-are-worth-making.md)
  — how to separate judging the available facts from finding them.
- [Selection-based learning](../theory/definitions/selection-based-learning.md)
  and the [loop checks](../theory/definitions/selection-based-learning-checks.md)
  — the analytical view and tests of the particular mechanism studied here.
- [How can Commonplace bootstrap an autonomous improvement loop?](../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md)
  — how update decisions move from the operator to computation one kind at
  a time, and the removal test that shows a decision has moved.
- [What does a learning system gain by retaining a theory?](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md)
  — counterfactual comparisons for formulated diagnosis, separable premises,
  and cross-job persistence.
