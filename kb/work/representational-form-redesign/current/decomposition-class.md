---
description: "Definition — decomposition class sorts an artifact as exact, idealized or none by which decomposition answers a question; it is derived from representational form, consumer, question and budget."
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
| **None** | No available decomposition answers Q within B, so the system is probed | A trained checkpoint; a stripped binary whose source is not available; a 5M-line coupled codebase |

Two things can make a decomposition idealized instead of exact.

- **The consumer.** The class is exact when the consumer is a mechanism built to apply the rules, such as an interpreter or a validator. It is idealized when the consumer works from what the units mean and departs from the rules from time to time, as a human or a model does. The rules then describe the consumer to first order. One Python file is therefore exact under its interpreter and idealized when a model reads it.
- **The decomposition.** A decomposition that an inspector recovers or constructs is exact only where it is checked against the artifact. A heuristic lift of a stripped binary, or an interpretability decomposition of weights, is idealized even though the consumer is a mechanism: its rules model what the mechanism computes.

An idealized decomposition is warranted only when it fits B and passes idealization assessment for Q: a declared use, named omitted mechanisms (including interference between parts that share an unscoped context), an empirically probed bound on the exceptions in composed context, and explanatory dominance ([domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md); [English can approximate a model-defined prompt language](../../../theory/english-can-approximate-a-model-defined-prompt-language.md)). A question that tolerates no exceptions, such as a security guarantee, rejects idealized decompositions.

## Decomposition, atom and budget

A **recursive decomposition** (*decomposition* for short) analyses a system without running every case. It splits the system into parts, gives each part a local rule, and composes those rules toward Q. Parts are split again until each is an **atom**: a part whose whole rule fits B for Q. A system small enough to understand whole is itself an atom, so a 4-weight model is exact. Running the system on one input observes one outcome and is not a decomposition.

A decomposition is **available** when an inspector can obtain and use it within B. It may be the artifact's own structure, a recovered or constructed decomposition, or a checked proxy such as a proof certificate or a proved sound abstraction ([an inspector reading less than an artifact needs non-reading warrant for the rest](../../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md)). A proved sound abstraction is an exact decomposition that coarsens: it can be silent on Q, but it never gives a false answer.

