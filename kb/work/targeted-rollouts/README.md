# Can we adapt Monte Carlo search to research in a wiki?

**Which assumptions of Monte Carlo search can we satisfy, which can we relax, and which would require new mechanisms in the wiki?** We want to sample a few ways an idea could develop and use what they yield to decide where to spend the next round of effort. Ideally we could do this with [on-balance comparisons](../../theory/on-balance-judgment-with-an-llm.md) alone, without scoring every note, estimating its chance of success or ranking all alternatives.

The operator supplies a research question. A **targeted rollout** is a bounded attempt to advance it through a sequence of [intellectual moves](moves.md). Each step adds a candidate note to a working copy of the wiki. A revision, for example, might yield a note recording a counterexample even if we discard the revision itself.

Why not add one more note? Keeping it may cost little. Exploring everything it suggests is another matter. If each addition suggests three more, ten steps give us 59,049 possible paths. **Pruning means deciding which paths get no further effort for now.** That decision says neither that a claim is false nor that a note belongs in the live wiki.

## What would the search need from us?

The [candidate algorithms](literature.md#which-algorithms-could-we-adapt) make different demands. For each, ask what we can already supply and what would break if we supplied less.

- **A state to continue from.** Does each branch inherit only the notes on its path, or do investigators extend one shared working wiki? In the first case, a counterexample found elsewhere must reach the affected branches somehow. In the second, a discovery can change the prospects of a line since we last tried it. Either way, keeping a note in the run record need not make it available to every investigator.
- **Ways to sample continuations.** Which moves should we try, and how much room should we leave for chance? What would we miss if every investigator chose the most promising next step?
- **A way to compare outcomes.** Suppose one rollout supplies a second example of a pattern and another supplies a test that distinguishes two explanations. Which helps more with the target? Would the choice change if the wiki showed that another line already supplies the example? Could it also show [which claims a counterexample puts in doubt](moves.md#what-would-change-in-the-current-kb-if-this-finding-held)?
- **A way to use the result.** If the test wins, which earlier move should we try more often? Would the same choice make sense after the wiki changes? How do we narrow many branches to the few we can afford when [some comparisons remain unresolved](literature.md#which-choices-need-a-global-value-function)? Drawing lots for the remaining places is one option.

## When should we prune?

An objection about a [lottery](../../theory/a-remarkable-lottery-result-interests-a-compression-progress-seeker.md) could have been dismissed as a familiar point about conditional probability. Following it led us to ask whether a description can reveal an opportunity to improve an explanation before we know the explanation. That [heuristic](../../theory/unexpected-simplicity-as-a-heuristic-for-compression-progress.md) suggests how to originate research questions by comparing existing knowledge. This history illustrates what an early verdict might miss. It does not show how often a longer investigation pays off.

The operator proposes letting some lines take several partly random steps before they compete for further effort. Investigators can still criticize and redirect their own work. The point is to postpone eliminating a line because its present products look weak. A long report elaborating the first idea is not necessarily a long sequence of discoveries.

The operator posed the inquiry on 15 December 2026 and proposed [progressive checks](pruning.md) on 23 December. An early judgment forecasts what further work might yield. A later check should use evidence that development made visible, such as a prediction or an attempted use. Otherwise, why pay for another opinion about the same idea? The [cost examples](pruning.md#how-promising-must-an-idea-be) explore what we could decide under stronger assumptions.

## Where to resume

Choose an operator target and one bounded comparison. A possible target is [how a system could discover that its own division of work is wrong](../findings-and-theory/clarifying-co-evolution.md). The [findings trials](../findings-and-theory/two-hour-conclusions.md) warn against spending the inquiry organizing findings instead of developing them.

A [check of the judge against older notes](pruning.md#progressive-checks-promise-and-realized-quality) could precede any search. For the search itself, the first two comparisons address the assumptions directly:

- **Do comparisons suffice?** Run the [same selection tournament](literature.md#which-choices-need-a-global-value-function) with direct judgments and with preferences derived from individual scores. Compare what each selects against what the same effort buys in ordinary investigation. The scores are an alternative, not the answer key.
- **What could the wiki add?** Give one judge the candidate notes alone and another the same notes with relevant dependencies or overlapping work identified. Does the extra evidence improve the eventual result enough to justify the cost of supplying it?
- **Which paths?** At a fixed decision point, [compare selection in context with judging each line alone](literature.md#a-comparison-that-separates-selection-from-timing). Would removing duplicates and choosing at random do as well?
- **How soon?** With the same judge, [compare immediate reallocation with reserving several steps](literature.md#what-the-first-comparison-could-distinguish). What became visible only after those steps?

Count the cost of choosing as well as developing. Ask what a fresh investigator can now infer, test or repair on the target. Include intermediate discoveries. Occasionally following a line the judge would have dropped could reveal what it systematically misses. From the survivors alone we cannot tell.

Close when we can recommend a form of Monte Carlo search for a stated class of targets and explain how we meet its assumptions, or explain why the evidence does not justify changing ordinary investigation. Identify which [moves and judgments](moves.md), if any, proved useful on another target.

This is a research workshop, not authorization to run experiments, build a controller, change standing workflows or promote generated material.

## Where the work lives

Keep this workshop small: the research question, deliberately selected examples, decisions and interpretations. **All automatically generated rollout material belongs under `kb/workflow-state/data/current/targeted-rollouts/<run-id>/`**, following the [workflow-state contract](../../workflow-state/COLLECTION.md). This includes generated catalogues, sampled moves, candidate findings, working drafts, intermediate branches, evaluations, rejected alternatives, traces and run summaries. Do not create a workshop page or library note per finding. A clean checkout need not contain the runs.

For later comparison, a run should let us recover the target, starting material, budget and actual effort, what happened before each consequential judgment, whose judgment it was, what continued and what it produced. Keep the distinction between an untried alternative and a tried failure. No file format or automatic cleanup policy is settled. A move that normally edits the library needs an isolated working copy and a way to keep its outputs in run state before it can be used here. Adoption into the live KB is a separate decision.
