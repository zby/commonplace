---
description: "Definition — decomposition class sorts an artifact as exact, idealized or opaque by the strongest affordable decomposition that settles a stated question; it is derived from form, structure, consumer, question, budget and holdings."
type: types/definition.md
brief: decomposition-class.brief.md
tags: [learning-theory, artifact-analysis]
---

# Decomposition class

The **decomposition class** of an artifact says which kind of decomposition is available to settle a question Q about it within a budget B. It is stated for the artifact under a named consumer, such as an interpreter, a validator, a model or a human reader. There are three classes: **exact**, **idealized** and **opaque**. Commonplace needs the class because it tells an evaluator what to do: answer Q from the decomposition, rely on a measured bound for the parts' exceptions and then compose, or gather evidence about the whole system, usually by probing it.

## The three classes

| Class | Meaning | Examples, for a class-wide behavioral question at a modest budget |
|---|---|---|
| **Exact** | An available decomposition settles Q, and its rules are shown to hold throughout Q's input domain. They are the rules the consumer applies, or rules proved to cover them | A Python validator under its interpreter; a schema under its validator; a 4-weight linear model |
| **Idealized** | No exact decomposition settles Q, and an available one answers it with rules that are a first-order model of what the consumer does. Its exceptions are conceded and bounded within Q's tolerance | A prompt under a model, whether or not the model package is adopted; code or YAML read by a model; steps followed by a real clerk |
| **Opaque** | No available decomposition answers Q within B, so the system is probed | A trained checkpoint; a stripped binary whose source is not available; a 5M-line coupled codebase |

## Assigning the class

1. **Fix the case.** Name the operative part, the consumer, the question, the budget and what the inspector holds. The question has three parts: the input domain, the property asked about, and the tolerance for exceptions. Where the tolerance is a rate or a cost, state the input stream it is measured over: a clerk who mishandles every foreign address meets a 1% tolerance in one office and fails it in another. What the inspector holds includes sources, certificates, proofs, tools and knowledge of what the units mean.
2. **List the decompositions available within B.** Start with the units that the notation and the artifact's own structure supply. Add any recovered or constructed decomposition and any checked proxy.
3. **Select.** The class is exact if any listed decomposition settles Q exactly. Otherwise it is idealized if any meets Q's tolerance. Otherwise it is opaque.

A decomposition that is silent on Q does not count in step 3. A sound interval analysis that cannot separate two cases gives no answer to a question that separates them ([coarsening goes silent where idealization concedes exceptions](./coarsening-goes-silent-where-idealization-concedes-exceptions.md)).

Step 3 gives one class when several decompositions answer. An inspector may hold a proof that a validator rejects only records that lack a required field, and also a cheaper sampled rule that predicts the same result with exceptions. The class is exact.

*Opaque* is relative to the case. It says that nothing this inspector holds, or can obtain within B, settles Q. It does not claim that no decomposition could ever be found. Two states of a review are not classes. A case nobody has checked is **not assessed**. A candidate such as a claimed source is **unverified** until it is checked or its discrepancies are bounded. Probing the whole system gathers evidence, but sampled successes cannot certify a property over every input.

## Exact or idealized

The test is evidence about the particular question. A decomposition is exact for Q when its rules are shown to settle the property throughout the declared input domain. It is idealized for Q when its rules model the consumer and the exceptions are bounded for the declared use.

Two things usually make a decomposition idealized.

- **The consumer.** A mechanism built to apply the rules, such as an interpreter or a validator, usually gives an exact decomposition. A human or a model works from what the units mean and departs from the rules from time to time, so the rules describe the consumer to first order. One Python file is therefore usually exact under its interpreter and idealized when a model reads it.
- **The decomposition.** A decomposition that an inspector recovers, constructs or is handed is exact only where it is checked against the artifact. A heuristic lift of a stripped binary, or an interpretability decomposition of weights, is idealized at best even though the consumer is a mechanism: its rules model what the mechanism computes.

One evidence threshold applies to a claimed source, a decompiler's output and an interpretability dictionary. Each is exact where it is checked against the artifact, idealized where probing bounds its discrepancies within Q's tolerance, and otherwise a candidate to test.

These are the usual cases. The question can reverse them:

- **A mechanism can leave a question unsettled.** An interpreter applies a program's rules exactly. Whether the program terminates on every input may still not be settled within B, and the class for that question is then opaque.
- **A model can be exact for a question.** Take a model whose decoder is restricted by a grammar to two tokens. For *"can it emit a third token?"* the class is exact, read from the decoder's rule. For *"which of the two will it emit?"* the class is idealized at best.
- **A human choice can be an input, not a rule.** A workflow step that waits for a human approval is exact for what happens after the approval. The choice is a declared external input.