The budget counts whatever costs bind the inspector, for example obtaining parts, holding rules, composing them, bounding exceptions or checking. Some costs bind at each step and some in total, and a decomposition must meet both limits ([feasibility is the heaviest fork's net load](../../../theory/feasibility-is-the-heaviest-forks-net-load.md); [pre-inspection dependency structure predicts accurate local reading](../../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)). Scale, missing intermediate parts and obfuscation are causes of the none class, not classes of their own ([symbolic specification does not guarantee affordable inspection](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md)). Existing notes call a system in the none class *opaque* for Q and B; that usage names this class, not a separate question.

## Scope

Use the class whenever an argument draws a prediction about inspection, review evidence or analysis from what an artifact is. State the question and budget, or use the default the context declares. "A prompt is idealized" is shorthand for "idealized for most behavioral questions at a modest budget".

The class is per question. A 5M-line coupled codebase is none for a global behavioral question and exact for a question about one module.

The class is a fact about what an inspector can do now, not about the artifact alone. It also depends on what else the inspector holds. A published decompiler or interpretability dictionary makes a decomposition available and can change the class.

A stripped binary shows this. Its source, when the inspector has it, is a decomposition of the binary by proxy. The class then depends on the tie between the two:

| What the inspector holds | Class of the binary |
|---|---|
| The source, with a checked tie to the binary, such as a reproducible build | Exact, read from the source |
| The source, with only a claim that the binary was built from it | Idealized: the binary is assumed to behave as the source says. A question that tolerates no exceptions, such as whether the binary carries a backdoor, rejects this |
| No source | None, until a recovery is made |

A checkpoint differs. Its training code and data may be available, and they are not a decomposition of what the weights compute.

Moves between classes:

- **[Codification](../../../theory/definitions/codification.md)** moves an operation from idealized to exact.
- **Stripping or obfuscating** moves an artifact from exact to none.
- **Decompiling, or building and testing an interpretability decomposition,** moves an artifact from none to exact or idealized, for the questions the result answers.
- **Adopting a model package** changes nothing: a prompt is idealized before and after.

The exact class assumes a mechanism with no bugs and no hardware faults. Taken literally, that assumption is also an idealization. This definition makes it without qualifying each use of "exact". It matters only for unusually strict uses, such as security work that must price induced memory faults.

## From representational form to the class

Representational form is the simplest fact about an artifact: the notation it is written in. The decomposition class is derived from it, in this order:

1. **Form** says which units come with the notation. A `formal-symbolic` notation has units with rules a mechanism can apply. A `natural-language` notation has units with conventional meanings. A `distributed-parametric` notation has no units above arithmetic.
2. **The consumer** says how those units are followed. A mechanism built for the notation applies the rules. A human or a model works from the meanings.
3. **The question and the budget** say whether composing those units reaches an answer, or whether another decomposition must be obtained.

The usual results are:

| Form | Consumer | Usual class |
|---|---|---|
| `formal-symbolic` | A mechanism built for the notation | Exact |
| `formal-symbolic` | A model or a human | Idealized |
| `natural-language` | A model or a human | Idealized |
| `distributed-parametric` | Its runtime | None, unless the artifact is small enough to be an atom |

The form does not settle the class. The artifact's own structure also matters, because one form covers notations with very different units. Python source and a stripped binary are both `formal-symbolic` under a mechanism. Python's units are functions and modules, and the class is usually exact. A stripped binary's units are single instructions, so for almost any question nothing short of the whole can be composed. Without its source, the class is none. A new artificial language written for models is `formal-symbolic` and idealized. Because form names only the notation, none of these cases strains its name.

The three forms are not an exhaustive classification. They name the notations Commonplace meets most often. A notation that fits none of them, such as a diagram or an image, is described directly. The three classes are exhaustive: for a stated consumer, question and budget, a decomposition answers exactly, answers with conceded exceptions, or does not answer.

## Exclusions

- **Not the governing reference.** The [governing reference](./governing-reference.md) settles what counts as right execution and who is at fault when the consumer departs. Holding a consumer to rules does not make a decomposition exact. Whether departures occur depends on the consumer.
- **Not [representational form](../../../theory/definitions/representational-form.md).** Representational form names the notation an artifact is written in: `formal-symbolic`, `natural-language` or `distributed-parametric`. It depends on nothing but the artifact. The class is worked out from the form together with the artifact's structure, the consumer, the question and the budget (see below).
- **Not [addressability](../../../theory/definitions/addressable-theory.md).** A 5M-line codebase and a checkpoint can share the none class for a global question, yet the codebase still has functions an author can point at and edit. Addressability and the notation label record that difference.
- **Not black-box access.** A black box has inaccessible internals. A system in the none class may be fully open to view; no available decomposition answers Q within B.

## Misuse Cases

- Stating a class without a question, budget and consumer, and without a declared default that supplies them.
- Calling a decomposition exact because users hold the consumer to the rules, when the consumer is a model or human that departs from them.
- Calling a prompt exact, or codified, because a model package was adopted or outputs repeat under a pinned model.
- Treating representational form as the class, for example calling any `formal-symbolic` artifact exact or any `distributed-parametric` artifact none.
- Treating passive probe decodability in weights as an available decomposition; constructed parts need an interventional test on a stated input set.
- Treating an idealized decomposition as enough for a question that tolerates no exceptions.

---

Relevant Notes:

- [representational form](./representational-form.md) — extends: the notation, which is the first input to the class
- [governing reference](./governing-reference.md) — contrasts: what settles conformance and fault, separate from the class
- [coarsening goes silent where idealization concedes exceptions](./coarsening-goes-silent-where-idealization-concedes-exceptions.md) — extends: why an exact decomposition can be silent while an idealized one answers with exceptions
- [probe decodability does not establish a causal part in weights](./probe-decodability-does-not-establish-a-causal-part-in-weights.md) — extends: what a constructed decomposition of weights must pass before the class leaves none
- [codification](../../../theory/definitions/codification.md) — defined-in: the move from the idealized class to the exact class
- [addressable theory](../../../theory/definitions/addressable-theory.md) — contrasts: which units an author can point at and edit, separate from which decomposition answers a question
- [prompting changes failure diagnosis with the semantic reference](../../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — contrasts: the governing reference decides fault, not the decomposition class
- [symbolic specification does not guarantee affordable inspection](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: develops the budget's costs and the causes of the none class
- [English can approximate a model-defined prompt language](../../../theory/english-can-approximate-a-model-defined-prompt-language.md) — extends: develops the idealized class for English prompts
- [locating an intervention point does not establish safe repair](../../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md) — extends: questions about lasting edits need a separate warrant from questions about behavior
