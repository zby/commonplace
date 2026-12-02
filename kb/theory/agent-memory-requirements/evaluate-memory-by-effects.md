---
description: "Memory should be evaluated by downstream effects on tasks, artifacts, answers, behavior, context efficiency, and lineage alignment"
type: types/note.md
brief: evaluate-memory-by-effects.brief.md
traits: [has-external-sources]
tags: [agent-memory, context-engineering, learning-theory, evaluation]
---

# Evaluate Memory By Effects, Not By Existence

The system should not count "memory written" as learning. It should evaluate whether memory improved the future task, answer, artifact, or behavior. This requirement intentionally recaps the others as effects: each requirement should leave an observable evaluation surface rather than merely adding another stored object.

## Evaluation Dimensions

- Direct retrieval: can the system answer the question that motivated storage?
- Navigability: can an agent or human follow links and provenance to understand why an answer is trustworthy?
- Contract fitness: does the artifact satisfy the quality goal for its intended form and authority path (which agent or human consumes it, and with what force, such as a binding rule or an advisory reminder)?
- Activation: does relevant policy fire before the action where it matters?
- Behavioral uptake: does the fired memory change the downstream plan, tool use, or artifact in the intended direction?
- Context efficiency: does the memory earn the tokens, latency, and attention it consumes?
- Lineage alignment: do generated indexes, reminders, rules, and assistant-specific views match their authoritative sources and derivation rules?
- Evidence sufficiency: does retrieval expose when coverage, confidence, diversity, or agreement is too weak to support the requested answer or action?
- Temporal correctness: can the system distinguish what is current from what was true at a previous time when that distinction matters?
- Work-surface fit: does the memory live where the acting agent or human will naturally encounter and maintain it?
- Lifecycle health: are stale, duplicate, low-value, sensitive, or superseded memories retired or demoted?
- Promotion economics: do durable artifacts get reused enough to justify their maintenance burden?

These dimensions are separable. QA-style retrieval tests can pass while activation fails. A cue can fire while behavior remains unchanged. In causal-intervention tests of self-evolving agents, [Large Language Model Agents Are Not Always Faithful Self-Evolvers](../../sources/llm-agents-are-not-always-faithful-self-evolvers.ingest.md) found that perturbing condensed experience barely changed behavior while perturbing raw trajectories changed it substantially, so a stored memory can be present in context yet inert. A note can be accurate but too hard to find. A policy can become harmful after the domain changes.

[Memento-Skills](../../sources/memento-skills-let-agents-design-agents.ingest.md), an arXiv preprint and agent system that keeps its LLM frozen while a trained router selects executable skills for each task and the agent revises those skills from experience, demonstrates the useful measurement split: it reports route hits and downstream judged success separately, so a better retrieval policy is not mistaken for the final task effect. The Read-Write ablation disables skill updates. It tests the value of updating the library, not whether the content of a selected skill caused a particular action. Effects-based evaluation therefore needs a stack of tests across discovery, activation, uptake, and outcome rather than one aggregate “memory works” score.

## Methods

- Held-out retrieval tests for known questions.
- WITH/WITHOUT activation comparisons for behavior-changing cues.
- Lineage-alignment checks for compiled views.
- Link and provenance audits for navigability.
- Lifecycle reviews for stale, duplicate, sensitive, or superseded memory.
- Evidence-sufficiency gates that warn when retrieval is too thin to support action.
- Temporal tests when the domain requires point-in-time recall.

## Evaluation Questions

- What future capacity was supposed to change?
- Can that change be observed in answers, actions, artifacts, or behavior?
- Did the memory earn the context budget it consumed?
- Can the system detect when memory exists but is unused, stale, misleading, or too weakly supported?

---

Relevant Notes:

- [Large Language Model Agents Are Not Always Faithful Self-Evolvers](../../sources/llm-agents-are-not-always-faithful-self-evolvers.ingest.md) — evidenced-by: qualifies the claim with a case where stored condensed memory was present but barely changed behavior under perturbation, so presence and uptake must be measured separately
- [Memento-Skills](../../sources/memento-skills-let-agents-design-agents.ingest.md) — evidenced-by: illustrates and bounds the measurement split; it reports routing and downstream outcomes separately, while leaving causal uptake as an additional evaluation layer
- [Designing a Memory System for LLM-Based Agents](../designing-agent-memory-systems.md) — extends: the design synthesis motivates evaluating memory by its effects on future tasks; this note identifies what to measure
