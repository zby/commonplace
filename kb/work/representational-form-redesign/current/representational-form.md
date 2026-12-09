---
description: "Definition — representational form names how an operative part is written down, as syntax only; three common forms are formal-symbolic, natural-language and distributed-parametric."
type: types/definition.md
brief: representational-form.brief.md
tags: [learning-theory, artifact-analysis]
---

# Representational form

An [operative part](../../../theory/definitions/operative-part.md) is a piece of an artifact that shapes what a consumer of the artifact does. Its **representational form** is the notation it is written in. It is fixed by the artifact and the notation its author wrote it in. It does not depend on who consumes it, what is asked about it, how much effort an inspector can spend, or what its execution is held to. The form names what an author edits, and it is the first input to the [decomposition class](./decomposition-class.md), from which conclusions about inspection are drawn.

A notation here means syntax only: the symbols used and the grammar that arranges them. No semantics is part of the form. Meaning has three other homes. Language users supply the conventional meaning of a unit. An executor supplies behavior. The [governing reference](./governing-reference.md), where there is one, settles which executions conform. How well a meaning predicts behavior belongs to the [decomposition class](./decomposition-class.md). English text run by a fixed model therefore keeps its form: the model gives the text an exact semantics, and the syntax is unchanged.

Commonplace names three forms, because they cover almost every artifact it meets:

- **`formal-symbolic`** (**`symbolic`** for short where unambiguous): discrete symbols arranged under an explicit grammar, so that a mechanism can tell what is well formed and where each unit starts and ends. Source code, schemas, route tables, machine code and gate netlists are formal-symbolic. So is an artificial language written for models, which has a grammar and no formal meaning.
- **`natural-language`**: words arranged by the grammar of a human language. Notes, policies, skills and most prompt text are natural-language.
- **`distributed-parametric`** (**`parametric`** in tables): an array of numerical magnitudes. Weights have a syntax too: a checkpoint holds named, typed tensors with fixed shapes, and the architecture says how they compose. The test is syntactic: inside a tensor the grammar does not name the positions individually, and they compose by one shared rule. As a result, what distinguishes one such artifact from another is almost entirely the sizes of the numbers. Checkpoints, adapters, embedding spaces and learned controllers are distributed-parametric.

Four rulings follow from that test. A JSON list of 70 billion floats is `distributed-parametric`, because serializing an array as text does not change it. A single number inside named syntax, such as `timeout_ms: 5000` in a config file, is `formal-symbolic`. A 4-weight linear model stored as an unnamed array is `distributed-parametric`, even though each weight there has a readable role; the same four coefficients written as named fields in a config file are a boundary case. Arrays are usually fitted by training, but fitting is a fact about the artifact's history and not the test: the same coefficients entered by hand have the same form.

The three are not an exhaustive classification. A notation that fits none of them, such as a photograph or a freehand sketch, is described directly. A visual medium does not decide the form: a diagram drawn under an explicit grammar, such as a gate netlist drawn as a schematic, is `formal-symbolic`. A label is assigned at a stated grain, and the labels can overlap. Text in a restricted English with an explicit grammar passes both the `formal-symbolic` and the `natural-language` test; by convention, label it `formal-symbolic`. A mixed artifact is split by operative part when its parts need different review evidence, invalidation or rollback.

The three labels are informal, and their boundaries are fuzzy. Machine code and weights show this. `formal-symbolic` and `distributed-parametric` are described above as symbols against magnitudes, but there is no strict line between them. Both have a syntax. The difference is one of degree: how much of what distinguishes one artifact from another lies in the choice and arrangement of symbols, and how much in the sizes of numbers. Editing a machine instruction and editing a weight are both changes to a number at a position, both are local, and in both the result depends on the rest of the artifact. Quantized weights, lookup tables and constants inside instructions sit between the two descriptions. A label says roughly how a part is written and what an author edits. When a case sits near a boundary, name the notation itself, for example "x86 machine code, stripped", and do not argue over the label. No conclusion should depend on which label a boundary case received. Conclusions come from the [decomposition class](./decomposition-class.md), which is the precise term.

## What the form tells you

The form does two jobs.

