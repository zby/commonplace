---
description: "Memory systems need distinct access modes—pull search, push activation, evidence-sufficiency signaling, live work state, and trace replay—rather than one pull-only retrieval interface; several modes can share one storage substrate"
type: types/note.md
brief: serve-multiple-consumers.brief.md
traits: [has-external-sources]
tags: [agent-memory, context-engineering, learning-theory]
---

# Serve Multiple Consumers, Not One Retrieval Interface

Memory consumers—acting agents, schedulers, reviewers, learning loops, governance processes, maintainers, and work in flight—jointly exercise several incompatible **access modes**. Here a **surface** means an access mode (how retained material reaches a consumer and what signals it returns), not necessarily a separate database or store. Several access modes can operate over one shared storage substrate, such as a git-backed file tree, provided the underlying records carry the needed fields and delivery routes.

Pull-only retrieval cannot satisfy that spread. Search handles direct questions when the caller knows what to ask. Link traversal handles articulated reasoning across curated claims. Triggered activation handles needs the agent would not know to ask about ([knowledge storage does not imply contextual activation](../knowledge-storage-does-not-imply-contextual-activation.md)). Trace replay handles audit when a summary is under suspicion. Live work surfaces handle unfinished tasks whose state, dependencies, and closure criteria differ from retrospective recall ([active work state is not retrospective memory or chat history](../active-work-state-is-not-retrospective-memory-or-chat-history.md)).

Retrieval surfaces must also separate returning a best match from returning sufficient evidence. In [Cludebot](../../agentic-system-analyses/retained/sebbsssss--cludebot/epistemic.md#epi-rte-confidence-consumption), one shared recall pipeline adapts delivery to two consumers: its response service can append advisory hedging instructions, while its MCP client receives a score and a sufficiency flag. Neither route forces abstention, and raw score flags do not by themselves calibrate epistemic warrant—so sufficiency signals need calibration or an independent check to prevent overusing thin matches.

## Access Modes And Content Shapes

Distinct **access modes** (different delivery or response mechanics):

- **Always-loaded control constraints** for stable purpose, scope, routing, and safety rules available before search.
- **Triggered push activation** for lessons that must fire when an agent would not know to query.
- **Pull search and evidence-sufficiency signals** for direct questions, reporting weak coverage or low agreement before thin results steer action.

Distinct **content shapes** that can share one read/search substrate when properly structured:

- **Linked notes, indexes, and progressive-disclosure pointers** (descriptions, tags, provenance links, compact summaries) so the context engine can decide what *not* to load ([agents navigate by deciding what to read next](../agents-navigate-by-deciding-what-to-read-next.md)).
- **Retrospective episodes and raw trace excerpts** for learning, governance review, and audit when compressed summaries are suspect.
- **Active [workshop](../a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md) work state** carrying status, priority, dependencies, expiration, and open gates for scheduling and unfinished work.

## Failure Modes

Collapsing memory into a single pull-only search interface or an unstructured chat/record dump causes two distinct losses:

- **Access-mode loss:** pull-only retrieval cannot trigger unprompted activation for acting agents, and rank-only search hides weak evidence.
- **Record-schema loss:** stripping provenance, priority, lifecycle status, or dependencies from records blinds reviewers, schedulers, and active work—even if structured records could have preserved those fields behind a shared read path.

## Scope

- Extra derived surfaces add synchronization, drift, and routing costs; keep derived views aligned with one authoritative record set ([Keep Lineage And Compiled Views From Drifting](./keep-compiled-views-aligned.md)).
- When a single consumer queries structured records and knows what to ask, one pull search interface over a shared store is enough.

## Evaluation Questions

- Does the system provide the access modes its consumers require—pull search, push activation, sufficiency signaling, live work state, and audit replay—rather than only ranked retrieval?
- Do records preserve the schema fields (provenance, priority, status, dependencies) that reviewers, schedulers, and active work rely on?
- Are evidence-sufficiency signals calibrated or checked rather than treating a top similarity match as warrant?
- Can the context engine use progressive-disclosure pointers to cheaply decide what not to load?

---

Relevant Notes:

- [Active work state is not retrospective memory or chat history](../active-work-state-is-not-retrospective-memory-or-chat-history.md) — grounds: separates live work state (current pointers, dependencies, closure) from retrospective recall and chat history
- [A functioning KB needs a workshop layer, not just a library](../a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md) — grounds: frames the workshop layer for unfinished work alongside durable library artifacts
- [Agents navigate by deciding what to read next](../agents-navigate-by-deciding-what-to-read-next.md) — grounds: explains how progressive-disclosure pointers make load-avoidance cheap
- [Knowledge storage does not imply contextual activation](../knowledge-storage-does-not-imply-contextual-activation.md) — grounds: explains why pull-only retrieval cannot substitute for triggered activation
- [Keep Lineage And Compiled Views From Drifting](./keep-compiled-views-aligned.md) — extends: bounds synchronization and drift cost when multiple views project shared records
