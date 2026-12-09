# Candidate definition: representational form, governing reference, and opacity

This file states the working replacement for [representational form](../../theory/definitions/representational-form.md) and its seam with [codification](../../theory/definitions/codification.md), [addressable theory](../../theory/definitions/addressable-theory.md), and [behavioral authority](../../theory/definitions/behavioral-authority.md).

Revised 2026-12-09 after operator review. The earlier draft kept three axes and let representational form predict task-level editability. The operator's review removed that: a stripped binary, trained weights, and a large coupled codebase are treated the same way at a low inspection budget, and the reason is opacity, not form. Form is kept for what it still separates: natural-language artifacts such as prompts from code, and from weights.

## Vocabulary

The operator decided on 2026-12-09 to keep the three forms and add no registered vocabulary. This draft therefore uses terms the current definition already has, and adds one defined sub-term:

- **Governing reference**, **opaque**, **localized**, and **the localized forms** are kept from the current definition. *Localized* shifts slightly: a unit is localized when a reference assigns it a meaning, whether that reference is a language convention or a formal semantics.
- **Idealized derivation**, with **exact derivation** as its contrast, is new. It is defined inside the form definition, as *opaque* is today, and gets no row in the `AGENTS.md` vocabulary table. It leans on the KB's existing account of idealization.
- Earlier coinages are dropped: *execution governance*, *mechanistically fixed*, *implementation-pinned*, *exact non-opacity*, *idealized non-opacity*, *localized semantics*, and *decomposition approach*.

## The model in brief

Two questions decide how an evaluator treats an artifact under a consumer:

1. **Governing reference:** is the consumer held to a reference that settles what it does with the artifact?
2. **Opacity:** can an inspector derive a warranted answer to question Q within budget B?

A derivation is **exact** when it uses the governing reference's own rules. It is **idealized** when it uses a first-order model of those rules, with conceded exceptions bounded for the question. Where neither is available within the budget, the artifact is opaque for that question, and the evaluator treats the system as a black box and probes its behavior.

**Representational form** names the notation. It says which decomposition the notation supplies before any inspection work, and so which derivation is available by default: exact for `formal-symbolic`, idealized for `natural-language`, none for `distributed-parametric`.

---

## 1. Governing reference (what settles conformance)

What a consumer is held to is a property of the relation between an artifact and that consumer for an operation. It says what counts as a conforming execution. There are three cases:

1. **No governing reference (interpreted):** no mechanical reference fixes permitted outputs. A human or model reinterprets the artifact on each consumption. An unsettled boundary is underspecification; violating a settled clause is interpreter noncompliance.
2. **A specification:** users hold consumers to an articulated language standard, schema, or formal semantics, such as the C11 standard, JSON Schema, an instruction-set specification, or Python's language reference. A compiler or runtime that departs from the specification is buggy ([implementations do not establish shared semantics](../../theory/implementations-do-not-establish-shared-semantics.md)).
3. **An adopted implementation:** users adopt a frozen consumer package as the reference for an operation. Examples are a legacy interpreter with no written specification, or an LLM checkpoint together with its decoding procedure and runtime settings.

In the second and third cases the consumer is **reference-governed**: a mechanical reference settles what conforms, including any declared variation, delegated choice, or excluded guarantee, without reader judgment.

Pinning a version is a precondition for adopting an implementation, not the same act. A pinned model whose outputs merely repeat is still interpreted until users adopt the package as the reference.

The governing reference settles failure diagnosis, which opacity cannot. This preserves [prompting changes failure diagnosis with the semantic reference](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md):

- With **no governing reference**, an unwanted output from a prompt is diagnosed against the English requirement: underspecification or interpreter violation.
- Under **an adopted implementation**, the output conforms to the package, including its declared sampling variation. Failure against the caller's goal is inadequacy of the prompt–package program to the requirement. The author's English reading is a coarse behavioral prediction, tested against the package.

