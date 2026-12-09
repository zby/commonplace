---
description: "Definition — representational form classifies content by path-relative localization and a governing semantic reference; opacity separately describes affordable inspection."
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Representational form

Representational form classifies how content is encoded and consumed. This KB uses three coarse forms: **natural-language**, **formal-symbolic** (shortened to **symbolic** where unambiguous), and **distributed-parametric**. Form is always a property of an artifact under a specific **consumption path** — the same artifact can have different forms under different consumers. Mixed artifacts are split by [operative part](./operative-part.md) or consumption path when parts have different review evidence, invalidation needs, or rollback paths.

## Scope

### Derivation: two axes and three forms

Two axes — each asked as a question under the consumption path in question — derive the three forms and their default inspection methods:

1. **Localization:** Does the consumer on this path address separately identifiable units carrying the content (an instruction, a schema field, a policy clause, a numerical operand), or is the content spread across numerical state with no unit the consumer addresses?
2. **Assigned consequences** (asked only when localized): Do the language's users hold consumers to a governing reference that fixes what counts as wrong — a formal semantics, or a standard or implementation from which one could be derived — or are the units reinterpreted on each consumption?

| Localized under the path | Held to a governing reference | Form | Default inspection |
|---|---|---|---|
| yes | yes | **formal-symbolic** (*symbolic*) | check against reference (read, or run/analyze if opaque) |
| yes | no | **natural-language** | read (interpret) |
| no (distributed across numerical state) | not applicable | **distributed-parametric** | probe behaviorally (or via a known decomposition) |

**Natural-language** content sits in localized units whose consequences come from interpretation on each consumption, with no reference that users hold consumers to. A policy saying *"escalate serious incidents"* lets two handlers disagree about what counts as serious without either violating a fixed rule. Language-community conventions rule out clear misreadings, while unresolved cases are settled by asking the author or choosing locally; that latitude is [underspecification](../prompting-changes-failure-diagnosis-with-the-semantic-reference.md), not a defect of the text. Notes, policies, playbooks, reflections, many skills, and ordinary prompts are natural-language.

**Formal-symbolic** (*symbolic* for short) content sits in localized units whose consequences, under the path in question, are fixed by a governing reference (standard or implementation). A route table read by its resolver, a schema checked by a validator, or a Python script run by CPython has fixed consequences: if two consumers held to that reference disagree about what is permitted, one of them is wrong. Both natural-language and formal-symbolic content use discrete localized units — sharing classical symbolic AI's contrast against distributed-parametric state — while *formal-* marks that consumers are bound to a reference from which a formal semantics could be derived rather than reinterpreting the symbols on each read. Fixing rules for the executor does not promise transparency to a bounded inspector: stripped machine code, a million-gate netlist, and a prompt under a pinned, adopted LLM are all formal-symbolic.

**Distributed-parametric** content is numerical state distributed across parameters or dense representations, with no unit the consumer on that path addresses. Under the **interpreter path** — on which a system runs a language model on a prompt instruction such as *"summarize"* — the model's weights determine how it carries out that instruction, yet no separate piece of the weights corresponds to it; the system consumes the weights as a whole. No unit is addressed, so the second question does not arise. Under the **runtime path**, which executes the same weights operand by operand, they are symbolic data. Weights, adapters, embedding spaces, dense-vector indexes, reward models, and learned controllers are distributed-parametric under the interpreter path.

### Opacity and inspection

Symbolic content is **opaque** under a consumption path, relative to a behavior or change of interest, when the artifact together with its reference does not let an inspector establish that behavior, or the effect of that change, at acceptable cost (including finding and checking an answer through available tools, abstractions, or certificates). Unlike a closed **black box** whose internals are inaccessible (such as a hosted vendor API), an opaque artifact can be open to view yet leave a bounded inspector no affordable derivation from its description — forcing evaluation for that question back onto black-box behavioral probing, unverified coarse approximations, or explicitly retained uncertainty. The same practical qualification applies when inspecting natural-language or distributed-parametric content.

Three sources produce opacity: the artifact's **scale** (a large program readable line by line yet hard to trace as a whole), **missing intermediate parts** between elementary operations and whole behavior (**the reference's form**, where the reference is readable only on a path other than the one the question is asked on, as with a prompt under an adopted model package; see below), and **deliberate obfuscation** (a transformation arranged to obstruct understanding).

