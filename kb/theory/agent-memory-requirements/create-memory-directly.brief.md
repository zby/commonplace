---
type: types/write-brief.md
description: "Commission for create-memory-directly.md: compact requirement card for authoring typed, contract-checked memory artifacts while context is live"
---

# Brief: create-memory-directly

## Intent

Serve as a compact operational requirement card (~35–55 lines) in the `agent-memory-requirements/` inventory: state when and why an agent or maintainer should author structured memory artifacts directly while understanding and provenance are still live, rather than deferring to post-hoc trace extraction, and supply evaluation questions for auditing a system's write-time contracts.

## Must keep

- The core distinction between direct write-time authoring and post-hoc trace extraction (`kb/theory/designing-agent-memory-systems.md` relies on this under consumer-specific failure modes, context-engineering cost, and form/authority separation).
- Exposure of creation contracts, templates, and validation at write time rather than generic blank-page capture.
- Routing by `representational form` and `behavioral authority` (linked to `kb/theory/axes-of-artifact-analysis.md` and their definitions).

## Must exclude

- Expanding this card into a full theoretical treatise or duplicating the promotion-economics gate owned by `promote-only-when-value-exceeds-cost.md`.
- Coupling this general requirement to Commonplace-only commands or file paths.

## Reserved decisions

- Retitling, relocating, or folding this card out of the 11-requirement inventory.
- Changing dependent notes.