An idealized decomposition is warranted only when it fits B and passes idealization assessment for Q: a declared use, named omitted mechanisms (including interference between parts that share an unscoped context), an empirically probed bound on the exceptions in composed context, and explanatory dominance ([domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md); [English can approximate a model-defined prompt language](../../../theory/english-can-approximate-a-model-defined-prompt-language.md)). A question that tolerates no exceptions, such as a security guarantee, rejects idealized decompositions.

## Decomposition, atom and budget

A **recursive decomposition** (*decomposition* for short) analyses a system without running every case. It splits the system into parts, gives each part a local rule, and composes those rules toward Q. Parts are split again until each is an **atom**: a part whose whole rule fits B for Q. A system small enough to understand whole is itself an atom, so a 4-weight model is exact for a question its arithmetic answers. Running the system on one input observes one outcome and is not a decomposition.

A decomposition is **available** when an inspector can obtain and use it within B. It may be the artifact's own structure, a recovered or constructed decomposition, or a checked proxy such as a proof certificate or a proved sound abstraction ([an inspector reading less than an artifact needs non-reading warrant for the rest](../../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md)). A proved sound abstraction coarsens: it can be silent on Q, but it never gives a false answer. The method is sound for every question, and the class is exact only for the questions it answers.

The budget counts whatever costs bind the inspector, for example obtaining parts, holding rules, composing them, bounding exceptions or checking. Some costs bind at each step and some in total, and a decomposition must meet both limits ([feasibility is the heaviest fork's net load](../../../theory/feasibility-is-the-heaviest-forks-net-load.md); [pre-inspection dependency structure predicts accurate local reading](../../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)). Scale, missing intermediate parts and obfuscation are causes of the opaque class, not classes of their own ([symbolic specification does not guarantee affordable inspection](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md)). *Opaque* is always opaque for a case. It is the name of this class and not a separate question or a property of an artifact.

## Scope

Use the class whenever an argument draws a prediction about inspection, review evidence or analysis from what an artifact is. Editing is the common case. [Representational form](./representational-form.md) says whether an artifact has units an author can change. Whether a change is meaningful, in the sense that its effect can be predicted, is a question for the class. State the case from step 1, or use the default the context declares. "A prompt is idealized" is shorthand for "idealized for most behavioral questions at a modest budget".

The class is per question. A 5M-line coupled codebase is opaque for a global behavioral question and exact for a question about one module.

The class is a fact about what an inspector can do now, not about the artifact alone. Two inspectors with the same time and memory can reach different classes because only one holds a checkable certificate. A published decompiler or interpretability dictionary makes a decomposition available and can change the class.

A stripped binary shows this. Take the question *"does the binary ever write outside its working directory?"* at a modest budget. The question tolerates no exceptions. Its source, when the inspector has it, is a decomposition of the binary by proxy:

| What the inspector holds | Class of the binary for this question |
|---|---|
| The source, a checked tie to the binary such as a reproducible build, and the compiler and runtime semantics that the build relied on | Exact, if reading the source settles the question within B |
| The source, with only a claim that the binary was built from it | The source is an unverified candidate. If checking the tie fits B, the class is exact once it is checked. If it does not fit, the class is opaque. Sampling cannot help here: runs with no outside write do not show there is opaque. For a question that tolerates a rate of departures, such as how often the binary retries a failed request, probing can bound the discrepancies, and the class is then idealized |
| No source, and nothing else the inspector holds or can obtain within B settles the question | Opaque |

A question that tolerates no exceptions, such as whether the binary carries a backdoor, needs the checked tie. Other questions need no source. The return value of a short straight-line routine is read from its instructions, and the class is exact.

A checkpoint differs. Its training code and data may be available, and they are not a decomposition of what the weights compute.

A change to the artifact, the consumer or the inspector's holdings moves the class only when it changes which decomposition settles the question. These examples hold the question fixed:

- **[Codification](../../../theory/definitions/codification.md).** Rewriting *"require approval"* as a validator moves *"is an approval present?"* from idealized to exact. It does not move *"is the approval adequate?"*. Codification names the rewriting, not the move: a proof can make a question exact with nothing codified.
- **Stripping or obfuscating** moves a question that was read from the source structure from exact to opaque.
- **Decompiling, or building and testing an interpretability decomposition,** moves the questions the result answers from opaque to exact or idealized.
- **Adopting a model package** moves nothing by itself. The same evidence for the same behavioral question supports the same class before and after.

The exact class assumes an execution model: a mechanism with no bugs and no hardware faults. Taken literally, that assumption is also an idealization. This definition makes it without qualifying each use of "exact". It matters only for unusually strict uses, such as security work that must price induced memory faults.

## From representational form to the class

[Representational form](./representational-form.md) names the units an artifact is written in and enters at step 2 of the procedure. It does not say what the units mean. The rule for each unit comes from the consumer and what it is held to, so the usual class depends on both:

| Form | Consumer | Usual class |
|---|---|---|
| `formal-symbolic` | A mechanism built for the notation | Exact |
| `formal-symbolic` | A model or a human | Idealized |
| `natural-language` | A model or a human | Idealized |
| `distributed-parametric` | Its runtime | Opaque, unless the artifact is small enough to be an atom |

The form does not settle the class. Every other input from step 1 also matters:

- **The artifact's structure.** One form covers notations with very different units. Python source and a stripped binary are both `formal-symbolic` under a mechanism. Python's units are functions and modules, and the class is usually exact. A stripped binary's units are single instructions, so for most questions nothing short of the whole can be composed. In this a stripped binary is like a checkpoint and unlike Python source. Both lack units between the single number and the whole, so both are usually opaque for the same cause. An assembly program sits between them: it has labels and procedures only where its author wrote them, so its class depends on how much of that structure the question can use. No line needs to be drawn through such cases, because the class is assigned per question. That likeness is a fact about decomposition, and the class records it; the form labels of the two differ and need not agree with it.
- **The consumer.** A new artificial language written for models is `formal-symbolic` and idealized.
- **The question and the budget.** See the three reversals above.
- **What the inspector holds.** A verified certificate can settle Q whatever the form of the artifact, including for a notation outside the three named forms.

Because form names only the notation, none of these cases strains its name.

The three forms are not an exhaustive classification. The three classes are exhaustive: for a fixed case, some available decomposition settles the question exactly, or one answers it with bounded exceptions, or none answers it.

## Exclusions

- **Not the governing reference.** The [governing reference](./governing-reference.md) settles what counts as right execution and who is at fault when the consumer departs. Holding a consumer to rules does not make a decomposition exact. Whether departures occur depends on the consumer.
- **Not [representational form](./representational-form.md).** Representational form names the notation an artifact is written in: `formal-symbolic`, `natural-language` or `distributed-parametric`. It depends on nothing but the artifact. The class is worked out from the form together with the artifact's structure, the consumer, the question, the budget and what the inspector holds (see above).
- **Not [addressability](../../../theory/definitions/addressable-theory.md).** A 5M-line codebase and a checkpoint can share the opaque class for a global question, yet they differ in what an author edits, functions or numbers, and in the class for a question about one function. The notation label records the first difference.
- **Not black-box access.** A black box has inaccessible internals. A system in the opaque class may be fully open to view; no available decomposition answers Q within B.

## Misuse Cases

- Stating a class without a consumer, question and budget, and without a declared default that supplies them.
- Calling a decomposition exact because users hold the consumer to the rules, when the consumer is a model or human that departs from them.
- Calling a prompt exact, or codified, because a model package was adopted or outputs repeat under a pinned model.
- Treating representational form or the kind of consumer as the class, for example calling any `formal-symbolic` artifact exact, any `distributed-parametric` artifact opaque, or every question about a model's output idealized.
- Calling a claimed source or a recovered decomposition idealized when nothing bounds its discrepancies.
- Reporting opaque for a case nobody has checked, or reading opaque as a claim that no decomposition could ever be found.
- Treating passive probe decodability in weights as an available decomposition; a claim that a part carries a causal role needs an interventional test on a stated input set. A constructed decomposition proved equivalent to the original on the whole domain is exact without one.
- Treating an idealized decomposition as enough for a question that tolerates no exceptions.

---

Relevant Notes:

- [representational form](./representational-form.md) — extends: the notation, which is the first input to the class
- [governing reference](./governing-reference.md) — contrasts: what settles conformance and fault, separate from the class
- [coarsening goes silent where idealization concedes exceptions](./coarsening-goes-silent-where-idealization-concedes-exceptions.md) — extends: why an exact decomposition can be silent while an idealized one answers with exceptions
- [probe decodability does not establish a causal part in weights](./probe-decodability-does-not-establish-a-causal-part-in-weights.md) — extends: what a constructed decomposition of weights must pass before the class leaves opaque
- [codification](../../../theory/definitions/codification.md) — contrasts: the operation of rewriting for a mechanical consumer, which often moves a question from idealized to exact
- [addressable theory](../../../theory/definitions/addressable-theory.md) — contrasts: which units an author can point at and edit, separate from which decomposition answers a question
- [prompting changes failure diagnosis with the semantic reference](../../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — contrasts: the governing reference decides fault, not the decomposition class
- [symbolic specification does not guarantee affordable inspection](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: develops the budget's costs and the causes of the opaque class
- [English can approximate a model-defined prompt language](../../../theory/english-can-approximate-a-model-defined-prompt-language.md) — extends: develops the idealized class for English prompts
- [locating an intervention point does not establish safe repair](../../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md) — extends: questions about lasting edits need a separate warrant from questions about behavior