Because the governing reference belongs to the artifact–consumer relation, one stored object can sit under several. Model weights executed by their tensor runtime are governed by a specification: the runtime is held to the arithmetic it implements. That fact is true and harmless here. Under [ADR 124](../../reference/adr/124-retire-unique-operational-semantics-as-the-form-criterion.md) it reclassified the weights as symbolic.

The governing reference is no longer an axis that derives form. Adopting a model package changes what the consumer is held to and leaves the prompt's form unchanged.

---

## 2. Opacity (what forces black-box treatment)

An accessible artifact, together with its governing reference, is **opaque** for question Q and budget B when no available decomposition yields a warranted answer to Q within B.

A decomposition splits the artifact into parts that have local rules and that compose into the behavior asked about. Reading source structure, decompiling, applying an interpretability dictionary, and reading a prompt clause by clause are decompositions. Reading an addressed part whose answer is independent of the unread remainder (such as one entry in a large route table), or checking a proxy tied to the artifact (such as a proof certificate, type/schema invariant, or sound abstraction), counts as a derivation.

Every digital artifact has local rules at the elementary level: a gate, an instruction, a multiplication. Without an intermediate decomposition, independent-part lookup, or checked proxy, elementary rules alone give a derivation only when the whole elementary description fits the budget, as with a 3-gate circuit or a 4-weight linear model.

Scale, missing intermediate parts, and deliberate obfuscation are causes of opacity. They are not classes of artifact, and the definition does not distinguish them. A stripped binary, a checkpoint, and a 5M-line coupled codebase all fail under source-structure reading at a low budget, and all three are then probed.

They differ only in which other decomposition might succeed at a higher budget. A stripped binary was compiled from source, so a compact source-level decomposition exists and decompilation may recover it. Trained weights were fitted directly at the parameter level, and no such decomposition is guaranteed. An English reading of a prompt, or a sparse-autoencoder dictionary, therefore acts as a lossy approximation whose residual must be measured ([English can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md), [locating an intervention point does not establish safe repair](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md)). This is a fact about the decompositions, not a classification.

[Symbolic specification does not guarantee affordable inspection](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) develops the mechanisms.

### Exact and idealized derivation

A derivation can carry one of two warrants:

- **Exact derivation:** the decomposition's local rules are the governing reference's own, and they compose into the answer within the budget. A counterexample to the derived answer shows a defect in the consumer or the reference. Modular code under its language semantics is the main case.
- **Idealized derivation:** the decomposition's local rules come from a first-order model of the governing reference, not from the reference. The model's exceptions are conceded. The derivation is warranted for a question when it fits the budget and the idealization passes its adequacy assessment for that question: a declared use, named omitted mechanisms, a bound on their consequences, and explanatory dominance ([domain pricing routes an exception to idealization assessment but does not decide it](../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md)). A counterexample is an exception to price, or a refutation when it is unbounded or dominant for the declared use.

The question's tolerance decides which derivation is enough. A question that tolerates bounded exceptions can be answered by either. A question that tolerates none, such as a security guarantee, can only be answered exactly. *Opaque* keeps one meaning: no warranted derivation, of the kind the question needs, within the budget, from any available set of rules. A prompt can therefore be opaque for a zero-tolerance question and not opaque for a tolerant one.

The kind of derivation does not remove probing. It changes what is probed. An exact derivation needs none for the derived answer. An idealized derivation needs probing to establish the bound, part by part, and then permits derivation across the parts. Opacity leaves only probing of the whole.

The main case of idealized derivation is natural-language content under a model that honors its meaning, developed in section 3. A validated interpretability dictionary over weights, and a sound-enough abstraction of a large codebase, are candidates when they pass the same assessment.

### One system, two sets of rules

A derivation starts from a set of rules, so the first thing to state is which set. A prompt under an adopted model has two:

