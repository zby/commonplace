---
description: "Curated head for the agent-memory tag — how agents retain, recall, and govern knowledge across sessions: memory-system requirements, activation, trace extraction, lifecycle, and comparisons of external memory systems"
type: types/tag-readme.md
---

# Agent memory

What can an agent carry from one session into another? Use this tag for work on what persists, who can change it, how agents extract memory from traces, when they recall and use it, and how they retire or supersede it. Comparisons of external agent memory systems belong here too.

Ask what information or procedure a fresh agent session can inherit and how the artifact addresses its retention, loss or use. The mechanism can establish the session boundary without naming it. A saved procedure that a new agent can retrieve qualifies even if retrieval sometimes fails. A later decision, a retry within one run or a record kept for human audit does not by itself establish cross-session agent memory.

[Context engineering](./context-engineering-README.md) asks what a bounded call needs to load. Both tags fit when a note also examines what should survive between sessions and why.

Start with [Designing a Memory System for LLM-Based Agents](../theory/designing-agent-memory-systems.md), the synthesis behind the requirements. This guide is selective. For full membership, check the tag’s member list by collection. It includes theory notes, source ingests, historical comparisons in `kb/agent-memory-systems/` and analyses in `kb/agentic-systems/`.

## Core Frame

- [Designing a Memory System for LLM-Based Agents](../theory/designing-agent-memory-systems.md) — the anchor synthesis: derives the memory-system requirements from bounded context, consumer needs, artifact governance, and retrieval's limits
- [Agent memory needs discoverable, composable, trusted knowledge under bounded context](../theory/agent-memory-needs-discoverable-composable-trusted-knowledge-under.md) — minimal artifact-quality frame for remembered knowledge that must improve future action
- [Agent memory is a crosscutting concern, not a separable niche](../theory/agent-memory-is-a-crosscutting-concern-not-a-separable-niche.md) — decomposes memory into storage, retrieval/activation, and learning rather than treating it as one pluggable subsystem
- [Raw accumulation does not create usable memory](../theory/raw-accumulation-does-not-create-usable-memory.md) — separates preserving material from making it searchable, scoped, trustworthy, and lifecycle-managed
- [Memory design adds operational axes to artifact analysis](../theory/memory-design-adds-operational-axes-to-artifact-analysis.md) — extends artifact analysis with capture, derivation, activation, authority assignment, lifecycle, and evaluation policies

## Requirements Checklist

- [Checklist for Agentic Memory Systems](../notes/checklist-for-agentic-memory-systems.md) — single-page operational audit checklist covering all 11 memory requirements (capture, import, trace preservation, trace extraction, multi-consumer access modes, proactive activation, value-gated promotion, compiled-view alignment, lifecycle/relaxation, explicit authority, and effect-based evaluation) with real-system failure cases

## Boundaries And Failure Modes

- [Active work state is not retrospective memory or chat history](../theory/active-work-state-is-not-retrospective-memory-or-chat-history.md) — separates live task state from retained retrospective memory
- [Session history should not be the default next context](../theory/session-history-should-not-be-the-default-next-context.md) — separates trace persistence for audit and extraction from default context loading
- [Flat memory predicts specific cross-contamination failures that are empirically testable](../theory/flat-memory-predicts-specific-cross-contamination-failures-that-are.md) — predicts search pollution, identity scatter, and insight trapping when memory roles collapse
- [Trace-extracted memory earns authority per operation, not at capture](../theory/trace-extracted-memory-earns-authority-per-operation-not-at-capture.md) — trace-extracted records become knowledge only after operations such as verification, abstraction, and consultation
- [Bottom-up structure inference needs capture at the decision surface, not the state](../theory/structure-inference-needs-capture-at-the-decision-surface.md) — relation inference works only when capture preserves the decision-shaped "why"

## External Checks

- [Adaptation taxonomies by optimization locus omit artifact governance](../theory/adaptation-taxonomies-by-optimization-locus-omit-artifact-governance.md) — compares external agentic-adaptation taxonomy against the memory requirements map
- [Memory management policy is learnable but oracle-dependent](../theory/memory-management-policy-is-learnable-but-oracle-dependent.md) — AgeMem shows memory policy can be learned when task-completion oracles exist
- [Three-space agent memory echoes Tulving's taxonomy but the analogy may be decorative](../theory/three-space-agent-memory-echoes-tulvings-taxonomy-but-the-analogy.md) — tests whether knowledge, self, and operational memory earn separate lifecycle treatment

## Memory-System Comparisons

For current cross-system results and the table behind them, start at [Memory comparisons](../agentic-systems/comparisons/memory/README.md). For an individual system, start at [Agentic Systems](../agentic-systems/README.md). The following links describe the frozen memory-system survey:

- [Agentic memory systems: comparative review](../agent-memory-systems/agentic-memory-systems-comparative-review.md) — cross-system findings from the code-grounded reviews: storage choices, read-back, trace learning, and how rarely lifecycle curation appears
- [Systems table](../agent-memory-systems/systems-table.md) — one row per reviewed memory system across storage, read-back, targeting, trace learning, and enforcement
- [Review framework design](../agent-memory-systems/review-framework-design.md) — why the comparison matrix has the columns it has

## Related Tags

- [Learning theory](./learning-theory-README.md) — the parent area. Keep both tags for work on agent memory, even when the analysis does not show that the agent learns.
- [Context engineering](./context-engineering-README.md) — the wider area: retained memory becomes useful only through selection and activation into bounded context; most requirements notes carry both tags
- [Computational model](./computational-model-README.md) — agent memory is loaded through bounded calls and scheduling decisions
