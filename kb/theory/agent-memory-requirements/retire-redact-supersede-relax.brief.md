---
type: types/write-brief.md
description: "Commission for retire-redact-supersede-relax.md: compact requirement card covering active lifecycle operations, relaxation, and temporal validity for memory artifacts"
---

# Brief: retire-redact-supersede-relax

## Intent

Serve as a compact operational requirement card (~35–55 lines) in the `agent-memory-requirements/` inventory: state why learning is incomplete without active forgetting, redaction, supersession, retirement, relaxation, and (where needed) queryable temporal validity, and give concrete failure modes and evaluation questions for auditing memory lifecycle processes.

## Must keep

- Context efficiency as lifecycle work: stale artifacts compete for attention, search rank, review time, or behavioral authority (`kb/theory/designing-agent-memory-systems.md` and `kb/theory/adaptation-taxonomies-by-optimization-locus-omit-artifact-governance.md` rely on this).
- Active enforcement requirement: lifecycle metadata matters only when processes act on it, illustrated by Graphiti (withdrawal without default current-state filtering), cass-memory (state transitions and decay), and REM (unwired schema columns).
- Both relaxation (hardened rule back to natural language) and temporal validity ("what was true then?" vs. "what is current?").
- Plain gloss of `cues` on first mention linked to `activate-behavior-changing-memory.md`.

## Must exclude

- Expanding this card into a full standalone treatise on relaxation or temporal databases (delegate deep theory to top-level `kb/theory/` notes such as `codification-and-relaxing-navigate-the-bitter-lesson-boundary.md`).
- Unexplained jargon phrases like "activated policy surfaces".

## Reserved decisions

- Retitling, relocating, or folding this card out of the 11-requirement inventory.
- Changing dependent notes or referenced system analyses.
