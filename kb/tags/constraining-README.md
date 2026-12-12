---
description: "Find notes on narrowing or ranking permitted readings and behaviors, settling disputed boundaries, and reopening choices. Includes when mechanical enforcement changes permission and when it does not."
type: types/tag-readme.md
---

# constraining

[Constraining](../theory/definitions/constraining.md) commits a choice that narrows or ranks valid readings or behaviors, or settles a disputed boundary. Relaxing reopens choices such a commitment closed. Assign this tag when an artifact substantively addresses these changes or distinguishes them from changes that leave permission and preference intact. Selecting one output, improving accuracy, or enforcing a settled rule more reliably is not itself constraining. [LLM reliability](./llm-reliability-README.md) covers output deviations and their correction more broadly; constraining is one possible response. A child of [learning-theory](./learning-theory-README.md).

## Definitions and distinctions

- [constraining](../theory/definitions/constraining.md) — what can change: the meaning of a rule, when it applies, or what satisfies it
- [program refinement](../theory/definitions/program-refinement.md) — how to judge whether a narrowing preserves the original requirement
- [codification](../theory/definitions/codification.md) — rewriting a decision for mechanical application can constrain choices or preserve them
- [prompting changes failure diagnosis with the semantic reference](../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — the foundation: two accounts of prompting, under which an instruction permits several behaviors and the executor produces one

## Instances and techniques

- [Selecting an LLM output fixes a result, not its interpretation](../theory/selecting-an-llm-output-fixes-a-result-not-its-interpretation.md) — boundary case: selection fixes result identity; it counts as constraining only when adoption also narrows which interpretations remain operative
- [spec mining as codification](../theory/spec-mining-as-codification.md) — use repeated behavior to identify candidate rules; recurrence does not show that the rules should be required
- [error messages that teach are a constraining technique](../theory/error-messages-that-teach-are-a-constraining-technique.md) — in agent systems the error channel is an instruction channel
- [methodology enforcement can constrain activation or response](../theory/methodology-enforcement-is-constraining.md) — review gates and validators can change when a rule applies or what satisfies it, or enforce the same rule more reliably

## Deciding and reversing

- [codify-versus-LLM decision heuristics](../theory/codify-versus-llm-decision-heuristics.md) — four lenses on the codify-vs-LLM decision, with evidence they come apart at the edges
- [specification strategy should follow where understanding lives](../theory/specification-strategy-should-follow-where-understanding-lives.md) — when to commit: before execution, during execution, or after repeated observation
- [progressive constraining commits only after patterns stabilize](../theory/progressive-constraining-commits-only-after-patterns-stabilize.md) — use stability to identify a candidate, then check it against the requirement before committing
- [Code and prompts can share a unified interface so programmers choose between them as systems evolve](../theory/a-unified-interface-lets-programmers-choose-prompts-or-code.md) — how to keep prompt-to-code codification, prototyping, and relaxing local to a binding while guarding against asymmetric leaks
- [codification and relaxing navigate the bitter lesson boundary](../theory/codification-and-relaxing-navigate-the-bitter-lesson-boundary.md) — why a replacement is relaxing only when it reopens choices
- [operational signals that a component is a relaxing candidate](../theory/operational-signals-that-a-component-is-a-relaxing-candidate.md) — signals for investigating whether a rule excludes useful alternatives
- [open-ended knowledge work shares one epistemic layer across roles](../theory/open-ended-knowledge-work-shares-one-epistemic-layer-across-roles.md) — why conversion needs the derivable/decided split recorded: only a decided resolution is a bet, and only a recorded bet can name its relaxing trigger in advance

## Related Tags

- [continual-learning](./continual-learning-README.md) — the post-release change constraining absorbs; the verifiability gradient locates constrained artifacts
