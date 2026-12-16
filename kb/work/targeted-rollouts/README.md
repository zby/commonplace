# Can we learn how to pursue an intellectual target?

**Posed by the operator on 15 December 2026.** Start with a problem the operator wants to solve. Let investigators try different sequences of intellectual moves toward it. Can we recognize worthwhile developments more reliably than promising beginnings? Can we learn from the results which moves to try and which judgments to trust next time?

A **targeted rollout** is a bounded attempt to advance that problem. The operator supplies the target, not a required conclusion or a sequence of steps. A move can be as small as changing an assumption in an example or as large as a full revision of a working copy. A rollout can leave behind a useful distinction, example or better question even if its final conjecture fails.

## Why let a line of inquiry run?

An objection about a [lottery](../../theory/a-remarkable-lottery-result-interests-a-compression-progress-seeker.md) could have been dismissed as a familiar point about conditional probability. Following it led us to ask whether a description can reveal an opportunity to improve an explanation before we know the explanation. That [heuristic](../../theory/unexpected-simplicity-as-a-heuristic-for-compression-progress.md) suggests how to originate research questions by comparing existing knowledge. This history illustrates what an early verdict might miss. It does not show how often a longer investigation pays off.

The operator proposes letting some lines take several partly random steps before they compete for further effort. Investigators can still criticize and redirect their own work. The point is to postpone eliminating a line because its present products look weak. A long report elaborating the first idea is not necessarily a long sequence of discoveries.

## What we want to learn

- **Generation.** Start with many ways to develop a finding, including the random combinations tried in DayDreaming, moves mined from conversations and existing Commonplace operations. A workflow we normally prescribe can instead be an option an investigator chooses. What makes that choice productive?
- **Evaluation.** Try the range of [generation and evaluation moves](moves.md), rather than choosing a favored evaluator in advance. Which judgments anticipate later contributions, which miss them, and which actually help create them? An evaluator that rarely agrees with the rest might find opportunities all the others miss.
- **Selection.** Compare what the effort buys for the target, including intermediate discoveries and the cost of unsuccessful attempts. Distinguish whether a claim is sound, whether further work is promising and whether a product merits permanent retention. How much development before selection helps more than spending the same effort on other beginnings?
- **Learning.** What could a later investigator do differently on another target because of this experience? We normally see later outcomes only for lines we chose to pursue. Occasionally continuing a line the evaluators would have dropped could reveal a systematic blind spot. Agreement with the evaluators that selected the survivors is not independent evidence of improvement.

## Literature search vocabulary

[First search: which methods give a weak beginning time to develop?](literature.md) compares prompt rollouts, local feedback, research ideation and retaining weak branches for later exploration. The first design choice is whether early scores should control continuation, not whether to collect feedback.

Keep [selection-based learning](../../theory/definitions/selection-based-learning.md) as the Commonplace term. Search beyond it. The operator suggested **learning by text optimisation**. Try both *optimisation* and *optimization*, with and without *learning by*, and search *textual optimization*, *prompt optimization*, *reflective prompt evolution*, *textual gradients*, *harness optimization* and *continual learning in token space*. Start with [Yoonho Lee’s essay](../../sources/we-should-take-text-optimization-more-seriously.ingest.md), [GEPA](../../sources/gepa-reflective-prompt-evolution.ingest.md) and [Meta-Harness](../../sources/meta-harness-end-to-end-optimization-of-model-harnesses.ingest.md).

These are search leads, not synonyms. Text optimization names what changes. Selection-based learning asks how a proposed change earns retention for later work. When reading a paper, look for what the system can reject, what survives the run and whether later work benefits. For the separate question of how long to explore before choosing, also search *Monte Carlo rollouts*, *delayed evaluation* and *evolutionary search*.

## Where the work lives

Keep this workshop small: the research question, deliberately selected examples, decisions and interpretations. **All automatically generated rollout material belongs under `kb/workflow-state/data/current/targeted-rollouts/<run-id>/`**, following the [workflow-state contract](../../workflow-state/COLLECTION.md). This includes generated catalogues, sampled moves, candidate findings, working drafts, intermediate branches, evaluations, rejected alternatives, traces and run summaries. Do not create a workshop page or library note per finding. A clean checkout need not contain the runs.

For later comparison, a run should let us recover the target, starting material, budget and actual effort, what happened before each consequential judgment, whose judgment it was, what continued and what it produced. Keep the distinction between an untried alternative and a tried failure. No file format or automatic cleanup policy is settled. A move that normally edits the library needs an isolated working copy and a way to keep its outputs in run state before it can be used here. Adoption into the live KB is a separate decision.

## Where to resume

The next decision is an operator target and a bounded first comparison. For example, [how would a system discover that its own division of work is wrong?](../findings-and-theory/clarifying-co-evolution.md) Prior [findings trials](../findings-and-theory/two-hour-conclusions.md) warn against substituting organization of findings for developing the original ideas. The conversation inquiry separately asks what judgments dialogue might elicit. Neither needs to be settled before trying a targeted rollout.

Close when we can recommend how to allocate exploration and evaluation for a stated class of targets, or explain why the evidence does not justify changing ordinary investigation. Identify what, if anything, transferred to another problem. This is a research workshop, not authorization to run experiments, build a controller, change standing workflows or promote generated material.
