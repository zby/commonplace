---
type: types/write-brief.md
description: "Commission for make-authority-explicit.md: compact requirement card specifying per-operation memory authority, team topology, tenancy enforcement, and risk-graded review"
---

# Brief: make-authority-explicit

## Intent

Serve as a compact operational requirement card (~35–55 lines) in the `agent-memory-requirements/` inventory: state why a memory architecture must explicitly assign authority across every memory operation, multi-agent topology, and tenant boundary, scaled to risk and verification strength, and supply evaluation questions for auditing authority governance.

## Must keep

- The per-operation authority list (`read, write, promote, activate, enforce, revise, and retire`) and authority as load-bearing governance (`kb/theory/designing-agent-memory-systems.md` and `kb/theory/adaptation-taxonomies-by-optimization-locus-omit-artifact-governance.md` rely on this).
- Risk-graded review grounded in `kb/theory/the-boundary-of-automation-is-the-boundary-of-verification.md` and strongest governance for high-priority `system-definition artifacts` and symbolic policies.
- Concrete, accurately scoped system illustrations (WUPHF vs. `cq` local-drain gap; SAGE REST recall path with uninspected full transport enforcement; OpenViking backend-dependent filters; Hindsight unauthenticated default tenant check).

## Must exclude

- Any attribution of an "agency trilemma" to `kb/agent-memory-systems/agentic-memory-systems-comparative-review.md` (that review contains no such trilemma).
- Expanding this card into a full standalone treatise on multi-agent access control or warranted autonomy (delegate deep theory to top-level `kb/theory/` notes).

## Reserved decisions

- Retitling, relocating, or folding this card out of the 11-requirement inventory.
- Changing dependent notes or referenced system analyses.
