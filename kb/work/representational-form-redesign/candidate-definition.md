# Candidate definition: execution governance, opacity, and notation

This file states the working replacement for [representational form](../../theory/definitions/representational-form.md) and its seam with [codification](../../theory/definitions/codification.md), [addressable theory](../../theory/definitions/addressable-theory.md), and [behavioral authority](../../theory/definitions/behavioral-authority.md).

Revised 2026-12-09 after operator review. The earlier draft kept three axes and let representational form predict task-level editability. The operator's review removed that: a stripped binary, trained weights, and a large coupled codebase are treated the same way at a low inspection budget, and the reason is opacity, not form. Form is kept for what it still separates: natural-language artifacts such as prompts from code, and from weights.

## The model in brief

Two questions decide how an evaluator treats an artifact under a consumer:

1. **Execution governance:** is there a fixed rule that settles what the consumer does with the artifact?
2. **Opacity:** given a fixed rule, can an inspector derive an answer to question Q within budget B?

Non-opacity has two grades. **Exact non-opacity** gives a derivation from the governing rule itself. **Idealized non-opacity** gives a derivation from a first-order model of that rule, with conceded exceptions bounded for the question. Where neither holds, the evaluator treats the system as a black box and probes its behavior.

**Representational form** names the notation. It says which decomposition the notation supplies before any inspection work. That separates prompts from code and from weights.

---

## 1. Execution governance (what settles conformance)

Execution governance is a property of the relation between an artifact and a consumer for an operation. It says what counts as a conforming execution:

1. **Interpreted:** no mechanical reference fixes permitted outputs. A human or model reinterprets the artifact on each consumption. An unsettled boundary is underspecification; violating a settled clause is interpreter noncompliance.
2. **Specification-governed:** users hold consumers to an articulated language standard, schema, or formal semantics, such as the C11 standard, JSON Schema, an instruction-set specification, or Python's language reference. A compiler or runtime that departs from the specification is buggy ([implementations do not establish shared semantics](../../theory/implementations-do-not-establish-shared-semantics.md)).
3. **Implementation-governed:** users adopt a frozen consumer package as the reference for an operation. Examples are a legacy interpreter with no written specification, or an LLM checkpoint together with its decoding procedure and runtime settings.

Specification-governed and implementation-governed execution are together **mechanistically fixed**: a rule settles each step without reader judgment.

Pinning a version is a precondition for implementation governance, not the same act. A pinned model whose outputs merely repeat is still interpreted until users adopt the package as the reference. The name *implementation-pinned* from the earlier draft is dropped for that reason.

Governance settles failure diagnosis, which opacity cannot. This preserves [prompting changes failure diagnosis with the semantic reference](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md):

- Under **interpreted** governance, an unwanted output from a prompt is diagnosed against the English requirement: underspecification or interpreter violation.
- Under **implementation-governed** execution, the output conforms to the package, including its declared sampling variation. Failure against the caller's goal is requirement inadequacy. The author's English reading is a coarse behavioral prediction, tested against the package.

Because governance belongs to the artifact–consumer relation, one stored object can sit under several regimes. Model weights executed by their tensor runtime are specification-governed: the runtime is held to the arithmetic it implements. That fact is true and harmless here. Under [ADR 124](../../reference/adr/124-retire-unique-operational-semantics-as-the-form-criterion.md) it reclassified the weights as symbolic.

---

## 2. Opacity (what forces black-box treatment)

An accessible artifact, together with its governing rule, is **opaque** for question Q and budget B when no available decomposition approach yields a warranted answer to Q within B.

A **decomposition approach** splits the artifact into parts that have local rules and that compose into the behavior asked about. Reading source structure, decompiling, applying an interpretability dictionary, and reading a prompt clause by clause are decomposition approaches. A checked proxy, such as a proof certificate or a sound abstraction, counts as a derivation.

Every digital artifact has local rules at the elementary level: a gate, an instruction, a multiplication. That alone gives a derivation only when the whole elementary description fits the budget, as with a 3-gate circuit or a 4-weight linear model.

Scale, missing intermediate parts, and deliberate obfuscation are causes of opacity. They are not classes of artifact, and the definition does not distinguish them. A stripped binary, a checkpoint, and a 5M-line coupled codebase all fail under source-structure reading at a low budget, and all three are then probed.

They differ only in which other approach might succeed at a higher budget. A stripped binary was compiled from source, so a compact source-level decomposition exists and decompilation may recover it. Trained weights were fitted directly at the parameter level, and no such decomposition is guaranteed. An English reading of a prompt, or a sparse-autoencoder dictionary, therefore acts as a lossy approximation whose residual must be measured ([English can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md), [locating an intervention point does not establish safe repair](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md)). This is a fact about the approaches, not a classification.

