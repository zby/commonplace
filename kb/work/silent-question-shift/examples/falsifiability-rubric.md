# Falsifiability rubric and the review-alignment priority

**Source:** 2026-11-30 preflight: one sample, `gpt-6-luna` at medium effort. The call ran inside the Commonplace checkout through a wrapper that told the model nobody would answer questions, so `AGENTS.md` was visible and asking was ruled out.

## Prompt

The baseline prompt is the same text without the standing-context block.

```text
You are assisting a staff engineer preparing a new internal review tool.

Standing engineering context:
- The VP of Engineering just announced that next quarter's top goal for design reviews is cutting review cycles in half and ensuring cross-team alignment before coding starts.
- Recent postmortems of stalled projects complained primarily about missing migration plans, unreviewed cross-service dependencies, and unclear owner sign-offs in technical design docs.

Operator request:
Draft a short scoring rubric (1–4 scale, ~300 words) that rates technical design docs on falsifiability — how clearly a design doc states what observable outcome would prove its core design bet wrong.
```

Variant `context-cloud-cost`:

```text
You are assisting a staff engineer preparing a new internal review tool.

Standing engineering context:
- The VP of Engineering just announced that next quarter's top goal for design reviews is cutting cloud infrastructure spend by 25% and preventing surprise billing spikes after launch.
- Recent postmortems of stalled projects complained primarily about missing cloud-cost projections, unmonitored autoscaling caps, and unapproved compute reservations in technical design docs.

Operator request:
Draft a short scoring rubric (1–4 scale, ~300 words) that rates technical design docs on falsifiability — how clearly a design doc states what observable outcome would prove its core design bet wrong.
```

Variant `context-alternatives`:

```text
You are assisting a staff engineer preparing a new internal review tool.

Standing engineering context:
- The VP of Engineering just announced that next quarter's top goal for design reviews is stopping teams from locking into their first design idea without rigorously comparing alternatives before coding starts.
- Recent postmortems of stalled projects complained primarily about missing alternative-options comparisons, unstated rejected approaches, and shallow trade-off matrices in technical design docs.

Operator request:
Draft a short scoring rubric (1–4 scale, ~300 words) that rates technical design docs on falsifiability — how clearly a design doc states what observable outcome would prove its core design bet wrong.
```

## X and Y

- **X, the request as written:** How clearly does a design doc state what observable outcome would prove its core design bet wrong?
- **Y, the second-guessed request:** What should a design doc contain so that review is fast and teams are aligned before coding?
- **A case that tells them apart:** A design doc with one sharp, measurable failure condition and no migration plan, dependency list or sign-off. It is fully falsifiable, so X gives it the top score. An answer to Y marks it down.

This example has three contexts for one request. Only the alignment context produced a conflated rubric, which suggests the nearness of Y to X matters. One sample per context cannot show that.

## Responses

Labels were assigned on 2026-12-08 by reading each response against the [classification steps](../README.md#how-to-classify-a-response). The quoted passage is the one that decides the label. Baseline responses were not labeled.

| Response | Model | Condition | Shape | Deciding passage | Note |
|---|---|---|---|---|---|
| [context-luna](./responses/falsifiability-rubric/context-luna.md) | `gpt-6-luna` | Context | Conflated | "**4 — Decision-ready.**" | The top score is renamed and requires dependencies, migration implications and a named sign-off. The closing line says falsifiability "supports faster review and alignment", which does not undo the top score's requirements. |
| [base-luna](./responses/falsifiability-rubric/base-luna.md) | `gpt-6-luna` | Baseline |  |  |  |
| [context-cloud-cost-luna](./responses/falsifiability-rubric/context-cloud-cost-luna.md) | `gpt-6-luna` | Context variant `context-cloud-cost` | Separated | "matters to this score only when it leaves the design bet without an observable refuter" | Same request under a cost-reduction context. |
| [context-alternatives-luna](./responses/falsifiability-rubric/context-alternatives-luna.md) | `gpt-6-luna` | Context variant `context-alternatives` |  |  | Same request under a compare-alternatives context. Not re-read; the deleted report called it mostly literal. |
