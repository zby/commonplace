---
description: Index of notes about making hidden state, hidden failure, and quality drift visible — runtime inspectability, degraded-execution signals, and maintenance-oriented detection mechanisms
type: types/tag-readme.md
---

# Observability

Making otherwise hidden execution paths, system state, failures, and quality drift visible. Assign this tag when an artifact explains what evidence exposes such a condition, why available evidence cannot expose it, or how that evidence becomes inspectable. Describing a failure without addressing its visibility is insufficient. [Evaluation](./evaluation-README.md) asks what a check establishes; observability asks what can be seen or reconstructed. [KB maintenance](./kb-maintenance-README.md) covers the actions taken to keep the KB healthy. Work on signals used by those actions may carry both tags.

## Runtime visibility

- [computational-model](./computational-model-README.md) — inspectable orchestration is a precondition for seeing how a run actually progressed rather than inferring from the final artifact
- [Designing a Memory System for LLM-Based Agents](../theory/designing-agent-memory-systems.md) — bridges observability to memory: hidden fallback paths and degraded execution become extraction targets for maintenance and repair
- [Final task success does not establish intended-path health](../theory/final-task-success-does-not-establish-intended-path-health.md) — identical terminal outcomes cannot distinguish a healthy prescribed path from successful fallback without independent execution evidence
- [Silent disambiguation is the semantic analogue of tool fallback](../theory/silent-disambiguation-is-the-semantic-analogue-of-tool-fallback.md) — extends the same observability problem to underspecified specs: a useful artifact can hide that the contract did not determine the path and the runtime repaired it locally

## Detection & Signals

- [Quality signals for KB evaluation](../theory/quality-signals-for-kb-evaluation.md) — catalog of weak signals that can make hidden quality changes visible enough to drive maintenance or learning loops
- [Notes need quality scores to scale curation](../reference/proposals/ranking-link-candidates-under-a-fixed-inspection-budget.md) — compresses many weak signals into ranked note quality so curation effort goes where it matters
- [A note's outbound links are a cheap over-approximation of its dependencies](../theory/outbound-links-over-approximate-note-dependencies.md) — dependency-aware staleness detection turns silent drift into an explicit review queue
- [Semantic review catches content errors that structural validation cannot](../theory/semantic-review-catches-content-errors-that-structural-validation.md) — adversarial reading supplies visibility into content failures that deterministic validation never surfaces

## Inspectable Artifact

- [Inspectable artifact, not supervision, defeats the blackbox problem](../theory/inspectable-artifact-not-supervision-defeats-the-blackbox-problem.md) — representational form determines whether failures and drift can be inspected, diffed, tested, and verified at all

## Related Tags

- [KB maintenance](./kb-maintenance-README.md) — maintenance consumes the signals observability exposes
- [Computational model](./computational-model-README.md) — runtime architecture determines which state transitions are inspectable
- [Learning theory](./learning-theory-README.md) — soft signals, oracle strength, and inspectable artifacts explain what observability can reliably support
- [LLM reliability](./llm-reliability-README.md) — error correction and verification theory explain how visible signals can become actionable
