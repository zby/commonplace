---
description: "Codification rewrites an interpreted rule as formal-symbolic rules for a mechanical consumer. Adopting an existing implementation changes conformance, not the notation or rules."
type: types/definition.md
tags: [learning-theory, constraining]
---

# Codification

**Codification** rewrites an interpreted decision as [formal-symbolic](./representational-form.md) rules for a mechanical consumer. A prose list of allowed field values becomes a schema enum that a validator enforces. The decision about which values to accept is now made by the validator, not by a reader interpreting the list.

## Criterion

Identify the decision, the rule that now encodes it, and the mechanism that applies the rule. A resolver can select a route from a table; a parser can reject malformed input. A workflow can require a human approval as an input without codifying how the human decides. Even a language standard can leave choices open: the [C11 draft](../../sources/wg14-n1570-behavior-definitions.ingest.md) distinguishes unspecified behavior from implementation-defined choices that an implementation must document. If only the envelope is checked, free-text instructions inside it remain interpreted.

Codification and [constraining](./constraining.md) can occur together. If the enum settles whether a disputed value is valid, the rewrite does both. If it reproduces an exhaustive, undisputed list exactly, it changes how membership is checked without changing which values are valid. More precise prose can constrain a reader without codifying the decision.

By contrast, adopting a pinned model package as the [governing reference](./governing-reference.md) fixes what counts as conforming execution, but does not rewrite the prompt or give its clauses mechanically enforced rules.

One reason to codify a decision is to [make its rule available for later deductions](../rules-can-support-questions-we-have-not-yet-thought-to-ask.md). If every accepted record passes the enum check, an inspector can exclude unlisted values without analyzing each producer. Codification does not guarantee that the rules capture the intended requirement or that an inspector can afford to predict every consequence. The latter is a [decomposition-based answerability](./decomposition-based-answerability.md) question for a stated case.

## Terminology

This definition is the KB's internal technical use of the word. It is narrower than ordinary "codification," which can mean putting norms into systematic written form, including legal codes, formal policies, or other precise prose. The programming-language term operational semantics ([Plotkin](../../sources/plotkin-origins-of-sos.ingest.md)) and operationalism's definition of a concept by measurement ([operationalism](../../sources/operationalism-sep.ingest.md)) are not used here; the [vocabulary collision ledger](../../reference/vocabulary-collision-ledger.md) records the senses.

## Scope

Use the term when a rule or operation has been committed to a symbolic artifact: code, scripts, schemas, validators, tests, parsers, route tables, grammars, type declarations, query expressions, or other artifacts whose rules a mechanism applies instead of a reader reinterpreting the decision on each use.

Examples: replacing an LLM slug generator with `python-slugify`; moving CSV statistics from LLM arithmetic to Python's `statistics` module; extracting mechanical frontmatter checks from a validation skill into a Python script; turning allowed frontmatter values into a schema enum; expressing a route decision as a table consumed by a resolver. Executable code is the main practical KB case because it inherits support from independently tested language semantics within the tested scope, and KB operations often need commands and validators.

## Exclusions

Writing a convention that stays in natural language constrains interpretation while keeping the model or human as the interpreter. A skill extracted from methodology notes is not codification while its instructions remain natural language. This is because [skills derive from methodology](../skills-derive-from-methodology.md) without changing [representational form](./representational-form.md): the instructions are still interpreted.

Turning a rule into legalese, a standards document, or a formal prose policy may be strong constraining while still depending on natural-language interpretation.

Structured Markdown, YAML, or JSON becomes codification only where a rule in that notation is mechanically applied.

An exact numerical claim can be stated and tested in natural language; it needs symbolic form only when it must be settled by a reference, such as mechanically repeatable computation or acceptance.

## Codified parts of a theory

A part of a retained theory that makes the move into symbolic form has consequences fixed by computation. A natural-language part's consequences depend on what its interpreter derives. A codified part's consequences are fixed by its reference. Codification alone does not supply diagnosis or successful repair. A failed check must be connected to the theory commitments it tests before it can guide candidate edits. [Addressability](./addressable-theory.md) makes parts available for inspection and separate revision; it does not guarantee that the identified part caused the failure or that the revision repairs it.

## Codification and relaxing

[Progressive constraining](../progressive-constraining-commits-only-after-patterns-stabilize.md) commits a pattern to code once observed runs show it is stable; committing a single LLM output instead fixes an arbitrary reading. How far codification can go depends on the available checks: [hard oracles make it easier, weak oracles resist it](../oracle-strength-spectrum.md). Every codification is a bet that the committed reading stays right. [Relaxing](../codification-and-relaxing-navigate-the-bitter-lesson-boundary.md) reopens choices the codification closed when the reading turns out to be a wrong proxy, or when a more general component handles the case well enough.

## Misuse Cases

- Calling every clearer instruction "codified" even though the consumer is still an LLM interpreting natural language.
- Calling legalistic or policy prose codified in this KB's technical sense just because it is formalized.
- Calling a natural-language skill codified merely because it has frontmatter. The frontmatter may be symbolic, but the instructions that guide behavior can still be natural-language.
- Treating agreement among consumers, or repeatability from one consumer, as sufficient for codification. Agreement does not rewrite an interpreted decision as a mechanical rule.
- Calling adoption of a pinned model codification when the instructions and the operation that executes them are unchanged.
- Treating a wrong output of an adopted package as a defect in the reference. The package specifies the output; whether it satisfies the requirement is the adequacy question, which codification leaves separate.
- Treating only executable code as codification. Schemas, grammars, tables, and other symbolic artifacts also codify when a mechanism applies the rewritten decision.
- Treating a codified check as a codified requirement. A validator excludes readings only within the predicate it checks; when that predicate is a [proxy](../exact-implementation-does-not-validate-a-requirement.md), the requirement itself remains interpreted.

---

Relevant Notes:

- [constraining](./constraining.md) — defined-in: what changes permission or preference rather than just the means of applying a rule
- [representational form](./representational-form.md) — defined-in: the distinction between interpreting and enforcing a rule
- [addressable theory](./addressable-theory.md) — defined-in: parts of a theory available for inspection and separate revision
- [skills derive from methodology](../skills-derive-from-methodology.md) — contrasts: derivation that stays natural language, where codification changes representational form
- [progressive constraining commits only after patterns stabilize](../progressive-constraining-commits-only-after-patterns-stabilize.md) — extends: when a pattern is stable enough to codify
- [spec mining as codification](../spec-mining-as-codification.md) — mechanism: observe behavior, extract patterns, write deterministic code
- [oracle strength spectrum](../oracle-strength-spectrum.md) — extends: how the available checks limit codification
- [codification and relaxing navigate the bitter-lesson boundary](../codification-and-relaxing-navigate-the-bitter-lesson-boundary.md) — extends: when to reverse a codification
- [Exact implementation does not validate a requirement against its objective](../exact-implementation-does-not-validate-a-requirement.md) — grounds: local conformance and fitness for purpose need different checks.
- [the verifiability gradient](../verifiability-gradient.md) — extends: the checks that decide how far constraining can go with confidence
- [Plotkin, The origins of structural operational semantics](../../sources/plotkin-origins-of-sos.ingest.md) — see-also: the programming-language sense of operational semantics, no longer used here
- [Operationalism](../../sources/operationalism-sep.ingest.md) — see-also: the measurement sense of operational, no longer used here
- [Governing reference](./governing-reference.md) — contrasts: adopting a standard for conformance does not rewrite the decision it governs
