---
description: "The natural-language part of project state may specialize general search heuristics already represented in an LLM's weights by supplying current intent, theory, branch history, and constraints"
type: types/note.md
traits: [title-as-claim]
tags: [context-engineering, self-improving-systems, theory-builder, improvement-loop, learning-theory]
connected: "2026-08-30"
---

# Natural-language project state may specialize weight-resident search heuristics

A pretrained language model may already contain general heuristics for noticing
anomalies, generating alternatives, ranking promising directions, selecting
probes, persisting, and backtracking. It does not already contain the current
state of a particular project.

The conjecture is that retained natural language can specialize those general
heuristics by supplying the project's intent, working theory, prior branches,
failures, commitments, and constraints. The language need not encode a complete
search procedure. The weights may supply the general competence while the
retained natural-language state determines how it applies here.

This note isolates one part of project state, not the whole state available to
an agent. Source code, tests, schemas, configuration, execution traces, and other
symbolic artifacts also constrain search. The natural-language contribution
becomes operative when context assembly places it in a prompt; the resulting
semantic operation is instantiated jointly by that prompt and the model's
weights. [Code complements the weight–prompt pair with independently executed
symbolic operations](./code-complements-weight-prompt-with-symbolic-operations.md).

The relevant evidence is behavioral. Withholding, replacing, or perturbing the
natural-language state while holding the model, symbolic project state, tools,
and task fixed should change branch choices and their later consequences. A
plausible explanation that leaves search unchanged does not establish the
conjecture.

## Scope

- This is an empirical conjecture, not a claim that current models already
  allocate open-ended search effectively.
- A retained natural-language artifact is not automatically a prompt. It joins
  the weight–prompt operation only when supplied as model input.
- Showing that code or other project information improves search does not by
  itself establish the distinctive contribution of theory-level organization.
- Specializing search heuristics does not give the resulting choices acceptance
  authority.

---

Relevant Notes:

- [Lightweight search control allocates further search without licensing adoption](./lightweight-search-control-does-not-license-adoption.md) — grounds: identifies the limited authority of the specialized heuristics
- [A compact cue can activate a methodology already in model weights](./a-compact-cue-can-activate-a-methodology-already-in-model-weights.md) — grounds: shows how compact language can select a larger behavioral pattern already represented in weights
- [A capable agent needs methodology selection, not just relevant knowledge](./capable-agents-need-methodology-selection.md) — extends: distinguishes selecting a governing method from merely supplying relevant facts
- [Holding a program theory means sustaining coherent search under delayed feedback](./program-theory-sustains-search-under-delayed-feedback.md) — extends: develops working theory into program-specific control over proposal, failure interpretation, backtracking, and revision
- [Knowledge storage does not imply contextual activation](./knowledge-storage-does-not-imply-contextual-activation.md) — grounds: separates supplying retained state to the prompt from showing that it changes search behavior
- [An experiment identifies only the contrast it actually runs](./an-experiment-identifies-only-the-contrast-it-actually-runs.md) — grounds: bounds the proposed withholding and replacement test to the state components varied while other search conditions remain fixed
- [The 2026-08-30 Commonplace revision used retained theory to guide computational search](./evidence/commonplace-revision-used-theory-guided-computational-search.md) — evidenced-by: records a bounded human-inclusive case while preserving the absence of a matched intervention on retained project state
