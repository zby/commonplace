---
description: "Javed and Sutton explain when tracking can beat a fixed approximation and why a benchmark for bounded agents should specify which resource is scarce."
source: https://openreview.net/pdf?id=Sv7DazuCn8
captured: "2026-12-04"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 89d301e7d7c437e61eb746d719b52a818ebd0086b4f263c897bc2dea2b5d7a64
ingested: "2026-12-04"
type: types/ingest-report.md
domains: [big-world-hypothesis, tracking, temporal-coherence, resource-bounded-reinforcement-learning]
tags: [continual-learning, learning-theory]
learning_claims: true
---

# Ingest: The Big World Hypothesis and its Ramifications for Artificial Intelligence

## Classification

Khurram Javed and Richard S. Sutton, reinforcement learning researchers at Amii and the University of Alberta, make a research argument from prior studies, including work they coauthored. The [paper](https://openreview.net/pdf?id=Sv7DazuCn8) reports no new experiment.

## Summary

A world is big relative to an agent when the agent cannot fully observe it or represent optimal decisions for every state. Javed and Sutton propose studying problems with these limits, not assuming every problem has them. More compute need not remove the limits: it can also buy finer sensors or more capable opponents. When nearby experiences call for similar knowledge, a bounded agent can track what matters now rather than fit one permanent approximation. The authors propose testing such agents by limiting resources in a manageable environment instead of building ever larger environments. Which resource is limited matters: under a per-step compute cap, cheaper learning updates can buy a larger model.

## Contribution assessment (our opinion)

The strongest contribution is a benchmark design decision: the same environment can test quite different learning problems depending on what the agent can afford. The authors credit earlier work for the premise. Their synthesis makes a consequence testable: with the environment and per-step budget fixed, the most accurate update for a model of a given size need not produce the best agent. The cited results give that comparison practical weight; they do not establish how often real decisions require continual adaptation.

## Quotes

> The big world hypothesis says that for many learning problems, the world is multiple orders of magnitude larger than the agent. The agent neither fully perceives the state of the world nor can it learn the correct value or optimal action for each state. It has to rely on approximate solutions to achieve its goals. In this paper, we make a case for embracing the big world hypothesis. We argue that even as computational resources grow, the big world hypothesis remains relevant.
> --- `kb/sources/.snapshots/big-world-hypothesis.md:29-33` @ `sha256:89d301e7d7c437e61eb746d719b52a818ebd0086b4f263c897bc2dea2b5d7a64` — Abstract

> if the agent does not have the resources to learn and retain everything important about the world simultaneously, it can learn aspects that are important for decision-making at the current time and discard them when they are no longer useful by learning continually.
> --- `kb/sources/.snapshots/big-world-hypothesis.md:143-146` @ `sha256:89d301e7d7c437e61eb746d719b52a818ebd0086b4f263c897bc2dea2b5d7a64` — Section 4.1, Online continual learning in big worlds

> Learning things when they are needed and discarding them when they are not is sometimes called tracking.
> --- `kb/sources/.snapshots/big-world-hypothesis.md:149-150` @ `sha256:89d301e7d7c437e61eb746d719b52a818ebd0086b4f263c897bc2dea2b5d7a64` — Section 4.1, Tracking definition

> A key requirement or tracking to be effective is temporal coherence. Temporal coherence means that parts of the world the agent experiences from one step to the next are correlated.
> --- `kb/sources/.snapshots/big-world-hypothesis.md:152-154` @ `sha256:89d301e7d7c437e61eb746d719b52a818ebd0086b4f263c897bc2dea2b5d7a64` — Section 4.1, Temporal coherence

## Connections Found

The paper supplies a premise for [Sutton and Javed's interview about why AI models stop learning](./sutton-javed-why-ai-models-stop-learning.ingest.md): even in a stationary world, what a bounded agent needs to know can change as it moves through that world. The interview argues further that forming new concepts requires updating weights. The reason to keep adapting does not establish where updates must occur.

Relative to the KB's bounded-capacity and decomposability cluster, the paper acts as a **contrasting response on a shared premise**. It offers one open-environment reason why capacity remains smaller than the target even as compute grows (sensors and other agents scale too), and answers that deficit with **tracking and forgetting** under temporal coherence rather than durable block-and-interface summaries or sparse-change retention. It does not supply the only reason budgets bind — closed formal domains and large artifacts can still exceed working-set budgets — nor does it test decomposability.

- [An inspector reading less than an artifact needs non-reading warrant for the rest](../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — compares-with: shared bounded-capacity premise (larger budgets shift granularity without eliminating the limit), contrasting static non-reading warrant (block-and-interface partitions or probabilistic sampling) against online tracking under temporal coherence
- [Ingest: The Architecture of Complexity (Simon, 1962)](./herbert-simon-architecture-of-complexity.ingest.md) — compares-with: Simon's "empty world hypothesis" (weak cross-subsystem interaction permits compact aggregate description) against Javed and Sutton's big world hypothesis (persistent capacity deficit pushes toward tracking and forgetting)
- [Localized retention pays when sparse changes have bounded impact in a matching decomposition](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md) — compares-with: durable localized revision under sparse change in a matching decomposition (change locality) against capacity-forced forgetting and tracking under temporal coherence (temporal locality)

## Learning Claims (our opinion)

Tracking means learning from successive experiences and relinquishing knowledge that is no longer useful. It helps when recent experience predicts what the next decisions will require. The authors cite comparisons with fixed solutions in partially observable environments as evidence of improved later action there. On this account, forgetting can contribute to learning rather than mark its failure; the test is what the freed capacity buys on subsequent decisions.

Tracking does not by itself establish a [theory builder](../theory/definitions/theory-builder.md). The learned approximation guides action, but the paper identifies no stated claim that the agent consults. Nor does it describe criticism directed at what such a claim says. Updates carry into subsequent decisions within the stream; that is iteration of learning, not evidence that a retained criticism shapes the next update. Persistence across runs or transfer to a different problem is not established.

## Extractable Value

1. **Test whether recent use predicts the next need.** For a KB agent with limited context, compare a changing set of notes with a fixed set of the same size on the same tasks. Repeat with task order shuffled: a gain specific to the original order would support tracking rather than a generally better choice of notes. This tests what to load, not what to delete from the library. [experiment]
2. **Compare agents at the budget that binds.** In the cited Arcade Learning Environment study with tiny recurrent networks, a cheaper approximate update funded a larger network under the same per-step computation and beat a costlier exact update. That is a comparison of update and network size together, not a benefit of approximation at fixed size. A KB comparison under a time limit should likewise count the work spent choosing context against the time left to use it. [experiment]

## Limitations (our opinion)

Planning improved a trained Go system, but that result does not distinguish an unrepresentable value function from one not yet learned. Lower language-model losses at larger sizes likewise do not rule out a compact solution. These observations motivate studying bounded agents; they do not identify which tasks require tracking. Nor does equal per-step computation guarantee equal memory, bandwidth, or energy use. As with [learning inside a fixed decomposition](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), the recurrent-network comparison does not rank alternative memory designs or show that the result survives a different bottleneck.

## Recommended Next Action

Run a fixed-context-budget comparison of recent-use versus fixed note selection on a recurring KB task sequence, using shuffled task order as the control for temporal coherence.
