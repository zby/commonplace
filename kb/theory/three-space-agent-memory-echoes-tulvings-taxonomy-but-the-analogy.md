---
description: "The value of separating knowledge, self, and operational memory is that each has a different lifecycle — accumulation, slow evolution, and high churn; whether the Tulving mapping adds explanatory power beyond different retention policies is open"
type: types/note.md
tags: [learning-theory, agent-memory]
---

# Three-space agent memory echoes Tulving's taxonomy but the analogy may be decorative

In [Cornelius, Agentic Note-Taking #19: Living Memory](../sources/agentic-note-taking-19-living-memory-2025408304957018363.ingest.md), the author proposes three distinct spaces for agent memory and maps them to categories the essay attributes to Endel Tulving:

| Tulving's type | Agent space | Contains | Metabolic rate |
|----------------|-------------|----------|----------------|
| **Semantic** — facts and concepts | Knowledge graph | Atomic notes, linked claims, indexes | Steady growth |
| **Episodic** — personal experience | Self space | Identity, operational patterns, calibration | Slow evolution |
| **Procedural** — how to do things | Operational space | Friction observations, methodology, unresolved tensions | High churn |

In the proposed design, the spaces differ not just in what they contain but in how their contents change over time. Knowledge accumulates and rarely gets deleted. Self-knowledge evolves slowly through accumulated experience. Operational artifacts churn — they arrive raw, consolidate, and either graduate to knowledge or get archived.

The article names three examples of what can go wrong when these spaces are conflated: operational debris polluting knowledge search, identity scattering across ephemeral logs, and insights trapped in session state. Whether these failures actually manifest at practical scale is an [open empirical question](./flat-memory-predicts-specific-cross-contamination-failures-that-are.md).

The mapping to Tulving is suggestive but may be decorative. The practical value could reduce to simpler advice: separate persistent knowledge from transient working files, and give them different retention policies. Whether the cognitive science analogy adds explanatory power beyond that remains to be seen.

---

Relevant Notes:

- [Cornelius, Agentic Note-Taking #19: Living Memory](../sources/agentic-note-taking-19-living-memory-2025408304957018363.ingest.md) — abstracted-from: the essay proposes the three lifecycles; this note asks whether distinct retention policies explain the design’s value without the analogy
- [Deployed systems can learn from feedback with fixed model weights](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) — exemplifies: when an operational observation becomes persistent guidance and changes later runs, the system can learn with fixed weights
- [Ranking link candidates under a fixed inspection budget](../reference/proposals/ranking-link-candidates-under-a-fixed-inspection-budget.md) — see-also: considers age as a possible cue when choosing what to read and leaves its value open
- [What the matrix shows across 148 agent memory systems](../agent-memory-systems/agentic-memory-systems-comparative-review.md) — see-also: compares storage, activation, and lifecycle curation without relying on the Tulving analogy
- [memory management policy is learnable but oracle-dependent](./memory-management-policy-is-learnable-but-oracle-dependent.md) — contrasts: AgeMem distinguishes retained memory from active context and learns which operations to invoke; the three-space proposal distinguishes content by lifecycle
