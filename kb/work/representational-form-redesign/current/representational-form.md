---
description: "Definition — representational form names the notation an operative part is written in; three common forms are formal-symbolic, natural-language and distributed-parametric."
type: types/definition.md
brief: representational-form.brief.md
tags: [learning-theory, artifact-analysis]
---

# Representational form

The **representational form** of an [operative part](../../../theory/definitions/operative-part.md) is the notation it is written in. It depends on nothing but the artifact: not on who consumes it, what is asked about it, or how much effort an inspector can spend.

A notation is its syntax together with the shared conventions that give its units a meaning and say how they compose. The semantics that a particular consumer implements belongs to the [governing reference](./governing-reference.md), not to the form. English text run by a fixed model keeps its form: the model gives the text an exact semantics, but that semantics is carried in the model's weights and supplies no rule for each clause.

Commonplace names three forms, because they cover almost every artifact it meets:

- **`formal-symbolic`** (**`symbolic`** for short where unambiguous): a notation with explicit syntax and composition rules, precise enough for a mechanism to apply part by part. Source code, schemas, route tables, machine code and gate netlists are formal-symbolic.
- **`natural-language`**: units composed by the conventions of a human language. Notes, policies, skills and most prompt text are natural-language.
- **`distributed-parametric`** (**`parametric`** in tables): numerical parameters fitted by training. The notation supplies no named task rule for a parameter. In the usual case content is carried by magnitudes spread across many parameters. Checkpoints, adapters, embedding spaces and learned controllers are distributed-parametric. A small fitted model with named features is still distributed-parametric, and each weight has a readable role: in a 4-weight linear model it is the change in output per unit of one feature. A causal role discovered later in a large model is a different case, and it is a constructed decomposition, not part of the notation.

The three are not an exhaustive classification. A notation that fits none of them, such as a photograph or a freehand sketch, is described directly. A visual medium does not decide the form: a diagram with explicit composition rules, such as a gate netlist drawn as a schematic, is `formal-symbolic`. A mixed artifact is split by operative part when its parts need different review evidence, invalidation or rollback.

## What the form tells you

The form does two jobs.

**It says what an author can point at and edit.** `formal-symbolic` and `natural-language` are **the localized forms**: an editor can identify a unit at a stated grain, and something gives that unit a meaning. For `formal-symbolic` it is the notation's rules. For `natural-language` it is the conventions of the language. Neither is a [governing reference](./governing-reference.md), which settles conformance and may be absent for ordinary prose. Localized does not mean that editing a unit has only local effects. An author can read one unit, such as a function or the clause *"preserve personal names"*, and revise it by intent. A weight in a large trained model has no such meaning to revise. The unit expresses only what its notation gives it: an instruction in a stripped binary can be edited, but it need not identify the commitment an author wants to revise. [Addressability](../../../theory/definitions/addressable-theory.md) follows from this.

**It is the first input to the [decomposition class](./decomposition-class.md).** The notation says which units come with the artifact before any inspection work. Whether those units answer a question is a separate matter. It depends also on the artifact's structure, the consumer, the question, the budget and what the inspector holds, and the decomposition class states the result.

The form does not predict how an artifact can be inspected. A stripped binary is `formal-symbolic` and is probed like a checkpoint when its source is missing. A three-line script and a three-line prompt differ in how reliably their consumer follows them, and the decomposition class states that difference, not the form.

## Exclusions

- **Not the [decomposition class](./decomposition-class.md).** The class says which decomposition answers a question for a stated consumer and budget. Python source is `formal-symbolic` whether an interpreter runs it or a model reads it; its class is exact in the first case and idealized in the second.
- **Not the [governing reference](./governing-reference.md).** What a consumer is held to does not change the form. Weights executed by a tensor runtime stay `distributed-parametric`. A prompt under an adopted model package stays `natural-language`.
- **Not [storage substrate](../../../theory/definitions/storage-substrate.md).** Markdown or a database record can be `natural-language`, `formal-symbolic`, or mixed by operative part. A vector store can expose `natural-language` text while it ranks by `distributed-parametric` embeddings.
- **Not [behavioral authority](../../../theory/definitions/behavioral-authority.md).** Authority records the consumer, the channel and the force of an artifact on a consumption path.
- **Not consumption path.** **Prompt** names the role of supplying input to a model. It is not a fourth form, and an assembled prompt can mix `natural-language` and `formal-symbolic` parts. Name the concrete artifact when the category adds nothing. Use **prompt** when supplying model input is the point, and **natural-language** when the form is the point. Keep **prose** for editorial surface, quotations and named review machinery.
- **Not deployment scope.** *Localized* means notation rules or language conventions give identifiable units a meaning. It does not mean the content is specific to one deployment.

## Misuse Cases

- Drawing an inspection conclusion from the form alone, such as "it is symbolic, so it can be read". State the decomposition class.
- Calling learned weights `formal-symbolic` because a tensor runtime executes specified arithmetic on them.
- Calling a prompt `formal-symbolic` or *codified* because its outputs repeat under a pinned model, or because a model package was adopted.
- Calling free-text rules `formal-symbolic` or *codified* because they sit inside schema-checked JSON or YAML fields. The schema covers the envelope, and the rule strings stay `natural-language`.
- Calling `natural-language` fragments, bullets or field values *prose* when the form is what is being classified.
- Treating the three forms as exhaustive and forcing a notation into one of them.

---

Relevant Notes:

- [operative part](../../../theory/definitions/operative-part.md) — defined-in: the unit for splitting a mixed artifact
- [decomposition class](./decomposition-class.md) — extends: the classification derived from form, structure, consumer, question, budget and what the inspector holds, which carries the inspection predictions
- [governing reference](./governing-reference.md) — contrasts: what a consumer is held to, which does not change form
- [addressable theory](../../../theory/definitions/addressable-theory.md) — extends: the localized forms supply units an author can address for revision
- [codification](../../../theory/definitions/codification.md) — defined-in: moving an operation from natural-language into formal-symbolic form under a mechanical consumer
- [storage substrate](../../../theory/definitions/storage-substrate.md) — contrasts: where retained state persists
- [behavioral authority](../../../theory/definitions/behavioral-authority.md) — contrasts: consumer, channel and force on a consumption path