- **The package's own rules:** the arithmetic of the weights, the runtime, and the decoding procedure. These are the governing reference. A derivation from them is exact. For one input it is the forward pass, which is execution and not inspection. For a class of inputs it is opaque by scale, with no intermediate parts between a multiplication and the behavior asked about.
- **The semantics of the language:** the meanings the shared language assigns to the prompt's units, composed by the language's conventions. These are not the governing reference. They are a first-order model of it. A derivation from them is cheap and fits a small budget. Its warrant is idealized.

So the same system is exactly derivable and opaque under one set of rules, and idealized and not opaque under the other. Neither set gives an answer that is both exact and affordable.

Every system held to a governing reference has the first set: exact rules at the elementary level. What varies is whether a higher-level set exists, and what warrant it carries:

| System | Elementary rules | Higher-level rules |
|---|---|---|
| Source code under a specification | Exact; opaque at scale | The language semantics: exact, and affordable when the code is modular |
| Prompt under an adopted model | Exact; opaque | The semantics of the language: idealized, and affordable |
| Stripped binary | Exact; opaque at scale | Recovered structure, in a range that grows with the budget: nothing at a low budget, then recognized library routines and recovered functions. Exact where the recovery is checked against the binary, idealized where it is a heuristic lift |
| Checkpoint with no prompt in question | Exact; opaque | None supplied |

The cells are not verdicts on the artifact. Opacity is relative to the question and the budget, so each system is opaque for some questions and not for others, and more budget moves the line. The stripped binary shows the range most clearly. A small binary, or one question about one recovered routine, can be answered at a modest budget. A whole-program property of a large one cannot. The checkpoint differs from it in degree and in guarantee: a compact higher-level set exists for the binary and may be recovered, while for weights none is guaranteed at any budget.

The two levels are tied differently. For code the tie holds by construction: a conforming compiler and runtime preserve the language semantics, so the higher-level rules are also the governing reference's. For a prompt the tie is empirical: how closely the model's behavior follows the language is measured, and that measurement is the bound in the idealization.

This replaces the path-relative account in [ADR 124](../../reference/adr/124-retire-unique-operational-semantics-as-the-form-criterion.md). There, the weights were distributed-parametric under the interpreter path and symbolic under the runtime path. Here, nothing changes form. One system has two sets of rules, and an inspector chooses the set whose warrant the question needs and whose cost the budget allows.

### Two routes to black-box treatment

| | **Exact derivation fits Q, B** | **Idealized derivation fits Q, B** | **Opaque for Q, B** |
|---|---|---|---|
| **Reference-governed** | Derive the answer from the artifact and its reference. | Probe the parts to bound the exceptions, then derive across them. | Probe the whole: the reference exists, but no affordable derivation does. |
| **No governing reference** | Read what the text permits. | Predict what the consumer does from what the text says, within the bound. | Probe both. |

With no governing reference, the text can settle what is permitted, but nothing settles exactly what a given consumer will do. For behavior, the best available derivation is idealized. Opacity is the second route to black-box treatment: a governing reference with no affordable derivation of either kind.

---

## 3. Representational form (notation)

Form names the notation an [operative part](../../theory/definitions/operative-part.md) is written in. Commonplace keeps three coarse forms:

- **`formal-symbolic`** (shortened to **`symbolic`** where unambiguous): a notation with explicit syntax and composition rules, so a mechanical consumer can apply it part by part. Source code, schemas, route tables, machine code, and gate netlists are formal-symbolic.
- **`natural-language`**: units composed by the conventions of a human language. Notes, policies, skills, and prompts are natural-language. **Prompt** remains a model-input supply role, not a fourth form.
- **`distributed-parametric`** (abbreviated **`parametric`** in tables): numerical parameters whose notation supplies no unit decomposition above arithmetic (as opposed to a learned decision tree's explicit branch predicates or a keyed lookup table's independently addressed entries). Checkpoints, adapters, embedding spaces, and learned controllers are distributed-parametric.

Mixed artifacts are split by operative part.

