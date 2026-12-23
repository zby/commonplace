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

## Progressive checks: promise and realized quality

**Operator direction, 23 December 2026.** The current gap in our methodology is choosing which ideas to develop further, not a shortage of ideas. Agents produce many, and we expect some to be good. This is a gap in the present methods, not the main problem of the whole research program. Monte Carlo search could branch widely, but it needs controls against combinatorial explosion, and those controls depend on checking quality. The operator suggests a progressive check that rejects ideas for different reasons at different places in the tree, perhaps with separate approximations for an idea's *promise* and for the quality of a *realized explanation*. The operator expects suitable algorithms to exist already. Our work would be mostly to find the right one and substitute judgments for its scores.

The rest of this section is an agent's proposal, not yet adopted.

- **Change the evidence with depth, not just the strictness.** Early, close only duplicates and ideas with a demonstrable fatal flaw; vagueness is normal. Later, ask what the last round of development gained. At the end, criticize the explanation in full. A later check earns its cost by using something development made visible, such as a worked example, a prediction or an attempted use. Otherwise it repeats the earlier opinion, which is [UPA's objection](literature.md#start-with-these-contrasts) to longer rollouts.
- **Treat promise as a forecast.** Before allocating more effort, record how the evaluator expects the finished explanation to be judged. Compare the forecast with the later verdict. Low promise sets a branch aside; it does not refute the idea.
- **Share results between branches.** Merge branches that reach the same idea. Let a counterexample close every branch that depends on the refuted claim, and reopen them if the counterexample fails.
- **Test the final judge first.** A forecast is only as good as the verdict it predicts. Give a judge older notes as first written, without their later history, and ask which would prove useful. Compare its ranking with whether later work relied on them, corrected them or dropped them. That history is imperfect evidence: some notes were used because the operator favoured them, and the judge may recognize a note. A judge that does no better than chance would be a reason not to build a search on it yet.

### How promising must an idea be?

**Operator direction, 23 December 2026.** Expected-value calculations could frame this choice even though we won't know most of the inputs. The calculation below is an agent's sketch. Its basic rule is a case of [Elkan's threshold for decisions with unequal error costs](../../sources/elkan-foundations-of-cost-sensitive-learning.ingest.md). The learning term and the application to ideas are ours.

Suppose developing an idea costs *C*, a success is worth *V*, and a failure does no further harm. Measure both in the same unit, such as days of work. Then it is worth developing when its chance of success is above ***C* ÷ *V***. If a trial takes one day and a success would save ten, the line is 10%. Near that line about nine ideas in ten will fail, and developing them is still the right policy. [Aiming for zero failures ignores what caution costs us](../../theory/aiming-for-zero-failures-ignores-what-caution-costs-us.md); that note lists the assumptions this calculation needs.

- **What we learn lowers the line.** If we expect the result to teach us something worth *L*, whether or not the idea works, the line becomes (*C* − *L*) ÷ *V*. Count only what could [change a later choice](../../sources/russell-wefald-principles-of-metareasoning.ingest.md). *L* shrinks as earlier trials answer the same question.
- **Limited effort raises it.** *C* must include the value of what we would otherwise have done. Count that value once: not again as a loss from turning the idea down. When we can't develop every idea above the line, compare what each is expected to return for its cost.
- **Rough ranges can be enough.** If a trial costs one day and a success is worth between 5 and 20, the line lies between 20% and 5%. An idea with an even chance is worth developing anywhere in that range. Only ideas whose estimated chance falls near the line need better numbers.

**The same arithmetic can judge an early check.** Suppose a check costs *c* and wrongly stops some good ideas. Compared with developing everything, it pays when the development it saves on bad ideas is worth more than the good ideas it loses plus its own cost.

For example, take 100 ideas, of which 10 are good. Each costs one day to develop, each success is worth ten, and each check costs 0.05 days. Developing everything only breaks even.

| Check | Good ideas kept | Bad ideas kept | Net gain |
|---|---|---|---|
| Lenient | 9 of 10 | 45 of 90 | 31 days |
| Strict | 5 of 10 | 18 of 90 | 22 days |

The strict check picks a better mix of ideas and still does worse, because it loses four more good ones. The numbers are invented. They show why an early check should be judged by the good ideas it loses as well as the bad ones it stops.

**This is a rule for trying ideas, not for adopting them.** A failed trial can end with the effort spent. A wrong explanation accepted into the KB can mislead later work, so adoption needs a stricter standard. [McKenzie's essay on accepting some fraud](../../sources/optimal-amount-of-fraud-is-non-zero.ingest.md) makes the broader case against aiming for no failures.

**What this does not settle.** The chance of success is itself a judgment, and the formula is no better than that judgment. A judge can rank ideas well and still give poor probabilities, so its scores need checking against outcomes before we compare them with the line. We rarely know *V* in advance, and a few ideas may be worth far more than the rest. The sum also treats ideas as separate, although two similar ones may be worth little more than one. [We usually don't see what rejected ideas would have done](../../theory/a-complete-record-of-our-choices-can-hide-good-ideas-we-rejected.md), so measuring how many good ideas a check loses means developing some of those it stops.

[Which algorithms could we adapt?](literature.md#which-algorithms-could-we-adapt) lists candidates and the judgment each would need. The test of the judge needs no search machinery, so it could come before the first comparison below. Neither is authorized here.

## Where to resume

The next decision is an operator target and a bounded first comparison. For example, [how would a system discover that its own division of work is wrong?](../findings-and-theory/clarifying-co-evolution.md) Prior [findings trials](../findings-and-theory/two-hour-conclusions.md) warn against substituting organization of findings for developing the original ideas. The conversation inquiry separately asks what judgments dialogue might elicit. Neither needs to be settled before trying a targeted rollout.

Close when we can recommend how to allocate exploration and evaluation for a stated class of targets, or explain why the evidence does not justify changing ordinary investigation. Identify what, if anything, transferred to another problem. This is a research workshop, not authorization to run experiments, build a controller, change standing workflows or promote generated material.
