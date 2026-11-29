---
description: "Curated head for the context-engineering tag — getting the right knowledge into a bounded LLM context at the right time: routing, loading, scoping, context budgets, scheduling, and what to retain for later loading"
type: types/tag-readme.md
---

# Context engineering

This tag gathers work on getting the right knowledge into a bounded LLM context at the right time: routing and retrieval, loading and prompt assembly, scoping, context budgets and degradation, scheduling work across context windows, and deciding what to store so it can be loaded later. The defining note is [context engineering](../theory/definitions/context-engineering.md), which names routing, loading, scoping, and maintenance as the operational core. Members span `kb/theory/`, reference proposals for write-context assembly, and system analyses in `kb/agentic-systems/`. Nearby but different: [agent-memory](./agent-memory-README.md) covers what an agent retains across sessions and under what authority; a note belongs here when its question is how knowledge reaches a bounded call, whether or not it was retained as memory. This head is selective; use a scoped tag search for full membership.

## Core Claims

- [Context engineering](../theory/definitions/context-engineering.md) - the definition: the discipline of designing systems around bounded-context calls, with routing, loading, scoping, and maintenance as its core
- [Context efficiency is the central design concern in agent systems](../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md) - why context is the scarce resource, and why per-window degradation binds before token cost
- [Context isolation for focus conflicts with global prioritization](../theory/context-isolation-for-focus-conflicts-with-global-prioritization.md) - why scoping context for per-window focus removes the live comparison set global prioritization requires, forcing a narrow-deep execution versus wide-shallow triage split
- [Design for the first-time human, except on access cost](../theory/design-for-the-first-time-human-except-on-access-cost.md) - explains why human-facing materializations and agent-facing query paths can share a source of truth while following different access modes
- [semantic sub-goals that exceed one context window become scheduling problems](../theory/semantic-sub-goals-that-exceed-one-context-window-become-scheduling.md) - explains when context limits force orchestration instead of a single larger prompt
- [A context-operation interface bounds the projections its policy can realize](../theory/context-operation-interface-bounds-context-policy.md) - separates structural projection reach from policy success within one interface
- [Addressability grain, not compression ratio, sets a matched selective-read floor](../theory/addressability-grain-sets-a-matched-selective-read-floor.md) - isolates the retrieval-floor condition for a known question that maps to one discriminating unit on each path, while leaving fan-out, sufficiency, reliability, and net value separate
- [Opposed recompute factors do not decide documentation segmentation](../theory/opposed-recompute-factors-do-not-decide-documentation-segmentation.md) - why crossed savings and recurrence rankings do not order cache value, and why cache value alone does not decide whether a second content layer pays
- [Checking retained results trades cost against reliance risk](../theory/checking-retained-results-trades-cost-against-reliance-risk.md) - retaining results amortizes discovery and derivation across uses; checking frequency trades that saving against the risk of relying on stale or wrong content

## Methodology Activation

- [Capable agents need methodology selection](../theory/capable-agents-need-methodology-selection.md) - relevant but incompatible approaches force choosing a governing methodology, not just supplying knowledge
- [A compact cue can activate a methodology already in model weights](../theory/a-compact-cue-can-activate-a-methodology-already-in-model-weights.md) - a compact cue can activate a methodology already in the weights, at the cost of exact specification

## Write-Context Assembly

- [Deterministic write-context assembly](../reference/proposals/deterministic-write-context-assembly.md) - proposal: code assembles a target's fixed authoring context with closed input roles
- [ADR 092: Write briefs are optional sidecars named by a validated pointer](../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) - decision: keep an artifact-specific commission beside its document and deliver it to writers

## Related Tags

- [Agent memory](./agent-memory-README.md) - the retention side: what agents keep across sessions and how it is activated; most memory-requirements notes carry both tags
- [Computational model](./computational-model-README.md) - the bounded-call substrate context engineering operates on, including framework-owned loops and when scheduling must become explicit
- [Continual learning](./continual-learning-README.md) - the post-release change that context machinery helps absorb without retraining