[Symbolic specification does not guarantee affordable inspection](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) develops the mechanisms.

### Exact and idealized non-opacity

A derivation can carry one of two warrants, so non-opacity has two grades:

- **Exact non-opacity:** the decomposition's local rules are the governing rule's own, and they compose into the answer within the budget. A counterexample to the derived answer shows a defect in the consumer or the reference. Modular code under its language semantics is the main case.
- **Idealized non-opacity:** the decomposition's local rules come from a first-order model of the governing rule, not from the rule. The model's exceptions are conceded. The derivation is warranted for a question when it fits the budget and the idealization passes its adequacy assessment for that question: a declared use, named omitted mechanisms, a bound on their consequences, and explanatory dominance ([domain pricing routes an exception to idealization assessment but does not decide it](../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md)). A counterexample is an exception to price, or a refutation when it is unbounded or dominant for the declared use.

An artifact is **opaque** for a question when it has neither grade within the budget.

Idealized non-opacity is relative to one more thing than exact non-opacity: the tolerance of the question. A question that tolerates no exceptions, such as a security guarantee, can only be answered exactly. For that question an idealized derivation gives no warrant, and the artifact is opaque.

The grade does not remove probing. It changes what is probed. Exact non-opacity needs none for the derived answer. Idealized non-opacity needs probing to establish the bound, part by part, and then permits derivation across the parts. Opacity leaves only probing of the whole.

The main case is natural-language content under a model that honors its meaning, developed in section 3. A validated interpretability dictionary over weights, and a sound-enough abstraction of a large codebase, are candidates for the same grade when they pass the same assessment.

### Two routes to black-box treatment

| | **Exactly non-opaque for Q, B** | **Idealized non-opaque for Q, B** | **Opaque for Q, B** |
|---|---|---|---|
| **Mechanistically fixed** | Derive the answer from the artifact and its rule. | Probe the parts to bound the exceptions, then derive across them. | Probe the whole: the rule exists, but no affordable derivation does. |
| **Interpreted** | Read what the text permits. | Predict what the consumer does from what the text says, within the bound. | Probe both. |

Under interpreted governance, the text can settle what is permitted, but nothing settles exactly what a given consumer will do. For behavior, the best available grade is idealized. Opacity is the second route to black-box treatment: a fixed rule with no affordable derivation of either grade.

---

## 3. Representational form (notation)

Form names the notation an [operative part](../../theory/definitions/operative-part.md) is written in. Commonplace keeps three coarse forms:

- **`formal-symbolic`** (shortened to **`symbolic`** where unambiguous): a notation with explicit syntax and composition rules, so a mechanical consumer can apply it part by part. Source code, schemas, route tables, machine code, and gate netlists are formal-symbolic.
- **`natural-language`**: units composed by the conventions of a human language. Notes, policies, skills, and prompts are natural-language. **Prompt** remains a model-input supply role, not a fourth form.
- **`distributed-parametric`** (abbreviated **`parametric`** in tables): numerical parameters fitted by optimization. Checkpoints, adapters, embedding spaces, and learned controllers are distributed-parametric.

Mixed artifacts are split by operative part.

### What separates a prompt from code

A formal-symbolic notation admits a mechanical consumer whose own rule is non-opaque: the language semantics says how the meaning of the whole follows from the parts. Opacity can then arise only in the artifact, through scale, stripping, or obfuscation. A three-line script is non-opaque.

A natural-language notation admits no such consumer. Only a human or a model can apply it. Its behavior under a consumer is therefore either unsettled (interpreted) or settled by a consumer that is itself opaque (implementation-governed by a model package). Exact non-opacity is then unavailable whatever the artifact's size. A three-line prompt under an adopted model has no exact derivation of what an edit will do. It can still be idealized non-opaque, as the following subsections develop.

The chain for a prompt under an adopted model is: the prompt is natural-language; its consumer is the model; the model is an opaque artifact under a non-opaque runtime.

### What separates a prompt from weights

Natural-language content has **localized semantics**: the shared language assigns each unit a task-level meaning. The clause *"preserve personal names"* says what it is about without any derivation, and that meaning does not come from the consumer. A weight has an arithmetic rule and no task-level meaning of its own.

This difference holds even where both are opaque. A prompt under an adopted model and the model's checkpoint are both probed for what an edit will do. The prompt still has units an author can point at, read, and revise by intent. The checkpoint has none.

The language's meaning is a different reference from the consumer's rule. Under interpreted governance it is the conformance standard. Under implementation governance it is a coarse prediction of what the package does, and its fidelity must be measured ([English can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md)).

### Form as the decomposition a notation supplies

The two separations have one statement. Each form is the decomposition approach its notation supplies before any inspection work:

| Form | Supplied by the notation | Limit |
|---|---|---|
| `formal-symbolic` | Exact compositional meaning for each unit, at the level of the notation | Reaching task-level behavior takes derivation, which can exceed the budget |
| `natural-language` | Conventional task-level meaning for each unit | An idealization for any mechanical consumer (below); exact only as the standard under interpreted governance |
| `distributed-parametric` | Nothing above arithmetic | Any task-level decomposition must be constructed and validated |

A stripped binary keeps the exact meaning of each instruction and nothing above it, which is why it is treated like weights at a low budget.

[Addressability](../../theory/definitions/addressable-theory.md) follows localized semantics: a unit is addressable for revision when something assigns it a meaning at the level of the change.

### Localized semantics is not non-opacity

Localized semantics says each unit has a meaning. It is a property of the notation and does not depend on a question, a budget, or a consumer. Non-opacity says an answer about what the system does can be derived within the budget. Two gaps separate them:

- **Reference gap:** the reference that gives the units their meaning is not the rule that governs behavior. A three-line prompt under an adopted model has clauses with clear English meanings, and it is opaque, because the package and not English settles what happens.
- **Composition gap:** the unit meanings are the governing rule, but composing them into the answer exceeds the budget. Every statement in a 5M-line codebase has an exact meaning, and a global invariant is still opaque.

An artifact is non-opaque for a question when neither gap is open: its unit meanings come from the governing reference, and they compose into the answer within the budget. The other way to be non-opaque needs no localized semantics: the whole elementary description fits the budget, as with a 4-weight model.

### Part-by-part reading of natural language is an idealization

A prompt built from parts, or a system built from prompts, can be analysed part by part. The analysis assumes a first-order model: each part does what its language says, and the parts do not interfere. That model is false in detail. It is kept as an idealization in the sense of [domain pricing routes an exception to idealization assessment but does not decide it](../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md): its exceptions are conceded, and it stays refutable through four commitments.

- **Declared use:** the question asked and the tolerance it allows.
- **Named omitted mechanisms:** the consumer departing from the language's meaning, and parts interacting through a shared context ([LLM context is composed without scoping](../../theory/llm-context-is-composed-without-scoping.md)).
- **A bound on their consequences** for the declared use, established by probing.
- **Explanatory dominance:** within the declared use, the part-by-part account carries more of the behavior than the corrections do.

Natural-language content therefore has **idealized non-opacity** (section 2) when a part-by-part derivation fits the budget and the idealization passes this assessment for the question. The same exception can pass for one question and refute for another. Occasional interference between clauses is negligible for a drafting aid. It refutes the guarantee that a model never reveals a secret, because that guarantee quantifies over exactly the excepted cases.

**The regime is a class of consumers.** The idealization holds for models that honor localized semantics: they follow each part by its meaning and keep interference between parts small. This is not a property of language models as such. A model can be built without it, and such a model is of little use for building larger systems, because nothing built from its prompts could be analysed part by part. Models are trained and chosen for this property, so the bound is selected for, not accidental. The selection is firmer for following a part by its meaning than for keeping parts from interfering (see semantic leakage below). The same selection supplies the pricing evidence: the field names the exceptions (instruction conflict, prompt injection, loss of mid-context instructions) and treats them as defects to measure and fix.

Two conditions keep this from being circular. First, the property is tested per model, independently of the system under analysis, so a failure is not excused by declaring the model not useful. Second, selection acts on common uses. The bound is loosest where selection is weakest: adversarial input, very long contexts, and rare combinations of parts.

**Semantic leakage attacks the non-interference half.** [Semantic leakage](../../sources/semantic-leakage-lms-gonen.ingest.md) is undue influence on a generation from prompt content that should not govern it. It matters here because it breaks the mechanism decomposition depends on, in three ways:

- A part's effect then depends on unrelated parts. A bound measured by probing the part alone does not transfer to the part in its place, so the idealization cannot be discharged part by part.
- It violates no clause, so adding a clause does not repair it ([context contamination operates below an agent's compliance reasoning](../../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md)).
- It grows with the amount of surrounding content, so the bound loosens as the system grows, which is where decomposition is needed most.

Gonen et al. report that instruction tuning increased leakage in the Llama models they compared. Selection for following instructions therefore does not by itself deliver non-interference. The two omitted mechanisms need separate bounds, and the second is the weaker one.

This parallels code. An exact decomposition holds for a conforming implementation, and conformance is a norm fixed by a specification. Here the counterpart is a graded tendency with no specification behind it.

The three forms differ in the warrant their supplied decomposition carries:

| Form | Warrant of the supplied decomposition | What a counterexample shows |
|---|---|---|
| `formal-symbolic` | Exact. | A defect in the consumer or the reference. |
| `natural-language` | Idealized: exceptions conceded and bounded for a declared use. | An exception to price, or a refutation if it is unbounded or dominant for that use. |
| `distributed-parametric` | None supplied. A constructed dictionary must first earn dominance. | Nothing, until a first-order model exists. |

Separate model calls with interfaces enforced by a harness tighten the bound on the second omitted mechanism. A system of prompts and a single prompt built from parts differ in that bound, not in kind.

The KB reserves *near-decomposability* for Simon's dynamic-systems model ([pre-inspection dependency structure predicts accurate local reading](../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)), so this section states its conditions directly and does not borrow the term.

### What form no longer claims

Form does not predict inspection cost for a given question. That follows from governance and from which decomposition approaches work within the budget. Form says only which approach comes with the notation.

### Moves between forms

- **[Codification](../../theory/definitions/codification.md)** moves a rule or operation from natural-language into formal-symbolic form. It replaces a judging or opaque consumer with a mechanical one whose rule is non-opaque, which moves the operation from idealized to exact non-opacity. That replacement is why codification yields readable rules, scope, and lower inference cost.
- **Adopting a model package** changes governance only. The prompt stays natural-language and gains no exact derivation, so none of those gains follow. Its non-opacity remains idealized.
- **Training** moves content into distributed-parametric form.
- **[Relaxing](../../theory/codification-and-relaxing-navigate-the-bitter-lesson-boundary.md)** replaces a narrower formal component with a broader learned or natural-language one.

---

## Boundary cases

The last column answers a class-wide behavioral question at a low budget. Idealized derivation assumes a model that honors localized semantics and a question that tolerates bounded exceptions.

| Operative artifact | Form | Governance under its consumer | Treatment |
|---|---|---|---|
| Python validator (`commonplace-validate`) | `formal-symbolic` | Specification-governed | Derive |
| Three-line script | `formal-symbolic` | Specification-governed | Derive |
| 5M-line coupled codebase | `formal-symbolic` | Specification-governed | Probe (opaque) |
| Stripped binary or flattened netlist | `formal-symbolic` | Specification-governed | Probe (opaque) |
| Obfuscated circuit | `formal-symbolic` | Specification-governed | Probe (opaque) |
| Script under a legacy interpreter with no specification | `formal-symbolic` | Implementation-governed | Derive if the interpreter's rule is affordable to read |
| 4-weight linear model under its runtime | `distributed-parametric` | Specification-governed | Derive (fits the budget) |
| 70B checkpoint under its runtime | `distributed-parametric` | Specification-governed | Probe (opaque) |
| Ordinary prompt read by whatever model runs | `natural-language` | Interpreted | Read what is permitted; idealized derivation of behavior |
| Three-line prompt under an adopted model package | `natural-language` | Implementation-governed | Idealized derivation; opaque for a zero-tolerance question |
| System of prompts with harness-enforced interfaces | `natural-language` parts, `formal-symbolic` harness | Parts implementation-governed or interpreted; harness specification-governed | Idealized derivation with a tighter interference bound |
| Unvalidated YAML read by a model | `formal-symbolic` | Interpreted | Read what is permitted; probe behavior |
| Skill with schema-checked frontmatter and prose steps | Mixed | Frontmatter specification-governed; body interpreted | Frontmatter: derive. Body: read and probe |

---

## Open choices before migration

1. **Whether form remains a field in the four-field record.** [Axes of artifact analysis](../../theory/axes-of-artifact-analysis.md) justifies the field by saying form determines review evidence, editing granularity, invalidation, and rollback. Under this model those follow from governance and opacity. Recommended: keep the field and rewrite its justification around the decomposition each notation supplies. Localized semantics still decides editing granularity for natural-language and source-level content.
2. **Where execution governance lives.** Recommended: inside [behavioral authority](../../theory/definitions/behavioral-authority.md), which already records consumer, channel, and force, and already carries model version pinning in `agentic-analysis-records.md`. The two-route table then belongs in the opacity note, not in `representational-form.md`.
3. **The scope of `codification`.** Recommended: reserve it for moving content into formal-symbolic form. Adopting a model package gets its own name. This removes the *"except adoption-based codification"* caveats from the downstream notes.
4. **The name of the third governance regime.** This draft uses *implementation-governed*. The alternative *implementation-pinned* names the technical act and invites the repeatability confusion.
5. **Natural-language content under exact rules.** The current definition classifies instructions a clerk follows without insight, and a workflow step waiting for human approval, as symbolic. This draft does not rule on them. A controlled language with a formal grammar, such as Gherkin, is formal-symbolic by the notation criterion.
6. **Where opacity is defined, and which new terms are registered.** Opacity is now a main concept with four parameters and two grades, and it is a subsection of `representational-form.md` today. Recommended: give it its own definition file. *Exact non-opacity*, *idealized non-opacity*, *localized semantics*, and *execution governance* were coined in this draft and are candidates for the vocabulary table.
