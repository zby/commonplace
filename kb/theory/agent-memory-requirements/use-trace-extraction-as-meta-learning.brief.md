---
type: types/write-brief.md
description: "Commission for use-trace-extraction-as-meta-learning.md: compact requirement card governing post-hoc trace mining by oracle strength, memory evolution, and readable-versus-parametric boundaries"
---

# Brief: use-trace-extraction-as-meta-learning

## Intent

Serve as a compact operational requirement card (~35–55 lines) in the `agent-memory-requirements/` inventory: state why after-the-fact trace extraction must stratify candidates by oracle strength, support revising existing memory rather than only appending, and keep readable-artifact promotion distinct from learned parametric memory policies, with evaluation questions for auditing extraction pipelines.

## Must keep

- The oracle-strength gradient across extraction signals (explicit corrections > silent failures > distributed preferences/procedures > weak-oracle discoveries and syntheses) and preventing weak-oracle candidates from receiving durable authority by default (`kb/theory/designing-agent-memory-systems.md` relies on this).
- The readable-artifact versus distributed-parametric boundary (AgeMem bounded to strong-oracle domains, linked to `codification-and-relaxing-navigate-the-bitter-lesson-boundary.md`).
- Memory evolution (updating, splitting, merging, or contextualizing nearby old memory rather than append-only extraction), illustrated by A-MEM, Hindsight, and Cludebot.

## Must exclude

- Expanding this card into a full survey of trace-mining systems (that lives in `kb/agent-memory-systems/trace-learning-techniques-in-related-systems.md`) or a standalone theory essay.
- Figurative wording flagged in review ("while understanding was live", "masquerade as durable knowledge").

## Reserved decisions

- Retitling, relocating, or folding this card out of the 11-requirement inventory.
- Changing dependent notes or referenced system analyses.