Opacity does not change what the reference specifies, including declared variation and failure outputs; it removes an affordable inspection route for the question at hand. It is an inspection property, not a fourth form; [symbolic specification does not guarantee affordable inspection](../symbolic-specification-does-not-guarantee-affordable-inspection.md) develops the mechanisms, obfuscation evidence, and black-box probing fallbacks. Write the modifier only where inspection cost is at issue — unmodified *"formal-symbolic"* (or *"symbolic"*) says nothing about readability.

### Addressability, commitments, and moves between forms

Because natural-language and formal-symbolic both answer yes to localization, they are referred to jointly as **the localized forms**. (*"Readable artifacts"* and *"the readable pair"* remain informal aliases, though loose ones because symbolic content can be opaque; prefer the derived name where the distinction matters.) [Addressability](./addressable-theory.md) depends on localization alone — exposing parts for individual inspection and revision — while assigned consequences determines whether a contradiction is computed or interpreted.

Form also sets what a commitment leaves open. [Constraining](./constraining.md) in natural language leaves reasonable readings at its edges and relies on an interpreter that can fail to comply. Symbolic commitment fixes by rule what is permitted, leaving open only permitted variation, required external selections, excluded guarantees, or defects in the reference.

Two named operations move content between forms: [codification](./codification.md) moves content from natural-language into formal-symbolic form (by rewriting it or adopting a consumer as its reference), and training moves content into distributed-parametric form. A third operation, [relaxing](../codification-and-relaxing-navigate-the-bitter-lesson-boundary.md), replaces an extracted component with a more general one — which may or may not change form.

## Subtleties and corner cases

The main cases above cover ordinary prose, conventional code, and neural weights. Applying the two axes strictly yields five subtleties and corner cases:

**Corner case: a prompt under a pinned, adopted LLM is symbolic (and opaque).** Ordinarily, a prompt written in English is natural-language. However, if a system pins a specific model package (including decoding settings) and adopts it as the governing reference for an operation, the prompt meets the definition of **symbolic** content under that path: the prompt's instructions are localized units, and the system holds the consumer to the pinned package, which fixes which outputs conform. Under that path the prompt is symbolic, and **opaque** for what a clause or an edit will do: its parts stay revisable while the rule assigning their consequences cannot be read. Opacity does not strip the prompt's clauses of useful meaning: clauses such as *"translate into French"* or *"preserve personal names"* still serve as a coarse behavioral abstraction whose fidelity must be checked empirically for the question and tolerance ([the prompt case](../english-can-approximate-a-model-defined-prompt-language.md)). Adoption fixes conformance only (not requirement adequacy, and never English generally; see Misuse Cases below).

