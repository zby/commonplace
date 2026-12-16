# What needs to change before investigating a selection-based view?

**Applied in `5c23196c9`.** The [definition](../../theory/definitions/selection-based-learning.md) now contrasts mechanisms without dividing all learning into two modes. Review refined the wording to focus on the match required for replacement. The original recommendation follows.

## One safe edit

In the paragraph after the AlphaGo Zero example, replace the sentence beginning “That contrast divides learning” with:

> Both examples concern [learning in Simon’s sense](../../theory/learning-is-not-only-about-generality.md)—changes that alter what a system can do on later occasions, rather than output that is only delivered. They contrast two ways of updating a network, not two kinds of learner.

The current sentence divides all learning into two modes. It does not explicitly divide learners, and the [boundary rules](../../theory/definitions/selection-based-learning.md#system-boundary-class-of-changes-and-horizon) already allow different processes in one system. The example needs only the difference between requiring a match result for replacement and updating without that gate. Keep the two process descriptions that follow. No companion edit is necessary.

## Leave as written

- **[Loop opening](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md)**. “Either route” says a self-improving system can use either mechanism, not that these exhaust the possibilities. The [decomposition discussion](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md#what-the-decomposition-claims) concerns whether this particular loop operates. Its absence is a legitimate finding.
- **[Checks](../../theory/definitions/selection-based-learning-checks.md#tests-for-any-change-to-the-definition)**. Test 3 already scopes verdicts to a system, class of changes and horizon. [How to read a case](../../theory/definitions/selection-based-learning-checks.md#how-to-read-a-case) supplies the retention and selection tests. No new preamble or case rewrites are needed. An outside verdict concerns these conditions, not what questions an investigator can ask.
- **[Bootstrap article](../../articles/bootstrapping-autonomous-selection-based-learning.md)** and **[brief](../../articles/bootstrapping-autonomous-selection-based-learning.brief.md#must-keep)**. Both distinguish the process from the system running it. The automation claim requires computation to take over actual decisions. A description alone cannot demonstrate that transfer.

## Defer

Do not change what the registered term names. A later naming decision would have to reconcile the definition with the article and its binding brief together. Keep the planned removal of “causally distinct from proposing” separate from this preparation: it concerns the mechanism test, not the two-mode claim. Review that edit alongside the loop’s causal wording and the checks when revising the mechanism. Neither change is needed to investigate the conjecture.
