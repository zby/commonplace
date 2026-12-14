---
description: Pipeline-first knowledge engine with custom Pydantic schemas for LLM entity extraction, poly-store graph+vector design, and an undersized enrichment phase that concretely marks the boundary between automatable extraction and open enrichment problems
source: https://github.com/topoteretes/cognee
captured: "2026-03-05"
capture: manual
genre: tool-announcement
snapshot_sha256: 2b0ecfbda0aed76b2b70b0c99d85e56ec7b9e59b524d7139c26e1ece25a3b340
ingested: "2026-03-09"
type: types/ingest-report.md
tags: [learning-theory, agent-memory, architecture]
domains: [agent-memory, knowledge-graphs, pipeline-architecture, LLM-extraction]
---

# Ingest: Cognee: Knowledge Engine for AI Agent Memory

## Classification

Cognee is an open-source knowledge engine (Apache 2.0, $7.5M seed) with a companion arxiv paper (2505.24478). The snapshot documents its three-phase pipeline architecture, storage backends, and API surface. It reads as a system description with design analysis, not a research methodology or practitioner experience report.

Author: Topoteretes team. Funded startup ($7.5M seed) with companion research paper on KG-LLM interface optimization. The architectural choices reflect a bet on pipeline composability and schema-driven extraction as the path to production-grade agent memory.

## Summary

Cognee is a knowledge engine that transforms raw data into persistent AI memory through a three-phase pipeline: add (ingest documents from 30+ sources), cognify (extract structure via LLM — classification, chunking, entity-relationship extraction into knowledge graph triplets, summarization, embedding), and memify (enrich the knowledge graph via rule associations and edge reweighting). Its distinctive architectural bet is pipeline-first composability — everything runs through `run_pipeline(tasks)` with sequential task execution, custom Pydantic schemas for domain-specific entity extraction, and a poly-store design where graph databases (Neo4j, FalkorDB, KuzuDB) and vector stores (Qdrant, Weaviate, LanceDB, pgvector) are co-equal first-class citizens. The memify phase is notably undersized relative to its described ambitions — current defaults handle rule associations rather than the full pruning/reweighting/strengthening capabilities described in documentation.

## Quotes

No source quotes have been retained yet.

## Connections Found

The `/connect` discovery found 15 connections — 10 to KB notes, 4 to sibling memory system sources, and 1 to its own prior ingest report. The source is well-integrated: it is already analyzed in the [agentic-memory-systems-comparative-review](../agent-memory-systems/agentic-memory-systems-comparative-review.md) across the historical survey’s shared axes, and the synthesis opportunity flagged during the original 2026-03-05 ingest (a comparative matrix across 5+ systems) has been realized.

**KB notes (10 connections):**

- [agentic-memory-systems-comparative-review](../agent-memory-systems/agentic-memory-systems-comparative-review.md) (exemplifies) — Cognee fills the pipeline-first, schema-driven, graph+vector hybrid position in that historical comparison. The review uses Cognee to illustrate extraction schema rigidity, the curation gap (memify ambitions vs implementation), and the developer-managed agency model.

- [files defer schema commitment until invariants stabilize](../theory/files-defer-centralized-schema-commitment-until-invariants-stabilize.md) (contrasts) — Cognee is the poly-store maximalist position (Neo4j + Qdrant + PostgreSQL): databases are the primary substrate, not a derived layer. Against the note's conditional claim this is the other branch rather than a counterexample — an extraction schema committed up front, with no report that write invariants were unsettled.

- [sift-kg](../agent-memory-systems/reviews/sift-kg.md) (extends) — Both are LLM-driven document-to-knowledge-graph pipelines with explicit stage boundaries, but they make opposite schema bets: sift-kg discovers schemas from corpus samples, Cognee requires custom Pydantic schemas upfront. This contrast sharpens the schema-discovery-vs-schema-definition axis. Strongest unlinked connection found.

- [automating-kb-learning-is-an-open-problem](../theory/questions/what-gaps-remain-in-our-learning-loop.md) (exemplifies) — Cognee's cognify automates narrow-scope operations (classification, chunking, entity extraction, summarization) but the memify gap concretely marks the boundary between automatable and open.

- [context-efficiency-is-the-central-design-concern-in-agent-systems](../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md) (exemplifies) — Pipeline is an explicit context efficiency trade-off: invest multiple LLM calls at ingestion to produce structured knowledge cheaply queryable at retrieval time.

- [Codification](../theory/definitions/codification.md) (exemplifies) — The cognify phase converts natural-language documents into structured graph triplets with Pydantic schemas shaping the extraction target, crossing into a symbolic artifact with formal structure.

- [three-space-agent-memory-maps-to-tulving-taxonomy](../theory/three-space-agent-memory-echoes-tulvings-taxonomy-but-the-analogy.md) (grounds) — Cognee partially maps to the three-space model (cognify produces semantic knowledge, temporal_cognify edges toward episodic) but has no structural separation between memory types.

- [flat-memory-predicts-specific-cross-contamination-failures-that-are-empirically-testable](../theory/flat-memory-predicts-specific-cross-contamination-failures-that-are.md) (exemplifies) — Concrete system with no three-space separation, a candidate for observing predicted failure modes (search pollution, identity scatter) as data volume grows.

- [requirements for usable agent memory](../theory/agent-memory-needs-discoverable-composable-trusted-knowledge-under.md) (exemplifies) — Optimizes for retrieval accuracy (SearchType enum: GRAPH_COMPLETION, CHUNKS, GRAPH_SUMMARY_COMPLETION) rather than contextual competence. Does not capture preferences, procedures, judgment precedents, or voice.

