---
description: "Definition — decomposition class sorts a case as exact, idealized or opaque by the strongest recursive decomposition available to an inspector for a stated question, consumer and budget."
type: types/definition.md
brief: decomposition-class.brief.md
tags: [learning-theory, artifact-analysis]
---

# Decomposition class

The **decomposition class** says which grade of [recursive decomposition](./recursive-decomposition.md) is available to an inspector for one case. A case is an artifact under a named consumer, a question Q, a budget B and what the inspector holds. There are three classes:

| Class | Meaning | Examples, for a behavioral question across the artifact's inputs at a modest budget |
|---|---|---|
| **Exact** | An available exact decomposition settles Q | A Python validator under its interpreter; a schema under its validator; a 4-weight linear model |
| **Idealized** | No exact decomposition settles Q, and an available idealized one answers it within Q's tolerance | A prompt under a model; code or YAML read by a model; steps followed by a clerk |
| **Opaque** | No available decomposition answers Q within its tolerance | A trained checkpoint; a stripped binary whose source is not available; a 5M-line coupled codebase |

Commonplace needs the class because it tells an evaluator where an answer can come from. In the exact class the answer is read from the decomposition. In the idealized class it is composed from the parts' rules, within a bound that was measured with the parts composed. In the opaque class evidence about the whole system is all there is, usually from probing it.

## Assigning the class

1. **Fix the case.** Name the operative part, the consumer, the question, the budget and what the inspector holds. The question has three parts: the input domain, the property asked about, and the tolerance for exceptions. Where the tolerance is a rate or a cost, state the input stream it is measured over. What the inspector holds includes sources, certificates, proofs, tools and knowledge of what the units mean.
2. **List the decompositions available within B.** A decomposition is available when the inspector holds it or can obtain and use it within B. Start with the units that the notation and the artifact's structure supply. Add any recovered or constructed decomposition and any checked proxy.
3. **Select.** The class is exact if any listed decomposition settles Q exactly. Otherwise it is idealized if any answers Q within its tolerance. Otherwise it is opaque.

A decomposition that is silent on Q does not count in step 3. Step 3 also gives one class when several decompositions answer: an inspector who holds both a proof and a cheaper sampled rule is in the exact class.

Two states of a review are not classes. A case nobody has checked is **not assessed**. A candidate decomposition, such as a claimed source, is **unverified** until it is checked or its discrepancies are bounded.

## What decides the class

The evidence for the particular question decides. The kind of artifact and the kind of consumer are usual causes and not the test.

The usual cases are these. A mechanism built to apply an artifact's rules, such as an interpreter, gives an exact decomposition. A human or a model does not apply the rules mechanically, and its outputs depart from them from time to time, so the rules describe it to first order and the decomposition is idealized. A decomposition that is recovered or constructed, such as a heuristic lift of a binary or an interpretability dictionary, is idealized unless it is checked against the artifact.

The question can reverse each of them:

- **A mechanism can leave a question unsettled.** An interpreter applies a program's rules exactly. Whether the program terminates on every input may still not be settled within B, and the class for that question is opaque.
- **A model can be exact for a question.** Take a model whose decoder is restricted by a grammar to two tokens. For *"can it emit a third token?"* the class is exact, read from the decoder's rule. For *"which of the two will it emit?"* it is idealized at best.
- **A human choice can be an input, not a rule.** A workflow step that waits for a human approval is exact for what happens after the approval.

The class also depends on what the inspector holds. Take a stripped binary and the question *"does it ever write outside its working directory?"*, which tolerates no exceptions. With the source, a checked tie between source and binary, and the compiler's semantics, the class is exact if reading the source settles the question. With a source that is only claimed to match, the source is an unverified candidate, and clean test runs cannot show that no run writes outside. With nothing else in hand the class is opaque. Some questions need no source at all: the return value of a short straight-line routine is read from its instructions.

*Opaque* is relative to the case. It says that nothing this inspector holds, or can obtain within B, answers Q within its tolerance. It does not say that no decomposition could ever be found, and it is not a property of the artifact. A 5M-line coupled codebase is opaque for a global behavioral question and exact for a question about one module.

## Scope

Use the class whenever an argument draws a conclusion about inspection, review evidence or analysis from what an artifact is. State the case, or use a default the context declares. "A prompt is idealized" is shorthand for "idealized for most behavioral questions at a modest budget".

Editing is the common use. [Representational form](./representational-form.md) says what an author edits. Whether an edit is meaningful, in the sense that its effect can be predicted, is a question about the edit, and the class for that question gives the answer.

