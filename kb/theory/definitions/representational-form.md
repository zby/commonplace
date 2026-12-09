---
description: "Definition — representational form names how an operative part is written down, as syntax only; three common forms are formal-symbolic, natural-language and distributed-parametric."
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Representational form

An [operative part](./operative-part.md) is a piece of an artifact that shapes what a consumer of the artifact does. Its **representational form** is the notation it is written in. Notation here means syntax only—the symbols an author writes and the grammar that arranges them—with no semantics attached. Form therefore depends only on the artifact, not on who consumes it, what is asked about it, or what execution is held to.

Commonplace uses three labels by convention for common cases:

- **`formal-symbolic`** (**`symbolic`** for short where unambiguous): discrete symbols arranged under an explicit grammar, so that a mechanism can tell what is well formed and where each unit starts and ends. Source code, schemas, route tables, machine code and gate netlists are formal-symbolic. So is an artificial language written for models, which has a grammar and no formal meaning.
- **`natural-language`**: words arranged by the grammar of a human language. Notes, policies, skills and most prompt text are natural-language.
- **`distributed-parametric`** (**`parametric`** in tables): numerical magnitudes arranged in an array, as in a weight tensor. Entries have indexed positions rather than individual names, and changing a magnitude leaves the layout intact. The computation a runtime performs on the entries is not part of their notation.

## Applying the labels

**Name the layer being classified.** Serialized text and the structure it encodes need not share a form. A JSON file holding a weight array is `formal-symbolic` at the text layer, because brackets, commas and number tokens follow the JSON grammar; at the layer of the declared tensor it is `distributed-parametric`, whether it holds four weights or four billion, learned or entered by hand. By contrast, `timeout_ms: 5000` is a named configuration field (`formal-symbolic`). Where all that is given is a raw vector of bytes, describe it as a vector of bytes rather than inferring opcodes, pixels or quantized weights from layout alone.

**The three labels are neither exhaustive nor mutually exclusive.** Describe notations outside them directly—a photograph as an image, or a freehand sketch as a drawing (their stored sample arrays are a separate layer). Medium does not decide form: a schematic drawn under an explicit grammar, such as a gate netlist, is `formal-symbolic`. Labels are assigned at a stated grain and can overlap: restricted English with an explicit grammar passes both the `formal-symbolic` and `natural-language` tests, and is labeled `formal-symbolic` by convention. Split a mixed artifact by operative part when its parts need different review evidence, invalidation or rollback.

**Boundaries are fuzzy, and nothing rests on a boundary label.** The three labels are informal, and there is no strict line between `formal-symbolic` and `distributed-parametric`. Both have syntax; the difference is how much distinguishes one artifact from another by the choice and arrangement of symbols versus the sizes of numbers. Editing a machine instruction and editing a weight are both local changes to a number at a position whose effect depends on the rest of the artifact, and quantized weights, lookup tables and instruction constants sit between the two descriptions. For a boundary case, name the notation directly—for example, "x86 machine code, stripped"—and do not argue over the label. Precision belongs to the [decomposition class](./decomposition-class.md).

## What the form tells you

Because form is syntax only, what it directly tells you is how to edit an artifact without breaking its syntax. In `formal-symbolic` text you replace symbols or grammatical units (such as a statement or a field) within the grammar. In `natural-language` text you replace words, clauses or sentences within the language. In a `distributed-parametric` array you change numerical magnitudes while leaving the array's shape and type intact. (Machine code and checkpoints are usually changed upstream by recompiling or retraining, which edits a different artifact.)

It does **not** tell you what the edit will do, or whether its effect can be predicted. Changing a weight in a 4-weight linear model has a directly calculable effect, whereas changing a weight in a large trained network usually does not. Editing a Python statement and patching an instruction in a stripped binary are likewise both syntactically valid `formal-symbolic` edits with very different predictability. An index identifies a weight that can be changed. [Addressable theory](./addressable-theory.md) requires more: the unit must carry an identifiable commitment.

Notation suggests where to look for rules. Source code exposes statements an interpreter executes; prompt clauses offer candidate rules whose combined effects need evidence. Whether those rules settle the question within budget determines the [decomposition class](./decomposition-class.md).

## Exclusions

- **Not the [decomposition class](./decomposition-class.md).** The class states what an inspector can establish for a given consumer, question and budget. Python source stays `formal-symbolic` whether an interpreter runs it or a model reads it.
- **Not the [governing reference](./governing-reference.md).** What a consumer is held to does not change the notation. A prompt keeps its `natural-language` form even under a pinned, adopted model package whose outputs repeat.
- **Not [storage substrate](./storage-substrate.md).** Markdown or a database record can be `natural-language`, `formal-symbolic`, or mixed by operative part. A vector store can expose `natural-language` text while it ranks by `distributed-parametric` embeddings.
- **Not [behavioral authority](./behavioral-authority.md).** Authority records the consumer, the channel and the force of an artifact on a consumption path.
- **Not localization.** Content is *localized* when identifiable units each say something that can be pointed at ([addressable theory](./addressable-theory.md), whose minimum grade this is). That is a property of the content, not of the notation. `natural-language` and `formal-symbolic` notations usually supply such units, which is why some notes call the two *the localized forms*; a tensor index supplies an edit location and no statement.
- **Not consumption path.** **Prompt** names the role of supplying input to a model. An assembled prompt can mix `natural-language` and `formal-symbolic` parts, so the input role supplies no fourth form.

When writing about model input, name the concrete artifact when the category adds nothing. Use **prompt** when supplying model input is the point, and **natural-language** when the form is the point. Keep **prose** for editorial surface, quotations and named review machinery.

## Misuse Cases

- Drawing an inspection conclusion from the form alone, such as "it is symbolic, so it can be read". State the decomposition class.
- Reclassifying learned weights as `formal-symbolic` because a tensor runtime executes specified arithmetic on them. The weights keep their `distributed-parametric` notation.
- Calling free-text rules `formal-symbolic` or *codified* because they sit inside schema-checked JSON or YAML fields. The schema covers the envelope, and the rule strings stay `natural-language`.
- Calling `natural-language` fragments, bullets or field values *prose* when the form is what is being classified.

---

Relevant Notes:

- [operative part](./operative-part.md) — defined-in: the unit for splitting a mixed artifact
- [decomposition class](./decomposition-class.md) — contrasts: the verdict on what an inspector can establish; notation suggests units, not their predictive warrant
- [addressable theory](./addressable-theory.md) — contrasts: defines localized content; an edit location need not identify a theory commitment
- [codification](./codification.md) — contrasts: rewriting an operation for a mechanical consumer
- [storage substrate](./storage-substrate.md) — contrasts: where retained state persists