- [Agent memory needs discoverable, composable, trusted knowledge under bounded context](../theory/agent-memory-needs-discoverable-composable-trusted-knowledge-under.md) (contrasts) — Knowledge is discoverable (search types, embeddings) but not composable in the KB sense (no link semantics, no claim structure, no resolution-switching) and only structurally trustworthy (schema-validated but not epistemically grounded).

**Sibling sources (4 connections, all contradicts — different architectural bets):**

- [mem0-memory-layer](https://github.com/mem0ai/mem0) — Opposite memory units: Mem0 extracts isolated declarative facts with no schema; Cognee extracts schema-driven entity-relationship triplets via custom Pydantic models.
- [graphiti-temporal-knowledge-graph](https://github.com/getzep/graphiti) — Both graph-first, but Graphiti has principled bi-temporal tracking while Cognee has optional temporal_cognify without temporal invalidation. Graphiti ingests episodes incrementally; Cognee ingests documents through batch pipelines.
- [a-mem-agentic-memory-for-llm-agents](https://arxiv.org/abs/2502.12110) — Opposite schema philosophies: A-MEM avoids predefined schemas using Zettelkasten-inspired notes; Cognee embraces custom Pydantic schemas.
- [letta-memgpt-stateful-agents](https://github.com/letta-ai/letta) — Different agency models: Letta gives agents self-managed memory; Cognee is developer-managed with pipeline architecture.

## Extractable Value

Based on the comparative review now being written, the focus is on what remains NEW — what the review did not already capture.

1. **Cognee vs sift-kg: schema-definition vs schema-discovery as a design axis.** Both systems solve document-to-knowledge-graph via LLM extraction with pipeline-first architecture, but Cognee requires Pydantic schemas upfront while sift-kg discovers schemas from corpus samples. This names a design choice not yet articulated as a standalone axis in the KB: whether extraction schemas should be given or learned. [quick-win]

2. **Custom Pydantic schemas as a borrowable pattern for structured note extraction.** Cognee's typed graph models (e.g., `ScientificPaper` with specific fields) control what entities and relationships the LLM extracts. This is a concrete mechanism that could inform how commonplace's `/ingest` skill structures its extraction — defining Pydantic-style schemas for what to extract from different source types. [experiment]

3. **The memify gap as evidence for the automation boundary thesis.** Cognee's memify phase promises pruning, reweighting, and strengthening of memory structures, but ships only rule associations. Even a well-funded team with explicit enrichment goals hits the same wall that [automating-kb-learning-is-an-open-problem](../theory/questions/what-gaps-remain-in-our-learning-loop.md) predicts. This data point is captured in the comparative review's curation dimension but could strengthen the automation boundary note directly. [quick-win]

4. **Pipeline-first composability vs agent-driven memory management as a concrete trade-off.** Cognee's `run_pipeline(tasks)` model is the purest example of treating memory construction as a data engineering problem rather than an agent reasoning problem. The comparative review covers this under agency models, but the trade-off — predictability and debuggability vs contextual sensitivity — deserves explicit naming. [just-a-reference]

5. **Poly-store as a complexity escalation pattern.** Cognee requires Neo4j + Qdrant + PostgreSQL (or equivalents) in production, the heaviest infrastructure among all documented systems. Worth tracking as evidence about whether capability complexity correlates with operational complexity, and whether simpler architectures (files, single vector store) achieve comparable outcomes for knowledge-management use cases. [just-a-reference]

## Limitations (our opinion)

**What is not shown:**

- **Vendor framing of the memify phase.** The documentation describes pruning, reweighting, and strengthening capabilities that the actual implementation does not deliver. The snapshot correctly notes this gap, but the marketing-to-implementation ratio should temper trust in other architectural claims that are harder to verify (e.g., "30+ data sources" — how deep is each integration?).

- **No independent evaluation of extraction quality.** The companion paper (arxiv:2505.24478) focuses on KG-LLM interface optimization, but the snapshot provides no data on extraction precision, recall, or entity resolution quality. How often does cognify produce incorrect triplets? How does quality vary across Pydantic schema complexity? These are unanswered.

- **Pipeline-first may be pipeline-only.** The architecture assumes batch document processing. There is no clear story for incremental, conversation-derived knowledge (the kind Letta and CrewAI Memory handle natively). The `temporal_cognify` mode is described but its maturity relative to the core pipeline is unclear.

- **No failure mode data at scale.** The [flat-memory-predicts-specific-cross-contamination-failures-that-are-empirically-testable](../theory/flat-memory-predicts-specific-cross-contamination-failures-that-are.md) note predicts search pollution and identity scatter for systems without memory type separation. Cognee has no structural separation, but the snapshot provides no evidence about whether these failure modes manifest in practice, or at what data volume they would emerge.

- **Schema rigidity cuts both ways.** Custom Pydantic schemas are presented as a strength (domain-specific extraction), but they require upfront ontology design. [sift-kg](../agent-memory-systems/reviews/sift-kg.md) demonstrates that schema discovery is a viable alternative that avoids the cold-start problem of "what entities and relationships should I define?" The snapshot does not address how users handle schema evolution as their domain understanding changes.

## Recommended Next Action

Update [sift-kg](../agent-memory-systems/reviews/sift-kg.md): add a "Comparison with Cognee" subsection noting that both systems are LLM-driven document-to-knowledge-graph pipelines with explicit stage boundaries, but they make opposite schema bets (discovery vs definition). This sharpens the schema-discovery-vs-schema-definition axis that the comparative review names as a dimension but does not explore in depth. The sift-kg note already has a "Comparison with Our System" section, so adding a peer-system comparison follows the established pattern.
