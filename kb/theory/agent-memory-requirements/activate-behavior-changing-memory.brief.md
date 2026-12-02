---
type: types/write-brief.md
description: "Commission for activate-behavior-changing-memory.md: compact requirement card specifying proactive activation channels and behavioral faithfulness checks"
---

# Brief: activate-behavior-changing-memory

## Intent

Serve as a compact operational requirement card (~35–55 lines) in the `agent-memory-requirements/` inventory: state why behavior-changing memory must activate before the relevant action rather than waiting for retrospective search, summarize the activation channels and behavioral-faithfulness checks, and give evaluation questions for auditing a memory system.

## Must keep

- The core requirement that stored corrections only matter operationally when they fire before repeated mistakes or high-risk actions (`kb/theory/designing-agent-memory-systems.md` and `kb/theory/promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md` rely on this menu of firing channels).
- The five activation methods (always-loaded, on-reference, on-invoke, on-situation typed cues, symbolic enforcement).
- The behavioral-faithfulness boundary: entering context does not establish behavioral uptake, backed by bounded examples (Self-Evolvers, Synapptic, and Gao & Chen kept explicitly bounded as hypotheses).
- Links to `kb/theory/knowledge-storage-does-not-imply-contextual-activation.md` and `kb/theory/fixed-review-rules-must-identify-when-incident-lessons-apply.md` for deeper theory.

## Must exclude

- Expanding this card into a full theoretical treatise on activation regress or elicitation (delegate deep derivations to top-level `kb/theory/` notes).
- Treating documentation hypotheses or single-system illustrations as proven universal activation guarantees.

## Reserved decisions

- Retitling, relocating, or folding this card out of the 11-requirement inventory.
- Changing dependent notes or source ingests.
