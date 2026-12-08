---
description: "A search controller should be evaluated by the branches and probes it routes into stronger evaluation, not by treating every provisional judgment as an acceptance claim"
type: types/note.md
traits: [title-as-claim]
tags: [evaluation, self-improving-systems, improvement-loop, learning-theory, goal-prioritization]
connected: "2026-08-30"
---

# A search controller is tested by what it brings to stronger evaluation

A search controller decides which branches or probes receive further work. It
does not itself establish that those branches are correct or worth adopting.
Its evaluation should therefore follow what it routes into stronger evaluation.

A useful controller brings forward branches that later produce valuable
candidates, discriminating evidence, informative failures, or improved
recovery. A false lead does not individually refute it, just as one successful
branch does not establish it. The comparison concerns the distribution of
consequences produced by its routing decisions.

The controller can be compared with alternatives under matched tasks,
resources, and downstream evaluation. This does not require knowing the best
branch in the full counterfactual search space, which is normally unavailable
in the open-ended setting.

In a [noisy function-estimation experiment](../sources/can-in-context-learning-support-intrinsic-curiosity.ingest.md),
the researchers gave each policy’s observations to the same Bayesian predictor.
As one policy learned to select more surprising observations, its reward rose,
but the predictor assigned lower likelihood to held-out function values.
The comparison tests what the selected observations contribute to prediction,
not whether they change a later decision.

In that experiment the policy chooses where to measure. A Commonplace agent
might instead choose what comparison to run. Suppose an agent credits a new
retrieval rule for finding the right source. A reviewer notices that the task
prompt named the source: the agent could have found it without the rule.
The reviewer writes the objection and a proposed test in the note: remove the
source name from the prompt, then compare how often fresh agents find the
source with the rule enabled and disabled, keeping the search budget fixed.
A later agent inherits both the comparison and the reason to run it. Saving
the note makes the test available; it does not show that the later agent ran
a better investigation than it would have without the note.

Two refinements follow from the decision-theoretic account of the value of
computation ([Russell and Wefald](../sources/russell-wefald-principles-of-metareasoning.ingest.md)).
A routed branch or probe earns credit only when it changes a later
decision; one that raises confidence without changing a choice brings
nothing forward and still costs what it cost. And where two controllers'
costs differ materially, as they often do when controllers run unattended,
the matched-resources comparison can be joined by one on net value, benefit
minus cost on one scale, reported across a range of exchange rates rather
than at one assumed rate. Matched-resources comparison stays valid in every
regime; the net-value form is an added option, not a replacement, and it
needs cost per controller run to be recorded.

## Scope

- Stronger evaluation may be immediate, delayed, empirical, or formal. The
  claim does not select one evaluator.
- Search-controller quality does not establish that any accepted result was
  adequately warranted; acceptance remains a separate judgment.

---

Relevant Notes:

- [Lightweight search control allocates further search without licensing adoption](./lightweight-search-control-does-not-license-adoption.md) — grounds: supplies the limited-authority controller whose output is being evaluated
- [Open-ended improvement must allocate search before decisive evaluation is available](./open-ended-improvement-allocates-search-before-evaluation.md) — grounds: explains why comparison cannot assume exhaustive evaluation of every branch
- [Backtracking keeps lightweight search control provisional](./backtracking-keeps-lightweight-search-control-provisional.md) — mechanism: explains how a mistaken branch can still improve recovery while remaining provisional
- [A failure explanation becomes search control only when it changes a later branch decision](./failure-explanation-changes-later-branch-decisions.md) — mechanism: identifies when an informative failure actually changes subsequent routing
- [Diagnostic richness constrains outer-loop learning quality](./diagnostic-richness-constrains-outer-loop-learning-quality.md) — grounds: explains why inspectable evidence and failures are valuable downstream consequences apart from acceptance
- [An experiment identifies only the contrast it actually runs](./an-experiment-identifies-only-the-contrast-it-actually-runs.md) — grounds: limits controller attribution to comparisons that vary the controller rather than a larger treatment bundle
- [Principles of Metareasoning (Russell and Wefald, 1991)](../sources/russell-wefald-principles-of-metareasoning.ingest.md) — evidenced-by: the net-value rule (credit only for a changed decision, every computation pays its cost) and the exchange-rate sweep for controllers of unequal cost