`natural-language` and `formal-symbolic` are **the localized forms**: a reference assigns each unit a meaning. For natural language the reference is the shared language. For formal-symbolic content it is the notation's semantics.

### What separates a prompt from code

A formal-symbolic notation admits a mechanical consumer whose own rule can be read: the language semantics says how the meaning of the whole follows from the parts. Opacity can then arise only in the artifact, through scale, stripping, or obfuscation. A three-line script has an exact derivation.

A natural-language notation admits no such consumer. Only a human or a model can apply it. Its behavior under a consumer is therefore either unsettled (no governing reference) or settled by a consumer that is itself opaque (an adopted model package). An exact derivation is then unavailable whatever the artifact's size. A three-line prompt under an adopted model has no exact derivation of what an edit will do. It can still have an idealized one, as the following subsections develop.

The chain for a prompt under an adopted model is: the prompt is natural-language; its consumer is the model; the model is an opaque artifact under a runtime whose rule can be read.

### What separates a prompt from weights

Natural-language units are localized at the level of the task: the shared language assigns each unit a task-level meaning. The clause *"preserve personal names"* says what it is about without any derivation, and that meaning does not come from the consumer. A weight has an arithmetic rule and no task-level meaning of its own.

This difference holds even where neither has an exact derivation. A prompt under an adopted model and the model's checkpoint are both probed for what an edit will do. The prompt still has units an author can point at, read, and revise by intent. The checkpoint has none.

The language's meaning is a different reference from the consumer's rule. With no governing reference it is the conformance standard. Under an adopted implementation it is a coarse prediction of what the package does, and its fidelity must be measured ([English can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md)).

### Form as the decomposition a notation supplies

The two separations have one statement. Each form is the decomposition its notation supplies before any inspection work:

| Form | Supplied by the notation | Limit |
|---|---|---|
| `formal-symbolic` | Exact compositional meaning for each unit, at the level of the notation | Reaching task-level behavior takes derivation, which can exceed the budget |
| `natural-language` | Conventional task-level meaning for each unit | An idealization for any mechanical consumer (below); exact only as the standard when there is no governing reference |
| `distributed-parametric` | Nothing above arithmetic | Any task-level decomposition must be constructed and validated |

A stripped binary keeps the exact meaning of each instruction and nothing above it, which is why it is treated like weights at a low budget.

[Addressability](../../theory/definitions/addressable-theory.md) follows localization: a unit is addressable for revision when a reference assigns it a meaning at the level of the change. Predicting what the revision will do is a separate matter. It needs an exact or an idealized derivation, and for a prompt under a model only the idealized one is available.

### Localized does not mean exactly derivable

Localized says each unit has a meaning. It is a property of the notation and does not depend on a question, a budget, or a consumer. An exact derivation says an answer about what the system does follows from the governing reference within the budget. Two gaps separate them:

- **Reference gap:** the reference that gives the units their meaning is not the reference that governs behavior. A three-line prompt under an adopted model has clauses with clear English meanings, yet has no exact derivation, because the package and not English settles what happens. It has at best an idealized derivation when exceptions stay bounded within tolerance, and it is opaque for zero-tolerance questions.
- **Composition gap:** the unit meanings are the governing reference's, but composing them into the answer exceeds the budget. Every statement in a 5M-line codebase has an exact meaning, and a global invariant is still opaque.

A localized artifact has an exact derivation for a question when neither gap is open: its unit meanings come from the governing reference, and they compose into the answer within the budget. Another route needs no localization: the whole elementary description fits the budget, as with a 4-weight model, or a checked proxy discharges the unread remainder.

### Part-by-part reading of natural language is an idealization

A prompt built from parts, or a system built from prompts, can be analysed part by part. The analysis assumes a first-order model: each part does what its language says, and the parts do not interfere. That model is false in detail. It is kept as an idealization in the sense of [domain pricing routes an exception to idealization assessment but does not decide it](../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md): its exceptions are conceded, and it stays refutable through four commitments.

