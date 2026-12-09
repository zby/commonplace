---
description: "Definition — decomposition class sorts an artifact under a consumer, for a question and budget, as exact, idealized or none by which decomposition answers the question; it replaces representational form."
type: types/definition.md
brief: decomposition-class.brief.md
tags: [learning-theory, artifact-analysis]
---

# Decomposition class

The **decomposition class** of an artifact says which decomposition is available to answer a question Q about it within a budget B. It is stated for the artifact under a named consumer, such as an interpreter, a validator, a model or a human reader. There are three classes: **exact**, **idealized** and **none**. Commonplace needs the class because it tells an evaluator what to do: answer Q from the decomposition, probe the parts to bound their exceptions and then compose, or probe the whole system.

## The three classes

| Class | Meaning | Examples, for a class-wide behavioral question at a modest budget |
|---|---|---|
| **Exact** | An available decomposition answers Q, and its rules are the ones the consumer applies, or rules proved to cover them | A Python validator under its interpreter; a schema under its validator; a 4-weight linear model |
| **Idealized** | An available decomposition answers Q, and its rules are a first-order model of what the consumer does, with exceptions conceded and bounded | A prompt under a model, whether or not the model package is adopted; code or YAML read by a model; steps followed by a real clerk |
| **None** | No available decomposition answers Q within B, so the system is probed | A trained checkpoint; a stripped binary; a 5M-line coupled codebase |

Two things can make a decomposition idealized instead of exact.

- **The consumer.** The class is exact when the consumer is a mechanism built to apply the rules, such as an interpreter or a validator. It is idealized when the consumer works from what the units mean and departs from the rules from time to time, as a human or a model does. The rules then describe the consumer to first order. One Python file is therefore exact under its interpreter and idealized when a model reads it.
- **The decomposition.** A decomposition that an inspector recovers or constructs is exact only where it is checked against the artifact. A heuristic lift of a stripped binary, or an interpretability decomposition of weights, is idealized even though the consumer is a mechanism: its rules model what the mechanism computes.

An idealized decomposition is warranted only when it fits B and passes idealization assessment for Q: a declared use, named omitted mechanisms (including interference between parts that share an unscoped context), an empirically probed bound on the exceptions in composed context, and explanatory dominance ([domain pricing routes an exception to idealization assessment but does not decide it](../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md); [English can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md)). A question that tolerates no exceptions, such as a security guarantee, rejects idealized decompositions.

## Decomposition, atom and budget

A **recursive decomposition** (*decomposition* for short) analyses a system without running every case. It splits the system into parts, gives each part a local rule, and composes those rules toward Q. Parts are split again until each is an **atom**: a part whose whole rule fits B for Q. A system small enough to understand whole is itself an atom, so a 4-weight model is exact. Running the system on one input observes one outcome and is not a decomposition.

A decomposition is **available** when an inspector can obtain and use it within B. It may be the artifact's own structure, a recovered or constructed decomposition, or a checked proxy such as a proof certificate or a proved sound abstraction ([an inspector reading less than an artifact needs non-reading warrant for the rest](../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md)). A proved sound abstraction is an exact decomposition that coarsens: it can be silent on Q, but it never gives a false answer.

The budget counts whatever costs bind the inspector, for example obtaining parts, holding rules, composing them, bounding exceptions or checking. Some costs bind at each step and some in total, and a decomposition must meet both limits ([feasibility is the heaviest fork's net load](../../theory/feasibility-is-the-heaviest-forks-net-load.md); [pre-inspection dependency structure predicts accurate local reading](../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)). Scale, missing intermediate parts and obfuscation are causes of the none class, not classes of their own ([symbolic specification does not guarantee affordable inspection](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md)). Existing notes call a system in the none class *opaque* for Q and B; that usage names this class, not a separate question.

## Scope

Use the class whenever an argument draws a prediction about inspection, review evidence or analysis from what an artifact is. State the question and budget, or use the default the context declares. "A prompt is idealized" is shorthand for "idealized for most behavioral questions at a modest budget".

The class is per question. A 5M-line coupled codebase is none for a global behavioral question and exact for a question about one module.

The class is a fact about what an inspector can do now, not about the artifact alone. A published decompiler or interpretability dictionary makes a decomposition available and can change the class.

Moves between classes:

- **[Codification](../../theory/definitions/codification.md)** moves an operation from idealized to exact.
- **Stripping or obfuscating** moves an artifact from exact to none.
- **Decompiling, or building and testing an interpretability decomposition,** moves an artifact from none to exact or idealized, for the questions the result answers.
- **Adopting a model package** changes nothing: a prompt is idealized before and after.

The exact class assumes a mechanism with no bugs and no hardware faults. Taken literally, that assumption is also an idealization. This definition makes it without qualifying each use of "exact". It matters only for unusually strict uses, such as security work that must price induced memory faults.

## Exclusions

- **Not the governing reference.** The [governing reference](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) settles what counts as right execution and who is at fault when the consumer departs. Holding a consumer to rules does not make a decomposition exact. Whether departures occur depends on the consumer.
- **Not the notation.** The labels `formal-symbolic`, `natural-language` and `distributed-parametric` describe what an artifact is written in. That fact does not depend on the question, budget or consumer. The labels predict nothing by themselves; they say which class is usually available: exact, idealized or none.
- **Not [addressability](../../theory/definitions/addressable-theory.md).** A 5M-line codebase and a checkpoint can share the none class for a global question, yet the codebase still has functions an author can point at and edit. Addressability and the notation label record that difference.
- **Not black-box access.** A black box has inaccessible internals. A system in the none class may be fully open to view; no available decomposition answers Q within B.

## Misuse Cases

- Stating a class without a question, budget and consumer, and without a declared default that supplies them.
- Calling a decomposition exact because users hold the consumer to the rules, when the consumer is a model or human that departs from them.
- Calling a prompt exact, or codified, because a model package was adopted or outputs repeat under a pinned model.
- Treating a notation label as the class, for example calling any `formal-symbolic` artifact exact or any `distributed-parametric` artifact none.
- Treating passive probe decodability in weights as an available decomposition; constructed parts need an interventional test on a stated input set.
- Treating an idealized decomposition as enough for a question that tolerates no exceptions.

---

Relevant Notes:

- [codification](../../theory/definitions/codification.md) — defined-in: the move from the idealized class to the exact class
- [addressable theory](../../theory/definitions/addressable-theory.md) — contrasts: which units an author can point at and edit, separate from which decomposition answers a question
- [prompting changes failure diagnosis with the semantic reference](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — contrasts: the governing reference decides fault, not the decomposition class
- [symbolic specification does not guarantee affordable inspection](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: develops the budget's costs and the causes of the none class
- [English can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md) — extends: develops the idealized class for English prompts
- [locating an intervention point does not establish safe repair](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md) — extends: questions about lasting edits need a separate warrant from questions about behavior
