---
description: Flat memory predicts three cross-contamination failures — search pollution, identity scatter, insight trapping — testable via an observation protocol against real agent systems
type: types/note.md
tags: [learning-theory, agent-memory, context-engineering]
traits: [title-as-claim]
---

# Flat memory predicts specific cross-contamination failures that are empirically testable

A single flat memory store is simpler and cheaper to build than a multi-space architecture. But flat memory makes specific predictions: if knowledge, self-knowledge, and operational artifacts share one store, cross-contamination should produce observable failure modes. The predictions below take their starting point from [Cornelius’s Living Memory essay](../sources/agentic-note-taking-19-living-memory-2025408304957018363.ingest.md).

## The predicted failure modes

Cornelius refers to six failure modes and names three in the passage motivating separate spaces. The descriptions below turn those three into predictions:

1. **Operational debris pollutes search.** Session observations, processing notes, and transient friction reports appear alongside durable knowledge when the agent searches for a concept. Signal-to-noise degrades as operational volume grows.

2. **Identity scatters across ephemeral logs.** Self-knowledge (what patterns work, how to calibrate confidence) ends up embedded in session transcripts rather than consolidated in a persistent location. Each session re-derives operational wisdom from scratch.

3. **Insights trapped in session state.** Genuine discoveries made during processing never graduate to the knowledge graph because there is no explicit boundary between "working memory" and "permanent memory." The insight lives and dies in the session that produced it.

These are concrete enough to observe. A system with partial separation can provide initial observations. Compare what happens in parts of the system that keep durable notes apart from operational artifacts and parts that do not.

## Observation protocol

During regular sessions, watch for and log instances of:

**Failure mode 1 — search pollution:**
- When searching for a concept, do operational/transient notes appear in results alongside durable knowledge?
- Does the agent waste time reading irrelevant operational artifacts to answer a knowledge question?
- Does this get worse as note count grows?

**Failure mode 2 — identity scatter:**
- Does the agent re-derive operational wisdom that it already learned in a prior session?
- Is self-knowledge (what works, what doesn't) findable when needed, or buried in session logs?
- When the agent starts a new session, does it have access to its accumulated operational patterns?

**Failure mode 3 — insight trapping:**
- Do genuine insights emerge during session work (extraction, connection-finding) that never get written to the knowledge graph?
- At session end, is there material worth preserving that would be lost without explicit graduation?
- What fraction of session-generated observations actually become durable notes?

Each observation gets a short log entry: date, which failure mode, what happened, severity (noise / mild friction / blocked work).

## What counts as evidence

**For the claim (separation helps):** Failure modes are rare or absent in the spaces that are well-separated, but appear where separation is weakest. For example, operational artifacts might displace relevant durable notes in unscoped knowledge searches.

**Against the claim (separation is decorative):** Failure modes don't manifest at our current scale, or they manifest equally regardless of separation. If 30 notes in a flat directory are just as navigable as 30 notes in three directories, the overhead isn't justified yet.

**A simpler explanation:** If limiting search to durable notes accounts for the benefit, directory-level search scoping is enough to explain that result.

The test presupposes a reason to preserve knowledge across calls. The [verifiability gradient](./verifiability-gradient.md) helps explain why retaining checkable artifacts can make later work easier to verify.

## Open questions

- At what scale do the failure modes become noticeable? We may need 50+ notes before search pollution is measurable.
- Does the current system's separation actually match the article's three-space model, or is it an accidental approximation?
- Is "different metabolic rates" (knowledge grows steadily, operations churn, self evolves slowly) observable in our commit history?

---

Relevant Notes:

- [Cornelius, Agentic Note-Taking #19: Living Memory](../sources/agentic-note-taking-19-living-memory-2025408304957018363.ingest.md) — abstracted-from: the essay names the failures; this note turns them into predictions to test
- [Selecting an LLM output fixes a result, not its interpretation](./selecting-an-llm-output-fixes-a-result-not-its-interpretation.md) — contrasts: promotion selects an artifact for reuse without resolving its interpretation or giving it authority
- [Storage does not imply contextual activation](./knowledge-storage-does-not-imply-contextual-activation.md) — contrasts: retrieved advice can go unused. To attribute that failure to flat storage, compare layouts on the same tasks rather than inferring the cause from non-use alone.