**It answers "what do I edit?".** Every form can be edited directly, and the form names the units and the kind of change in a direct edit. Machine code and checkpoints are usually changed upstream, by recompiling or retraining, and that is a different act. In `formal-symbolic` text an author replaces a symbol or a grammatical unit, such as a statement or a field. In `natural-language` text an author replaces a word, a clause or a sentence. In a `distributed-parametric` array an author changes the size of a number, alone or across a tensor, row or head.

**It is the first input to the [decomposition class](./decomposition-class.md).** The notation says which units come with the artifact before any inspection work. Whether those units answer a question depends also on the artifact's structure, the consumer, the question, the budget and what the inspector holds. The decomposition class states the result.

The form does not answer *"can I edit it in a meaningful way?"*, and it does not predict how an artifact can be inspected. Both need a decomposition, and the [decomposition class](./decomposition-class.md) for the question gives the answer. A three-line script and a three-line prompt differ in how reliably their consumer follows them, and the decomposition class states that difference, not the form. For source code under its interpreter the language's rules usually predict an edit exactly. For a prompt, or for text in an artificial language written for models, the conventional meanings its authors and users assign predict it with exceptions. An instruction in a stripped binary and a weight in a checkpoint can both be changed, and usually nothing affordable predicts the result. The binary is `formal-symbolic`, yet it is probed like a checkpoint when its source is missing. A weight can be edited meaningfully where a decomposition exists: in a small model with named features, or in a large one with a tested interpretability decomposition. [Addressability](../../../theory/definitions/addressable-theory.md) is the first of these two things: having a unit to point at and revise. It does not include predicting what the revision does.

## Exclusions

- **Not the [decomposition class](./decomposition-class.md).** The class says which decomposition answers a question for a stated consumer and budget. Python source is `formal-symbolic` whether an interpreter runs it or a model reads it; for most questions its class is exact in the first case and at best idealized in the second.
- **Not the [governing reference](./governing-reference.md).** What a consumer is held to does not change the form. Weights executed by a tensor runtime stay `distributed-parametric`. A prompt under an adopted model package stays `natural-language`.
- **Not [storage substrate](../../../theory/definitions/storage-substrate.md).** Markdown or a database record can be `natural-language`, `formal-symbolic`, or mixed by operative part. A vector store can expose `natural-language` text while it ranks by `distributed-parametric` embeddings.
- **Not [behavioral authority](../../../theory/definitions/behavioral-authority.md).** Authority records the consumer, the channel and the force of an artifact on a consumption path.
- **Not consumption path.** **Prompt** names the role of supplying input to a model. It is not a fourth form, and an assembled prompt can mix `natural-language` and `formal-symbolic` parts.

When writing about model input, name the concrete artifact when the category adds nothing. Use **prompt** when supplying model input is the point, and **natural-language** when the form is the point. Keep **prose** for editorial surface, quotations and named review machinery.

## Misuse Cases

- Drawing an inspection conclusion from the form alone, such as "it is symbolic, so it can be read". State the decomposition class.
- Changing a form label because the semantics changed, for example calling learned weights `formal-symbolic` because a tensor runtime executes specified arithmetic on them.
- Calling a prompt `formal-symbolic` or *codified* because its outputs repeat under a pinned model, or because a model package was adopted. The adopted [codification](../../../theory/definitions/codification.md) definition does count adoption; the redesign narrows codification to rewriting for a mechanical consumer, and [migration staging](./migration-staging.md) stages that change.
- Calling free-text rules `formal-symbolic` or *codified* because they sit inside schema-checked JSON or YAML fields. The schema covers the envelope, and the rule strings stay `natural-language`.
- Calling `natural-language` fragments, bullets or field values *prose* when the form is what is being classified.
- Treating the three forms as exhaustive and forcing a notation into one of them.
- Resting a conclusion on which form label a boundary case received.

---

Relevant Notes:

- [operative part](../../../theory/definitions/operative-part.md) — defined-in: the unit for splitting a mixed artifact
- [decomposition class](./decomposition-class.md) — contrasts: the precise term, from which conclusions about inspection and editing are drawn; form is one of its inputs
- [addressable theory](../../../theory/definitions/addressable-theory.md) — enables: the form supplies the units an author points at and revises
- [codification](../../../theory/definitions/codification.md) — contrasts: rewriting an operation for a mechanical consumer, in the redesign's narrowed sense
- [storage substrate](../../../theory/definitions/storage-substrate.md) — contrasts: where retained state persists
