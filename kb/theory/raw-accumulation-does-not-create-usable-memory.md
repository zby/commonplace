---
description: "Stored material needs further work before it is usable memory; compares doing that work at entry (ingress) with doing it at lookup, and says what neither can recover"
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [agent-memory, context-engineering, learning-theory]
---

# Raw accumulation does not create usable memory

Accumulation is a real learning operation: adding facts, traces, sources, decisions, preferences, procedures, examples, and claims can change future capacity. But raw accumulation only preserves material. It does not by itself make that material usable agent memory.

For remembered material to improve future work, it needs the artifact qualities named by [agent memory needs discoverable, composable, trusted knowledge under bounded context](./agent-memory-needs-discoverable-composable-trusted-knowledge-under.md). It must be findable when relevant, shaped enough to combine with task context and other memories, and reliable enough for calibrated reliance. A store can grow while all three properties get worse: search gets noisier, fragments lose scope, contradictions accumulate, and agents cannot tell which remembered material should steer action.

Someone has to do further work, either when material enters or each time it is looked up. **Ingress** is that work done at entry: it turns incoming material into memory-shaped artifacts. Ingress gives accumulated material handles, boundaries, relationships, status, provenance, review signals, and lifecycle pressure. A title or retrieval key makes a memory addressable. A description states why it should be loaded. A type or schema sets expectations. Links make relationships inspectable. Status, validation, provenance, and review tell an agent how much weight to give it. Pruning and retirement prevent stale material from retaining authority just because it was once stored.

This is why agentic KBs matter as memory systems. Their distinctive contribution is not that they store text; files, databases, logs, and vector stores can all do that. An agentic KB makes ingress explicit through authored artifacts, collection conventions, type contracts, descriptions, links, validation, review, indexes, and pruning. Those mechanisms do not decorate memory after the fact. They make accumulated material discoverable, composable and trusted before a reader needs it.

## What can be left until lookup

Ingress is not the only way to make material usable. Hatchery gave agents verbatim event logs "without any encoding or consolidation step" ([The bitter lesson for agent memory](../sources/the-bitter-lesson-for-agent-memory.ingest.md), verbatim), together with search and SQL tools, and reports strong results on benchmarks that mostly test recall. The agent did the remaining work at lookup: it searched, read the surrounding events and judged what they meant.

What lookup can repair depends on what was captured:

- **Captured but not marked.** A verbatim log usually keeps the context of a statement: who said it, when, and what came before. A capable reader can often work out its scope and provenance from that. Here the raw record can be better than a badly made extract, because extraction may drop the very context that a later reader needs.
- **Never captured, or since discarded.** No search can recover a reason nobody stated, or a detail that was dropped after its source was gone. [Decision rationale](./structure-inference-needs-capture-at-the-decision-surface.md) is the common case.

Leaving the work until lookup has its own costs. It is [relocated, not eliminated](./semantic-work-can-be-relocated-but-not-eliminated.md): each lookup may have to work out again what a fragment means, whether it still holds and how it fits with others. It depends on the reader's ability. It also needs [a search route that matches what the reader knows](./agent-memory-needs-search-routes-that-match-what-the-agent-knows.md), and matches on wording alone can outgrow the context as the store grows. Loading more raw material does not avoid this. It raises the chance that the answer is present, but can lower the chance that the agent uses it correctly.

Work done at entry has a recurring cost too. Someone must judge whether a retained lesson applies each time it comes up, including the times it does not. A standing review question may save an hour once, but every review that loads it pays to read it. PRODIGY, a symbolic problem solver, admitted a learned rule only after comparing "the cost of matching the rule against the savings that the rule would have produced" ([Minton](../sources/minton-utility-of-ebl-aaai88.ingest.md), verbatim). Minton measured processor time. Extending the comparison to a model's context and attention is our inference. Loading a lesson only where it may apply reduces this cost. So does withdrawing a standing reminder while keeping the case behind it available for lookup.

So ingress earns its cost when the same work would otherwise be repeated often enough to repay preparing the result, checking whether it applies and keeping it current. It also earns it when the needed context is available only at entry, or when readers cannot be relied on to do the work themselves. For material that is rarely consulted and well captured, lookup may be the better place.

## Learning operations create memory

The learning operations around a KB create usable memory; they are not only maintenance. **Constraining** narrows interpretation space by moving material into types, schemas, validators, or executable checks. **Adaptation** reshapes diffuse material into focused artifacts that can be loaded and reused. **Discovery** names a general pattern that lets existing particulars compose. **Pruning** removes material whose continued presence reduces trust or discoverability. Accumulation supplies the raw material; these operations make it usable without repeating the work at each lookup.

Explanatory-reach affects the value of what enters, but it does not remove the need for this work. A fact with low explanatory-reach can be useful when it has a clear scope and retrieval path. A theory with high explanatory-reach can become harmful if its boundary, provenance, or downstream implications are unclear. The point is not that every memory must be general. The point is that something must establish how to find it, combine it and rely on it, and what was not captured cannot be supplied later.

---

Relevant Notes:

- [Agent memory needs discoverable, composable, trusted knowledge under bounded context](./agent-memory-needs-discoverable-composable-trusted-knowledge-under.md) — grounds: defines the artifact-quality basis raw accumulation fails to guarantee
- [Learning is not only about generality](./learning-is-not-only-about-generality.md) — grounds: accumulation is genuine learning, but its capacity value depends on what enters and how it can be reused
- [Knowledge storage does not imply contextual activation](./knowledge-storage-does-not-imply-contextual-activation.md) — grounds: stored material has not helped unless it reaches context with enough framing to affect behavior
- [Constraining and extraction both trade generality for reliability, speed, and cost](./constraining-and-extraction-both-trade-generality-for-reliability.md) — mechanism: explains two ingress operations that turn raw material into more reliable or cheaper memory artifacts
- [Recognition, not linking, is the hard problem in knowledge systems](./recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) — mechanism: explains how naming a recognized pattern lets accumulated particulars compose
- [First-principles reasoning selects for explanatory-reach over adaptive fit](./first-principles-reasoning-selects-for-explanatory-reach-over.md) — extends: explains what can increase the downstream value of organized knowledge: a claim that transfers beyond its original case
- [Title as claim enables traversal as reasoning](./title-as-claim-enables-traversal-as-reasoning.md) — exemplifies: claim titles are ingress handles that make memory both discoverable and composable
- [Reflection buys addressability](./reflection-buys-addressability.md#what-addressability-does-not-buy) — extends: what addressability does not buy: credit assignment, coherence, retrieval, admission
