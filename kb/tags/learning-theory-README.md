---
description: "How systems learn, verify and improve: what changes across runs, which lessons to keep, why mistakes recur and what a check can establish."
type: types/tag-readme.md
---

# Learning theory

Use this tag for substantive work on how systems learn, verify or improve. It covers accumulation and generalization, learning after deployment, memory, error correction and self-improvement. A [selection-based view](../theory/definitions/selection-based-learning.md) asks what favors some alternatives over others. In a proposal-selection loop, evaluation can reject a proposed change. Acceptance alone doesn't show that later work improved. Learning can also happen through direct updates, and the learner need not revise its own organization.

Work that meets any of the seven child areas' inclusion rules below also qualifies. That includes definitions, mechanisms and boundary cases, even when the system under study never learns. Mention alone doesn't qualify. For how to design a comparison, see [evaluation](./evaluation-README.md); for what to put in one model call, see [context engineering](./context-engineering-README.md). Neither question alone establishes a learning-theory topic.

[What should one generation of AI agents leave for the next?](../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md) introduces Commonplace’s research program on what agents inherit at fixed model weights and across upgrades.

## Which child area fits?

- [Continual learning](./continual-learning-README.md) — what changes or gets forgotten across successive experiences, in the model's weights or elsewhere?
- [Self-improving systems](./self-improving-systems-README.md) — when does evidence change how the system itself operates? Start here for improvement loops, reflection and autonomy.
- [Agent memory](./agent-memory-README.md) — what survives a session, how is it retrieved and when can it contaminate later work?
- [Artifact analysis](./artifact-analysis-README.md) — where does a retained instruction live, what form does it take, where did it come from and what gives it authority?
- [Discovery](./discovery-README.md) — how do we propose, test and accept an explanation that goes beyond the examples?
- [Constraining](./constraining-README.md) — which choices should a convention settle, which should code enforce and which should we reopen?
- [LLM reliability](./llm-reliability-README.md) — how do model outputs depart from requirements, and how can we detect, prevent or correct those errors?

## What changed if the model stayed the same?

- [Did the system learn?](../theory/learning-is-not-only-about-generality.md) — Simon's definition includes doing the same job faster, more cheaply or more reliably, even if the system handles no new cases.
- [Follow feedback across runs](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) — a failure can change a prompt, rule or tool that later runs use without changing model weights. [Personalization](../theory/memory-backed-personalization-can-look-like-model-improvement.md) can make a model appear more capable when the system just knows more about one user.
- [Compare learning timescales](../theory/llm-learning-phases-fall-between-human-learning-modes.md) — how training and adaptation within a conversation compare with human learning. For a historical comparison of systems that reuse their own run records, see [trace-learning techniques](../agent-memory-systems/trace-learning-techniques-in-related-systems.md).
- [Reassess old notes after a model upgrade](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md) — a stronger model may no longer need a reminder, but it still needs a record of local decisions.

## A run succeeded. What should we keep?

- [Keep the case or teach a rule?](../theory/checked-outcome-licenses-episode-retention-not-abstraction.md) — a checked result can justify saving the episode. Did the recorded steps produce it, and where else would that explanation hold?
- [Does the lesson add anything?](../theory/choosing-what-to-learn-requires-both-validity-and-learning-value-gates.md) — even sound advice may duplicate a capability the learner already has.
- [Recognition before linking](../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) — seeing the same structure in different cases costs more than recording the connection. Naming it can make the next match cheaper.
- [Explanatory-reach](../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md) — what questions beyond the original one can the explanation help answer? The [discovery lifecycle](../theory/definitions/discovery-lifecycle.md) follows a conjecture from proposal through testing.
- [From theory to procedure](../theory/theory-and-methodology-form-a-two-layer-execution-system.md) — when routine instructions don't cover the case, return to the theory behind them. Compare [constraining](../theory/definitions/constraining.md) with [extracting a specialized procedure](../theory/constraining-and-extraction-both-trade-generality-for-reliability.md) when trading breadth for speed, cost or reliability.

## We recorded a fix. Why did the mistake recur?

- [Storage, retrieval and use](../theory/knowledge-storage-does-not-imply-contextual-activation.md) — was the lesson available, did the agent see it, and did seeing it change the decision?
- [Turn the incident into a check](../theory/oracle-accumulation-improves-the-selection-environment.md) — compare telling the next agent what to do with screening future proposals for the same defect.
- [Which instruction should change?](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) — trace a failure back through interacting rules when the result doesn't identify the culprit.
- [Single-loop and double-loop learning](../theory/definitions/single-loop-and-double-loop-learning.md) — can the learner change the criterion for accepting a proposal or only find better ways to meet it?
- [Accumulation or compounding?](../theory/improvements-can-accumulate-without-compounding.md) — did earlier gains persist, or did they also make the next improvement easier? Look for [evidence in later work](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md), beyond the score that won acceptance.

## What did the check actually establish?

- [The verifiability gradient](../theory/verifiability-gradient.md) — how hard is it to check the answer, reset and retry? Even a [cheap, reliable check](../theory/oracle-strength-spectrum.md) can target the wrong property.
- [Diagnose a prompt failure](../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — did execution deviate from the agreed meaning, or did the request itself miss the need? [Choosing a reference](../theory/a-governing-reference-fixes-conformance-not-notation.md) fixes what counts as conformance, regardless of notation.
- [Do two implementations mean the same thing?](../theory/implementations-do-not-establish-shared-semantics.md) — agreement on tests supports a limited claim, not shared meaning for all inputs.
- [Program refinement](../theory/definitions/program-refinement.md) — does the new version permit only behaviors the old one allowed? An unchecked rewrite is still a candidate.
- [When can I inspect one part in isolation?](../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md) — a conjecture about dependencies visible before inspection and the accuracy of interface summaries.
- [Finding a fault versus verifying a repair](../theory/locating-an-intervention-point-does-not-establish-safe-repair.md) — locating an editable unit doesn't show that changing it preserves everything else that must still work.

## Related Tags

- [Document system](./document-system-README.md) — how document types and schemas constrain what a writer can express and what a validator can check.
