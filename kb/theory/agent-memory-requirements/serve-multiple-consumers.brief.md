---
type: types/write-brief.md
description: "Commission for serve-multiple-consumers.md: compact requirement card distinguishing access modes from content shapes and separating interface losses from record-schema losses"
---

# Brief: serve-multiple-consumers

## Intent

Serve as a compact operational requirement card (~45–55 lines) in the `agent-memory-requirements/` inventory: define a memory "surface" as an **access mode** (pull search, push/triggered activation, evidence-sufficiency signaling, live work state, trace replay), explain why multiple consumers jointly require several access modes even when sharing one storage substrate, and supply evaluation questions for auditing consumer fit.

## Must keep

- Explicit definition of "surface" as an access mode rather than a separate store, noting that several access modes can share one storage substrate (e.g., a git-backed file tree) when records carry the required fields (`opposed-recompute-factors-do-not-decide-documentation-segmentation.md` relies on views over one authoritative source).
- Core surviving distinctions relied on by live dependents (`designing-agent-memory-systems.md`, `active-work-state-is-not-retrospective-memory-or-chat-history.md`, `agent-memory-requirements/README.md`): pull-only retrieval cannot supply triggered push activation; best match is not sufficient evidence; active work state is distinct from retrospective recall (grounded in `active-work-state-is-not-retrospective-memory-or-chat-history.md`).
- Clear separation between access-mode losses (unprompted activation, evidence sufficiency) and record-schema losses (provenance, priority, work state/dependencies) under collapse.
- Accurate Cludebot framing (one shared recall pipeline with consumer-adapted delivery, uncalibrated sufficiency flag, no enforced abstention) and a concise `## Scope` noting the drift/routing cost of extra views and when one pull interface suffices.

## Must exclude

- Equating "surface" with "separate storage substrate" or claiming a git-backed file tree cannot host multiple access modes.
- Attributing record-schema losses (provenance, priority, work state) solely to interface count.
- Expanding this card into a full multi-consumer architecture paper (delegate deep derivations to top-level `kb/theory/` notes).

## Reserved decisions

- Retitling, relocating, or folding this card out of the 11-requirement inventory.
- Changing dependent notes or referenced system analyses.
