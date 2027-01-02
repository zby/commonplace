---
description: "How to choose between occasional decisive checks, correct inherited mistakes and adapt rollout search when outcomes lack a reliable numerical value."
type: types/note.md
traits: [has-comparison, has-external-sources]
connected: "2026-12-24"
tags: [evaluation, improvement-loop, self-improving-systems, learning-theory, continual-learning, robust-comparison]
---

# When can improvements accumulate if verification is scarce?

**Under what conditions can fallible judgment support cumulative improvement when decisive verification is scarce?**

A check is decisive for a particular question. We can settle whether a quoted sentence occurs in a cited edition. It takes more work to tell whether the passage supports the claim. We may have to wait for readers to use a series of revised notes before we can tell whether the revisions helped them make better decisions.

## What has to accumulate?

Suppose a reviewer repeatedly favors shorter notes. Early revisions remove repetition. Later ones remove qualifications that mattered only in unusual cases. Each revision wins against its predecessor. Would the latest version still win against the original on the cases that made those qualifications worth writing?

The reviewer can count words on every pass but rarely sees a reader encounter an exception. That difference might explain [why brevity gains more from selection than accuracy does](../weakly-discriminated-qualities-tend-to-be-underselected.md). To explain an actual decline in accuracy, we also need to know why the proposed cuts repeatedly remove qualifications that matter.

[Judging one unfamiliar claim](./can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md) is part of the problem. Across a sequence, later work must [preserve or build on earlier gains](../improvements-can-accumulate-without-compounding.md). A mistaken judgment can also persist twice: in the edited note and in a review rule that future editors apply to other notes. What evidence would lead us to correct both?

## What can we decide between checks?

One tentative answer starts with [local comparison](../generate-and-test-learning-needs-only-a-local-comparison.md). We can ask whether to keep this revision rather than its predecessor without ranking every possible note. An [on-balance judgment](../on-balance-judgment-with-an-llm.md) traces the consequences of the alternatives, identifies the difference that decides the choice and says what would defeat that reason.

Several mathematical frameworks make different parts of that judgment explicit. Suppose we compare reading time, time spent looking up omitted material and errors in readers’ decisions.

| Framework | What would warrant preferring the revision? |
|---|---|
| Pareto dominance | It improves at least one outcome and worsens none. |
| [Dominance cones](../a-dominance-cone-can-allow-some-offsets-but-not-others.md) | If the two uses of time draw on the same budget, a reading-time saving can cover extra lookup time. We can still forbid trading more errors for time saved. |
| [Necessary preference](../necessary-preference-can-guide-improvement-without-a-global-measure.md) | Every valuation compatible with the purpose rates the revision at least as highly, and some rate it higher. If defensible valuations disagree, which trade-off divides them? |
| [Outranking with a veto](../a-veto-can-block-outranking-without-deciding-the-reverse.md) | Enough criteria support the revision and no loss triggers a veto. A strict preference also requires that the reverse comparison fail. |

These rules address disagreements about what counts as better. They leave a separate uncertainty: did readers actually make more errors? When would resolving that uncertainty settle the choice, and when would we still disagree about the trade-off?

## What survives without a numerical value function?

Consider a rollout: follow a line of inquiry for several steps before judging its promise. Monte Carlo estimation of a move’s expected return averages numerical returns from sampled continuations. A decisive check and a meaningful average are different resources. We can average reading times without settling whether a note improved. We can decisively expose a missing qualification in one case without knowing how to value that loss against time saved elsewhere.

Could we still sample diverse continuations, delay selection and compare what each attempt made possible? A pairwise tournament could choose a line to continue. Even a reliably estimated win rate against a specified set of rivals would tell us how often it wins, not how much a rare breakthrough is worth. What should replace the mean return when deciding which earlier moves to try again, and how much effort to give them?

## What would occasional checks need to do?

- **Selection and calibration.** Which reasons given before a check predict later success? Can we distinguish [consistent preferences from useful ones](./can-pairwise-comparison-harden-soft-oracles.md)?
- **Where to spend checks.** When should we [send the most promising line for stronger evaluation](../a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md), and when should we continue a rejected line to discover what the judge systematically misses?
- **Diagnosis.** A reader made the wrong decision. What [evidence would distinguish possible causes](../diagnostic-richness-constrains-outer-loop-learning-quality.md)? Did the editor cut the exception, or did the reader miss it even in the original?
- **Correction.** If the cut caused the error, can we [return to an earlier version and try a different edit](../backtracking-keeps-lightweight-search-control-provisional.md)? Which later changes depended on the defeated reason, and which gains can we keep?
- **New checks.** Can a costly investigation leave behind a cheaper test? Does it [catch a known regression or cover a new class of errors](../oracle-accumulation-improves-the-selection-environment.md)?

A useful comparison would give two review processes the same budget for decisive checks. One corrects only the notes that fail. The other also revises the reasons it uses to select future edits. On fresh cases, does the second preserve more of the earlier gains, or merely get better at passing the checks it has already seen?

## Further reading: Inquiring Lines

These secondary analyses are leads to primary studies, not evidence that any approach yields cumulative improvement.

- **Verification.** Can we [make an open-ended task easier to check](https://inquiringlines.com/inquiring-lines/what-distinguishes-verifiable-ai-research-domains-from-open-ended-scientific-que/)? What would [a scientific discovery score](https://inquiringlines.com/inquiring-lines/can-scoring-functions-alone-constitute-verification-of-scientific-discovery/) still leave unsettled?
- **Calibration.** If we [weaken the verifier](https://inquiringlines.com/inquiring-lines/does-weakening-a-verifier-reduce-self-improvement-frequency-measurably/), do we accept more changes but improve less often? Which [outside signals](https://inquiringlines.com/inquiring-lines/what-external-signals-make-self-improvement-loops-bounded-rather-than-circular/) could reveal the difference?
- **Search.** When does [autonomous optimization](https://inquiringlines.com/notes/domain-suitability-for-autoresearch-requires-four-properties-immediate-scalar-me/) need an immediate numerical score? What feedback do [pairwise self-judgment](https://inquiringlines.com/notes/verifier-free-rl-is-converging-on-three-substitutable-patterns-pairwise-self-jud/) and [Monte Carlo tree search](https://inquiringlines.com/notes/mcts-integration-enables-llm-self-improvement-without-annotations-by-replacing-h/) still require?
- **Retention.** Under [noisy evaluation](https://inquiringlines.com/notes/harness-evolution-under-noisy-verifier-fitness-lets-a-variant-enter-the-archive/), should we require stronger evidence to let a variant guide future search than to keep it for another trial?
- **Changing criteria.** If we [revise the objective](https://inquiringlines.com/notes/fixed-objective-functions-are-imperfect-proxies-for-grand-scientific-challenges/) or [improve the evaluator alongside the agent](https://inquiringlines.com/notes/co-evolving-the-evaluator-with-the-agent-extends-recursive-self-improvement-to-h/), how can we compare gains across the change?