- **Declared use:** the question asked and the tolerance it allows.
- **Named omitted mechanisms:** the consumer departing from the language's meaning, and parts interacting through a shared context ([LLM context is composed without scoping](../../theory/llm-context-is-composed-without-scoping.md)).
- **A bound on their consequences** for the declared use, established by probing.
- **Explanatory dominance:** within the declared use, the part-by-part account carries more of the behavior than the corrections do.

Natural-language content therefore has an **idealized derivation** (section 2) when a part-by-part derivation fits the budget and the idealization passes this assessment for the question. The same exception can pass for one question and refute for another. Occasional interference between clauses is negligible for a drafting aid. It refutes the guarantee that a model never reveals a secret, because that guarantee quantifies over exactly the excepted cases.

**The regime is a class of consumers.** The idealization holds for models that honor the units' meanings: they follow each part by its meaning and keep interference between parts small. This is not a property of language models as such. A model can be built without it, and such a model is of little use for building larger systems, because nothing built from its prompts could be analysed part by part. Models are trained and chosen for this property, so the bound is selected for, not accidental. The selection is firmer for following a part by its meaning than for keeping parts from interfering (see semantic leakage below). The same selection supplies the pricing evidence: the field names the exceptions (instruction conflict, prompt injection, loss of mid-context instructions) and treats them as defects to measure and fix.

Two conditions keep this from being circular. First, the property is tested per model, independently of the system under analysis, so a failure is not excused by declaring the model not useful. Second, selection acts on common uses. The bound is loosest where selection is weakest: adversarial input, very long contexts, and rare combinations of parts.

**Semantic leakage attacks the non-interference half.** [Semantic leakage](../../sources/semantic-leakage-lms-gonen.ingest.md) is undue influence on a generation from prompt content that should not govern it. It matters here because it breaks the mechanism decomposition depends on, in three ways:

