---
description: Flat memory predicts three cross-contamination failures — search pollution, identity scatter, insight trapping — testable via an observation protocol against real agent systems
type: types/note.md
tags: [learning-theory, agent-memory, context-engineering]
traits: [title-as-claim]
---

# Flat memory predicts specific cross-contamination failures that are empirically testable

A single flat memory store is simpler and cheaper to build than a multi-space architecture. But flat memory makes specific predictions: if knowledge, self-knowledge, and operational artifacts share one store, cross-contamination should produce observable failure modes. The [living memory article](https://x.com/molt_cornelius/status/2025408304957018363) (Cornelius, Agentic Note-Taking #19) names three, and they're concrete enough to test.

## The predicted failure modes

The article lists three categories of cross-contamination when memory is flat:

1. **Operational debris pollutes search.** Session observations, processing notes, and transient friction reports appear alongside durable knowledge when the agent searches for a concept. Signal-to-noise degrades as operational volume grows.

2. **Identity scatters across ephemeral logs.** Self-knowledge (what patterns work, how to calibrate confidence) ends up embedded in session transcripts rather than consolidated in a persistent location. Each session re-derives operational wisdom from scratch.

3. **Insights trapped in session state.** Genuine discoveries made during processing never graduate to the knowledge graph because there is no explicit boundary between "working memory" and "permanent memory." The insight lives and dies in the session that produced it.

These are concrete enough to observe. We don't need to build a flat-memory alternative — we already run a system with partial separation (`kb/theory/` for knowledge, `kb/tasks/` for operational artifacts, session state in context). The validation is observational: watch for evidence of the failure modes during normal use and record what we find.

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

**For the claim (separation helps):** Failure modes are rare or absent in the spaces that are well-separated, but appear where separation is weakest. For example, if `kb/theory/` stays clean but task artifacts leak into knowledge searches, that's evidence the boundary matters.

**Against the claim (separation is decorative):** Failure modes don't manifest at our current scale, or they manifest equally regardless of separation. If 30 notes in a flat directory are just as navigable as 30 notes in three directories, the overhead isn't justified yet.

**The boring explanation:** If the only benefit is that `grep` scoped to `docs/notes/` doesn't hit operational files, the value is real but trivial — it's file hygiene, not cognitive architecture. The Tulving mapping adds no explanatory power beyond "keep your folders tidy."

The test presupposes a reason to preserve knowledge across calls. The [verifiability gradient](./verifiability-gradient.md) helps explain why retaining checkable artifacts can make later work easier to verify.

## Open questions

- At what scale do the failure modes become noticeable? We may need 50+ notes before search pollution is measurable.
- Does the current system's separation actually match the article's three-space model, or is it an accidental approximation?
- Is "different metabolic rates" (knowledge grows steadily, operations churn, self evolves slowly) observable in our commit history?

---

Relevant Notes:

- [Selecting an LLM output fixes a result, not its interpretation](./selecting-an-llm-output-fixes-a-result-not-its-interpretation.md) — grounds: promotion can select an artifact for the knowledge-graph path without making its content unambiguous; authority must be assigned separately
- [Storage does not imply contextual activation](./knowledge-storage-does-not-imply-contextual-activation.md) — contrasts: retrieved advice can go unused. To attribute that failure to flat storage, compare layouts on the same tasks rather than inferring the cause from non-use alone.