**Corner case: what counts as a governing reference.** Users need not hold consumers to a separately written formal semantics. Holding them to a specification of permitted expressions and actions, or to an implementation paired with a machine model, is enough. Designating a judge is not: a contract clause under a designated arbitrator relies on unformalized judgment rather than mechanically applicable rules, so it stays natural-language. The exclusion is *unformalized judgment*, not *humans*: a workflow step waiting for a human approval is symbolic (the engine takes the approval as a required external input without formalizing the judgment), and instructions that a human follows exactly, without insight, are likewise symbolic ([Turing's clerk](./codification.md#the-clerk-and-testing)).

**Subtlety: formalizing a consumer is not adopting a language's semantics.** Both GCC and a frozen neural model can be formally described, bugs and quirks included. For C, users hold every compiler to the C standard (just as Python implementations are held to a language reference, with CPython supplying implementation-specific behavior), so where GCC departs from the standard, the description records a bug in GCC rather than a fact about C. For English, no community holds readers to a frozen model, so when a model reads *"exclude archived records"* as *"include"*, that does not settle what English means. Membership on the assigned-consequences axis turns on who is held to which reference, not on whether a consumer can be formalized.

**Corner case: form follows the path, not the artifact.** Under the interpreter path, model weights are distributed-parametric; under the runtime path, those same weights are symbolic and opaque by scale. Under an interpretability path (sparse autoencoder features or circuits surviving intervention tests, or a model trained to expose features), the decomposition exposes units for the behaviors it covers. This definition leaves the form under that path open; the form under the interpreter path does not change. By contrast, a system that addresses distributed state through algebraically defined operations — such as binding and bundling over hypervectors in vector symbolic architectures — is localized under that path, and symbolic where the operations are held to their algebraic definition, rather than opening a fourth form. From a caller's path, a compiled program and a neural model behind the same API contract are the same: the caller's request is symbolic under that contract. They differ on their internal paths, where the machine executes the program's routines as units while the model exposes no instruction-level rule.

**Subtlety: "unit" means consumed as a unit, not merely stored.** A unit counts only when the consumer on the path takes it up to interpret, check, or execute — a policy clause for a reader, a schema field for a validator, a tensor operand for a runtime. Treating an entire model as one unit does not count, or nothing would be non-localized. Addressability follows the same path-relativity: editing a single parameter under the runtime path can change behavior under the interpreter path without identifying which instruction-level commitment changed.

## Exclusions

- **Not storage substrate.** Markdown in a repository can be natural-language, symbolic, or mixed depending on the consumer. A vector store can expose natural-language records while its retrieval behavior depends on distributed-parametric embeddings and ranking.
- **Localized does not mean deployment-specific.** Localized means an identifiable unit carries the content; deployment-specific facts can be retained in any form, including weights.
- **Not [behavioral authority](./behavioral-authority.md).** Form says how content is encoded and gets its consequences; authority says which consumer applies it, through which channel, and with what force. A natural-language instruction can bind a worker, and a symbolic schema can be merely advisory.
- **Not consumption path** (though determined under one). **Prompt** is exact when material is supplied, or explicitly assembled to be supplied, as model input; a stored note, policy, or memory record does not become a prompt merely by being retrievable later, and a generated model-input view can be a prompt even when it mixes natural-language and symbolic operative parts. Apply the vocabulary in this order: name the precise artifact when the category adds nothing; use **prompt** when model-input supply is the point; use **natural-language** when representational form matters; keep **prose** for editorial meaning, quotations, historical terminology, and named review machinery.

## Misuse Cases

- Calling learned weights *"opaque"* as if opacity were their form. Under the interpreter path they are distributed-parametric; under the runtime path they are symbolic and opaque by scale. In both cases opacity is an inspection qualification, not the form.
- Reading the distributed-parametric classification as a claim that weights cannot be decomposed. It says only that no separately identifiable unit carries the content under that path; a validated decomposition adds a new path.
- Calling natural-language content *"prose"*. The boundary is interpretive, not editorial: fragments, facts, structured records, and rules are natural-language when they get their consequences through interpretation, even when none of them is continuous prose.
- Counting a fixed prompt and model as symbolic merely because behavior repeats. Repeatability is not adoption; a prompt becomes symbolic under a path only when a system adopts the pinned model package as the reference for that operation.
- Denying that a prompt under a pinned, adopted model is symbolic because the model cannot be read. It is symbolic and opaque under that path, losing inspection advantages while keeping fixed conformance.
- Treating an undesirable output of an adopted package as a defect in the reference. Execution conformed to the package; whether that output satisfies the user's requirement is the separate adequacy question.
- Taking a formal description of a consumer for the semantics of the language it consumes. Any implemented consumer has a formal description of its own behavior; that description is the language's semantics only when users hold consumers to it.
- Calling every YAML or Markdown artifact symbolic. It is symbolic only where a consumer holds specific fields, values, or structures to a reference.

---

Relevant Notes:

- [operative part](./operative-part.md) — defined-in: the unit for splitting mixed artifacts, not necessarily the whole stored object
- [constraining](./constraining.md) — defined-in: form decides what a commitment leaves open
- [codification](./codification.md) — defined-in: the move from natural-language into symbolic form, by rewriting or by adoption
- [storage substrate](./storage-substrate.md) — contrasts: where content is stored, separate from how it is encoded
- [behavioral authority](./behavioral-authority.md) — contrasts: which consumer applies content, through which channel, and with what force
- [symbolic specification does not guarantee affordable inspection](../symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: develops the three mechanisms of opacity (scale, missing intermediate parts from the reference's form, deliberate obfuscation), obfuscation evidence, and bounded behavioral-probing warrants
- [addressable theory](./addressable-theory.md) — extends: the localized side supplies parts for inspection and separate revision; the assigned-consequences question fixes whether a contradiction is computed or interpreted
- [codification and relaxing navigate the bitter-lesson boundary](../codification-and-relaxing-navigate-the-bitter-lesson-boundary.md) — extends: when to relax a symbolic commitment
- [Symbolic form holds consumers to a semantic reference](../symbolic-form-holds-consumers-to-a-semantic-reference.md) — grounds: the held-to-reference criterion separates membership, inspection cost and requirement adequacy