- A part's effect then depends on unrelated parts. A bound measured by probing the part alone does not transfer to the part in its place, so the idealization cannot be discharged part by part.
- It violates no clause, so adding a clause does not repair it ([context contamination operates below an agent's compliance reasoning](../../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md)).
- It grows with the amount of surrounding content, so the bound loosens as the system grows, which is where decomposition is needed most.

Gonen et al. report that instruction tuning increased leakage in the Llama models they compared. Selection for following instructions therefore does not by itself deliver non-interference. The two omitted mechanisms need separate bounds, and the second is the weaker one.

This parallels code. An exact decomposition holds for a conforming implementation, and conformance is a norm fixed by a specification. Here the counterpart is a graded tendency with no specification behind it.

The three forms differ in the derivation their supplied decomposition gives under a consumer. Form gives the default, not the verdict: the question's tolerance and the budget still decide.

| Form | Derivation from the supplied decomposition | What a counterexample shows |
|---|---|---|
| `formal-symbolic` | Exact under a mechanical reference (a specification or an adopted implementation); drops to idealized when fed to an interpreting model. | Under a mechanical reference: a defect in the consumer or the reference. Under an interpreting model: an exception to price or a refutation of the idealization. |
| `natural-language` | Idealized for behavior: exceptions conceded and bounded for a declared use (exact only for what the text permits as a standard). | An exception to price, or a refutation if it is unbounded or dominant for that use. |
| `distributed-parametric` | None supplied. A constructed dictionary must first earn dominance. | Nothing, until a first-order model exists. |

Separate model calls with interfaces enforced by a harness tighten the bound on the second omitted mechanism. A system of prompts and a single prompt built from parts differ in that bound, not in kind.

The KB reserves *near-decomposability* for Simon's dynamic-systems model ([pre-inspection dependency structure predicts accurate local reading](../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)), so this section states its conditions directly and does not borrow the term.

### What form no longer claims

Form does not predict inspection cost for a given question. That follows from the governing reference and from which decompositions work within the budget. Form says only which decomposition comes with the notation.

### Moves between forms

- **[Codification](../../theory/definitions/codification.md)** moves a rule or operation from natural-language into formal-symbolic form. It replaces a judging or opaque consumer with a mechanical one whose rule can be read, which replaces an idealized derivation with an exact one. That replacement is why codification yields readable rules, scope, and lower inference cost.
- **Adopting a model package** changes the governing reference only. The prompt stays natural-language and gains no exact derivation, so none of those gains follow. Its derivation remains idealized.
- **Training** moves content into distributed-parametric form.
- **[Relaxing](../../theory/codification-and-relaxing-navigate-the-bitter-lesson-boundary.md)** replaces a narrower extracted component with a more general one — either across forms (replacing code with a natural-language or learned component) or within the same form.

---

## Boundary cases

The last column answers a class-wide behavioral question at a low budget. An idealized derivation assumes a model that honors the units' meanings and a question that tolerates bounded exceptions.

| Operative artifact | Form | Governing reference for its consumer | Treatment |
|---|---|---|---|
| Python validator (`commonplace-validate`) | `formal-symbolic` | Specification | Exact derivation |
| Three-line script | `formal-symbolic` | Specification | Exact derivation |
| 5M-line coupled codebase | `formal-symbolic` | Specification | Probe (opaque) |
| Stripped binary or flattened netlist | `formal-symbolic` | Specification | Probe (opaque) at this budget; partly recoverable as the budget grows |
| Obfuscated circuit | `formal-symbolic` | Specification | Probe (opaque) |
| Script under a legacy interpreter with no specification | `formal-symbolic` | Adopted implementation | Exact derivation if the interpreter's rule is affordable to read |
| 4-weight linear model under its runtime | `distributed-parametric` | Specification | Exact derivation (fits the budget) |
| 70B checkpoint under its runtime | `distributed-parametric` | Specification | Probe (opaque) |
| Ordinary prompt read by whatever model runs | `natural-language` | None | Read what is permitted; idealized derivation of behavior |
| Three-line prompt under an adopted model package | `natural-language` | Adopted implementation | Idealized derivation; opaque for a zero-tolerance question |
| System of prompts with harness-enforced interfaces | `natural-language` parts, `formal-symbolic` harness | Parts: adopted implementation or none. Harness: specification | Idealized derivation with a tighter interference bound |
| Unvalidated YAML read by a model | `formal-symbolic` syntax (mixed if values are prose) | None | Read what is permitted; idealized derivation or probe for behavior |
| Skill with schema-checked frontmatter and prose steps | Mixed | Frontmatter: specification. Body: none | Frontmatter: exact derivation. Body: read, then idealized derivation or probe |

---

## Decided

- **Vocabulary (operator, 2026-12-09).** Keep the three forms. Register no new terms. Define opacity and the two kinds of derivation inside the form definition. See the vocabulary section above.

## Open choices before migration

1. **Whether form remains a field in the four-field record.** [Axes of artifact analysis](../../theory/axes-of-artifact-analysis.md) justifies the field by saying form determines review evidence, editing granularity, invalidation, and rollback. Under this model those follow from the governing reference and opacity. Recommended: keep the field and rewrite its justification around the decomposition each notation supplies. Localization still decides editing granularity for natural-language and source-level content.
2. **The scope of `codification`.** Recommended: reserve it for moving content into formal-symbolic form. Adopting a model package is described by that plain phrase. This removes the *"except adoption-based codification"* caveats from the downstream notes.
3. **Natural-language content under exact rules.** The current definition classifies instructions a clerk follows without insight, and a workflow step waiting for human approval, as symbolic. This draft does not rule on them. A controlled language with a formal grammar, such as Gherkin, is formal-symbolic by the notation criterion.
4. **Length of the form definition.** Holding the forms, the governing reference, opacity, and the two derivations in one file keeps the vocabulary closed. The idealization argument (consumer class, semantic leakage) is too long for a definition. Recommended: the definition states the idealized derivation and its four commitments, and a theory note carries the argument.