The form suggests a usual class and does not settle it:

| Form | Consumer | Usual class |
|---|---|---|
| `formal-symbolic` | A mechanism built for the notation | Exact |
| `formal-symbolic` | A model or a human | Idealized |
| `natural-language` | A model or a human | Idealized |
| `distributed-parametric` | Its runtime | Opaque, unless the artifact is small enough to be an atom |

Artifacts of one form can differ in the units they supply. Python source supplies functions and modules. A stripped binary has lost the names and boundaries of its routines, and a checkpoint never had task-level units. For a question about overall behavior both are usually opaque for that reason, until units are recovered or constructed. An assembly program sits between: its class depends on how much of the structure its author wrote the question can use.

A change moves the class only when it changes which decomposition answers the question. These examples hold the question fixed:

- **Rewriting a rule for a mechanism.** Rewriting *"require approval"* as a validator moves *"is an approval present?"* from idealized to exact. It does not move *"is the approval adequate?"*.
- **Stripping or obfuscating** moves a question that was read from the source structure from exact to opaque.
- **Decompiling, or building and testing an interpretability decomposition,** moves the questions the result answers from opaque to exact or idealized.
- **Adopting a model package**, a pinned model with its decoding procedure, as the governing reference moves nothing by itself. The same evidence for the same question supports the same class before and after.

The exact class assumes an execution model: a mechanism with no bugs and no hardware faults. Taken literally, that assumption is also an idealization. This definition makes it without qualifying each use of "exact". It matters only for unusually strict uses, such as security work that must price induced memory faults.

## Exclusions

- **Not the [governing reference](./governing-reference.md).** The governing reference settles what counts as right execution and who is at fault when the consumer departs. Holding a consumer to rules does not make a decomposition exact.
- **Not [representational form](./representational-form.md).** Form names the notation an artifact is written in and depends on nothing but the artifact. The class depends on the whole case.
- **Not [addressability](../../../theory/definitions/addressable-theory.md).** Addressability asks whether an author can revise a unit by intent. It depends on the form, which supplies the unit, together with the class for the question of what the edit does. It is one use of the class and not the class itself.
- **Not black-box access.** A black box has inaccessible internals. A system in the opaque class may be fully open to view.
- **Not [codification](../../../theory/definitions/codification.md).** In this redesign codification names rewriting a rule for a mechanical consumer. It often moves a question from idealized to exact, but a proof can do the same with nothing codified. The adopted codification definition also counts adopting a model package; the redesign narrows it, and that change is staged in [migration staging](./migration-staging.md).

## Misuse Cases

- Stating a class without a case, and without a declared default that supplies one.
- Calling a class exact because users hold the consumer to the rules, or because a model package was adopted or outputs repeat under a pinned model.
- Treating representational form or the kind of consumer as the class, for example calling any `formal-symbolic` artifact exact, any `distributed-parametric` artifact opaque, or every question about a model's output idealized.
- Reporting idealized for a candidate decomposition when nothing bounds its discrepancies.
- Reporting opaque for a case nobody has checked, or reading opaque as a claim that no decomposition could ever be found.
- Treating an idealized class as enough for a question that tolerates no exceptions.

---

Relevant Notes:

- [recursive decomposition](./recursive-decomposition.md) — defined-in: the analysis the class is a verdict about, with its atoms, budget and two grades
- [representational form](./representational-form.md) — contrasts: the notation, which suggests a usual class and does not settle it
- [governing reference](./governing-reference.md) — contrasts: what settles conformance and fault, separate from the class
- [coarsening goes silent where idealization concedes exceptions](./coarsening-goes-silent-where-idealization-concedes-exceptions.md) — extends: why a silent exact analysis does not count toward the class
- [probe decodability does not establish a causal part in weights](./probe-decodability-does-not-establish-a-causal-part-in-weights.md) — extends: what a constructed decomposition of weights must pass before the class leaves opaque
- [addressable theory](../../../theory/definitions/addressable-theory.md) — contrasts: revising a unit by intent, which uses the class for one question
- [prompting changes failure diagnosis with the semantic reference](../../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — contrasts: the governing reference decides fault, not the decomposition class
- [symbolic specification does not guarantee affordable inspection](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: develops the causes of the opaque class
- [English can approximate a model-defined prompt language](../../../theory/english-can-approximate-a-model-defined-prompt-language.md) — extends: develops the idealized class for English prompts
