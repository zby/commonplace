# Candidate definition: representational form, governing reference, and opacity

This file states the working replacement for [representational form](../../theory/definitions/representational-form.md) and its seam with [codification](../../theory/definitions/codification.md), [addressable theory](../../theory/definitions/addressable-theory.md), and [behavioral authority](../../theory/definitions/behavioral-authority.md).

Revised 2026-12-09 after operator review. The earlier draft kept three axes and let representational form predict task-level editability. The operator's review removed that: a stripped binary, trained weights, and a large coupled codebase are treated the same way at a low inspection budget, and the reason is opacity, not form. Form is kept for what it still separates: natural-language artifacts such as prompts from code, and from weights.

## Vocabulary

The operator decided on 2026-12-09 to keep the three forms and to add as little vocabulary as possible. This draft uses terms the current definition already has, and adds one technical term:

- **Governing reference**, **opaque**, **localized**, and **the localized forms** are kept from the current definition. *Localized* shifts slightly: a unit is localized when a reference assigns it a meaning, whether that reference is a language convention or a formal semantics.
- **Recursive decomposition** is the one technical term this draft adds (operator, 2026-12-09). It names how an inspector answers a question about a system without running it: split the system into parts with rules, and split again until every part is an atom whose rule fits the budget. It comes in two warrants, **exact decomposition** and **idealized decomposition**. It is defined inside the form definition and is a candidate for the `AGENTS.md` vocabulary table.
- The phrase already appears in the KB for splitting a task into focused frames that each fit effective capacity ([decomposition heuristics for bounded-context scheduling](../../theory/decomposition-heuristics-for-bounded-context-scheduling.md)). That is the same structure applied to work instead of inspection. A [block-and-interface decomposition](../../reference/vocabulary-unifications/addressability-and-block-and-interface-decomposition.md) is one level of it.
- Earlier coinages are dropped: *execution governance*, *mechanistically fixed*, *implementation-pinned*, *exact non-opacity*, *idealized non-opacity*, *localized semantics*, *decomposition approach*, and *derivation*. *Derive* already has other jobs in the KB: the `derived-from` relation, and a formal semantics that "could be derived" from a governing reference.

## The model in brief

Two questions decide how an evaluator treats an artifact under a consumer:

1. **Governing reference:** is the consumer held to a reference that settles what it does with the artifact?
2. **Opacity:** does a recursive decomposition of the system answer question Q within budget B?

A recursive decomposition splits the system into parts with rules, down to atoms whose rules fit the budget. It is **exact** when it uses the governing reference's own rules. It is **idealized** when it uses a first-order model of those rules, with conceded exceptions bounded for the question. Where neither is available within the budget, the artifact is opaque for that question, and the evaluator treats the system as a black box and probes its behavior.

**Representational form** names the notation. It says which decomposition the notation supplies before any inspection work, and so which warrant a decomposition has by default: exact for `formal-symbolic`, idealized for `natural-language`, none for `distributed-parametric`.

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

The governing reference is no longer an axis that determines form. Adopting a model package changes what the consumer is held to and leaves the prompt's form unchanged.

---

## 2. Opacity (what forces black-box treatment)

An accessible artifact, together with its governing reference, is **opaque** for question Q and budget B when no available recursive decomposition (of the artifact or of a checked proxy tied to it), of the warrant the question needs, answers Q within B.

### Recursive decomposition and its base case

A **recursive decomposition** splits a system into parts, gives each part a rule, and composes those rules into an answer about a class of inputs or about what an edit will do. Below, *decomposition* alone means this. Reading source structure, decompiling, applying an interpretability dictionary, and reading a prompt clause by clause are ways to obtain one.

The recursion is in the parts. A part is either small enough that its rule as a whole fits the budget, or it is decomposed again. A part of the first kind is an **atom**. A 3-gate circuit or a 4-weight linear model is an atom: it has no intermediate parts and needs none, because it can be understood as a whole. The atom and the decomposed system meet one condition, applied at each level: the rules held at that level, and their composition, fit the budget. A system that is an atom is the case with one level.

The recursion is what lets an inspector answer a question about a large system at a small budget. Under a working-set limit — or under a total-effort budget when untouched parts' rules are already established — the budget binds at each level, not on the total: the inspector descends only the branches the question touches and takes every other part by its rule alone (verifying untouched summaries from scratch still charges total effort unless reused; see [pre-inspection dependency structure predicts accurate local reading](../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)).

The budget sets the size of an atom. A better tool or a more expert inspector has larger atoms.

### What the budget counts

The budget is not one quantity. A decomposition incurs several kinds of cost, and any of them can be the one that binds:

| Cost | What it pays for | Typical unit |
|---|---|---|
| Obtaining | Finding the parts and their rules: reading structure, decompiling, training a dictionary | Search effort, tooling, compute |
| Holding | Keeping in view the rules needed at one level | Working memory, context window |
| Composing | Getting from the rules to the answer | Steps, depth, time |
| Bounding exceptions | For an idealized decomposition, probing to establish the bound, and bearing the exceptions that remain | Samples, and the consequences of an error |
| Checking | Letting a second inspector confirm the answer | Size of each step a checker must redo |

Two limits apply together. Holding and checking are limited at each step. Obtaining, composing, and bounding exceptions are limited in total across all steps. A decomposition fits the budget only when it meets both.

Some costs are prepaid. A notation supplies its decomposition, so obtaining it costs nothing. A reader who knows the language has already paid for its vocabulary. An interpretability dictionary has to be paid for in full.

The causes of opacity are these costs binding:

- **Scale** makes holding and composing exceed the budget.
- **Missing intermediate parts** leave obtaining as the cost: a decomposition must be recovered or constructed.
- **Deliberate obfuscation** raises the cost of obtaining on purpose.
- **A zero-tolerance question** makes the cost of exceptions unbounded, which rules out an idealized decomposition.

A system is opaque for a question when, for every available decomposition of the needed warrant, at least one of these costs exceeds what the inspector can spend.

**One cost, formalized.** The complexity-based account of compositionality ([ingest](../../sources/complexity-based-theory-of-compositionality.ingest.md)) is an example of what formalizing one of these costs looks like. It takes description length as the only constraint and charges a decomposition for two things: the length of the function that composes the parts, and the bits needed to correct that function's errors. This gives exact statements of several points this definition makes informally:

- A lookup table is a bad decomposition even when it is never wrong, because its composing function grows with every case.
- The cost has the shape rules plus exceptions, which is the shape of an idealized decomposition.
- Parts supplied with a language are cheaper to use than parts that must be found, and finding the best parts is intractable.

The account is formal and idealized about that one constraint. This definition differs from it in two ways, both required by practical use. It admits every cost that can bind an inspector, not description length alone, and it treats exceptions by the question's tolerance and not by their average. It also has two limits where the paper has one. Description lengths add: a description built from nested parts still sums to one number, and that total is the only thing the paper charges. A practical inspector is bound twice. Each step must fit a per-step limit: what must be held in view at once, and what a checker must redo. All the steps together must fit a total: time, effort, and probing samples. A total alone would let one step be too large to carry out. A per-step limit alone would allow a decomposition with more steps than anyone can afford. Recursion serves both. It keeps each step small, and it shortens the total because the inspector skips every branch the question does not touch ([feasibility is the heaviest fork's net load](../../theory/feasibility-is-the-heaviest-forks-net-load.md) states the per-step limit for work).

This definition therefore names the costs and fixes no measure. A use of the definition states which cost binds and in what unit. The KB's candidate predictors of where local reading is accurate are still conjectures ([pre-inspection dependency structure predicts accurate local reading](../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)).

**Decomposition is not execution.** Execution runs the system on one input. It is exact and cheap for anything held to a governing reference, including a model, where it is the forward pass. It answers for that input only, and running many inputs is probing. A system can always be executed and still be opaque.

Two neighbouring cases:

- Reading an addressed part whose answer is independent of the unread remainder, such as one entry in a large route table, is a decomposition in which one part suffices.
- Checking a proxy tied to the artifact, such as a proof certificate, a type or schema invariant, or a sound abstraction, relocates the recursive decomposition onto the proxy rather than decomposing the artifact itself ([an inspector reading less than an artifact needs non-reading warrant for the rest](../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md)).

Every digital artifact has rules at the elementary level: a gate, an instruction, a multiplication. Where there are no intermediate parts, the elementary level is the only level, and it serves only when the whole artifact is an atom.

Scale, missing intermediate parts, and deliberate obfuscation are causes of opacity. They are not classes of artifact, and the definition does not distinguish them. A stripped binary, a checkpoint, and a 5M-line coupled codebase all fail under source-structure reading at a low budget, and all three are then probed.

They differ only in which other decomposition might succeed at a higher budget. A stripped binary was compiled from source, so a compact source-level decomposition exists and decompilation may recover it. Trained weights were fitted directly at the parameter level, and no such decomposition is guaranteed. An English reading of a prompt, or a sparse-autoencoder dictionary, therefore acts as a lossy approximation whose residual must be measured ([English can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md), [locating an intervention point does not establish safe repair](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md)). This is a fact about the decompositions, not a classification.

[Symbolic specification does not guarantee affordable inspection](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) develops the mechanisms.

### Exact and idealized decomposition

A decomposition carries one of two warrants:

- **Exact decomposition:** every rule it uses, for the parts and for their composition, is the governing reference's own. A counterexample to the answer shows a defect in the consumer or the reference. Modular code under its language semantics is the main case.
- **Idealized decomposition:** at least one rule it uses comes from a first-order model of the governing reference, not from the reference. The model's exceptions are conceded. The decomposition is warranted for a question when it fits the budget and the idealization passes its adequacy assessment for that question: a declared use, named omitted mechanisms, a bound on their consequences, and explanatory dominance ([domain pricing routes an exception to idealization assessment but does not decide it](../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md)). A counterexample is an exception to price, or a refutation when it is unbounded or dominant for the declared use.

The idealized rule can sit in either place. It can be an atom's rule: the part does what its description says. It can be the composition rule: the parts do not interfere. Atoms therefore carry the same two warrants:

| Atom | Its rule as a whole | Warrant |
|---|---|---|
| 3-gate circuit | The truth table, read off the internals | Exact |
| Library function | Its contract | Exact if verified; idealized if taken from documentation |
| Model call with a short prompt | What the language says the prompt asks for | Idealized, with the bound established by probing |

The question's tolerance decides which warrant is enough. A question that tolerates bounded exceptions can be answered by either. A question that tolerates none, such as a security guarantee, needs an exact decomposition. *Opaque* keeps one meaning: no decomposition of the warrant the question needs fits the budget. A prompt can therefore be opaque for a zero-tolerance question and not opaque for a tolerant one.

The warrant does not remove probing. It changes what is probed. An exact decomposition needs none for the answer it gives. An idealized decomposition needs probing to establish the bound, part by part, and then permits composing across the parts. Opacity leaves only probing of the whole.

The main case of idealized decomposition is natural-language content under a model that honors its meaning, developed in section 3. A validated interpretability dictionary over weights, and a sound-enough abstraction of a large codebase, are candidates when they pass the same assessment.

### One system, two decompositions

A decomposition uses a set of rules, so the first thing to state is which set. A prompt under an adopted model has two:

- **The package's own rules:** the arithmetic of the weights, the runtime, and the decoding procedure. These are the governing reference, so the rules are exact. For one input they give the forward pass, which is execution. For a class of inputs there are no intermediate parts between a multiplication and the behavior asked about, and the whole is far too large to be an atom, so no exact decomposition fits the budget.
- **The semantics of the language:** the meanings the shared language assigns to the prompt's units, composed by the language's conventions. These are not the governing reference. They are a first-order model of it. A decomposition by them is cheap and fits a small budget. Its warrant is idealized.

Under the first set the rules are exact, and no decomposition for a class of inputs fits the budget. Under the second set an idealized decomposition fits. The system is therefore not opaque for a tolerant question and opaque for a zero-tolerance one. Neither set gives an answer that is both exact and affordable.

Every system held to a governing reference has the first set: exact rules at the elementary level. What varies is whether a higher-level set exists, and what warrant it carries:

| System | Elementary rules | Higher-level rules |
|---|---|---|
| Source code under a specification | Exact; too many to compose at scale | The language semantics: exact, and affordable when the code is modular |
| Prompt under an adopted model | Exact; too many to compose | The semantics of the language: idealized, and affordable |
| Stripped binary | Exact; too many to compose at scale | Recovered structure, in a range that grows with the budget: nothing at a low budget, then recognized library routines and recovered functions. Exact where the recovery is checked against the binary, idealized where it is a heuristic lift |
| Checkpoint with no prompt in question | Exact; too many to compose | None supplied |

The cells are not verdicts on the artifact. Opacity is relative to the question and the budget, so each system is opaque for some questions and not for others, and more budget moves the line. The stripped binary shows the range most clearly. A small binary, or one question about one recovered routine, can be answered at a modest budget. A whole-program property of a large one cannot. The checkpoint differs from it in degree and in guarantee: a compact higher-level set exists for the binary and may be recovered, while for weights none is guaranteed at any budget.

The two levels are tied differently. For code the tie holds by construction: a conforming compiler and runtime preserve the language semantics, so the higher-level rules are also the governing reference's. For a prompt the tie is empirical: how closely the model's behavior follows the language is measured, and that measurement is the bound in the idealization.

This replaces the path-relative account in [ADR 124](../../reference/adr/124-retire-unique-operational-semantics-as-the-form-criterion.md). There, the weights were distributed-parametric under the interpreter path and symbolic under the runtime path. Here, nothing changes form. One system has two sets of rules, and an inspector chooses the set whose warrant the question needs and whose cost the budget allows.

### Two routes to black-box treatment

| | **Exact decomposition fits Q, B** | **Idealized decomposition fits Q, B** | **Opaque for Q, B** |
|---|---|---|---|
| **Reference-governed** | Answer from the artifact and its reference. | Probe the parts to bound the exceptions, then compose across them. | Probe the whole: the reference exists, but no affordable decomposition does. |
| **No governing reference** | Read what the text permits. | Predict what the consumer does from what the text says, within the bound. | Probe both. |

With no governing reference, the text can settle what is permitted, but nothing settles exactly what a given consumer will do. For behavior, the best available decomposition is idealized. Opacity is the second route to black-box treatment: a governing reference with no affordable decomposition of either warrant.

---

## 3. Representational form (notation)

Form names the notation an [operative part](../../theory/definitions/operative-part.md) is written in. Commonplace keeps three coarse forms:

- **`formal-symbolic`** (shortened to **`symbolic`** where unambiguous): a notation with explicit syntax and composition rules, so a mechanical consumer can apply it part by part. Source code, schemas, route tables, machine code, and gate netlists are formal-symbolic.
- **`natural-language`**: units composed by the conventions of a human language. Notes, policies, skills, and prompts are natural-language. **Prompt** remains a model-input supply role, not a fourth form.
- **`distributed-parametric`** (abbreviated **`parametric`** in tables): numerical parameters whose notation supplies no unit decomposition above arithmetic (as opposed to a learned decision tree's explicit branch predicates or a keyed lookup table's independently addressed entries). Checkpoints, adapters, embedding spaces, and learned controllers are distributed-parametric.

Mixed artifacts are split by operative part.

`natural-language` and `formal-symbolic` are **the localized forms**: a reference assigns each unit a meaning. For natural language the reference is the shared language. For formal-symbolic content it is the notation's semantics.

### What separates a prompt from code

A formal-symbolic notation admits a mechanical consumer whose own rule can be read: the language semantics says how the meaning of the whole follows from the parts. Opacity can then arise only in the artifact, through scale, stripping, or obfuscation. A three-line script has an exact decomposition.

A natural-language notation admits no such consumer. Only a human or a model can apply it. Its behavior under a consumer is therefore either unsettled (no governing reference) or settled by a consumer that is itself opaque (an adopted model package). An exact decomposition is then unavailable whatever the artifact's size. A three-line prompt under an adopted model has no exact decomposition of what an edit will do. It can still have an idealized one, as the following subsections develop.

The chain for a prompt under an adopted model is: the prompt is natural-language; its consumer is the model; the model is an opaque artifact under a runtime whose rule can be read.

### What separates a prompt from weights

Natural-language units are localized at the level of the task: the shared language assigns each unit a task-level meaning. The clause *"preserve personal names"* says what it is about without any analysis, and that meaning does not come from the consumer. A weight has an arithmetic rule and no task-level meaning of its own.

This difference holds even where neither has an exact decomposition. A prompt under an adopted model and the model's checkpoint are both probed for what an edit will do. The prompt still has units an author can point at, read, and revise by intent. The checkpoint has none.

The language's meaning is a different reference from the consumer's rule. With no governing reference it is the conformance standard. Under an adopted implementation it is a coarse prediction of what the package does, and its fidelity must be measured ([English can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md)).

### Form as the decomposition a notation supplies

The two separations have one statement. Each form is the decomposition its notation supplies before any inspection work:

| Form | Supplied by the notation | Limit |
|---|---|---|
| `formal-symbolic` | Exact compositional meaning for each unit, at the level of the notation | Reaching task-level behavior takes composing those meanings, which can exceed the budget |
| `natural-language` | Conventional task-level meaning for each unit | An idealization for any mechanical consumer (below); exact only as the standard when there is no governing reference |
| `distributed-parametric` | Nothing above arithmetic | Any task-level decomposition must be constructed and validated |

A stripped binary keeps the exact meaning of each instruction and nothing above it, which is why it is treated like weights at a low budget.

[Addressability](../../theory/definitions/addressable-theory.md) follows localization: a unit is addressable for revision when a reference assigns it a meaning at the level of the change. Predicting what the revision will do is a separate matter. It needs an exact or an idealized decomposition, and for a prompt under a model only the idealized one is available.

### Localized does not mean exactly decomposable

Localized says each unit has a meaning. It is a property of the notation and does not depend on a question, a budget, or a consumer. An exact decomposition says an answer about what the system does follows from the governing reference within the budget. Two gaps separate them:

- **Reference gap:** the reference that gives the units their meaning is not the reference that governs behavior. A three-line prompt under an adopted model has clauses with clear English meanings, yet has no exact decomposition, because the package and not English settles what happens. It has at best an idealized decomposition when exceptions stay bounded within tolerance, and it is opaque for zero-tolerance questions.
- **Composition gap:** the unit meanings are the governing reference's, but composing them into the answer exceeds the budget. Every statement in a 5M-line codebase has an exact meaning, and a global invariant is still opaque.

A localized artifact has an exact decomposition for a question when neither gap is open: its unit meanings come from the governing reference, and they compose into the answer within the budget. Two other routes need no localization: the whole artifact is an atom, as with a 4-weight model, or a checked proxy discharges the unread remainder.

### Part-by-part reading of natural language is an idealization

A prompt built from parts, or a system built from prompts, can be analysed part by part. The analysis assumes a first-order model: each part does what its language says, and the parts do not interfere. That model is false in detail. It is kept as an idealization in the sense of [domain pricing routes an exception to idealization assessment but does not decide it](../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md): its exceptions are conceded, and it stays refutable through four commitments.

- **Declared use:** the question asked and the tolerance it allows.
- **Named omitted mechanisms:** the consumer departing from the language's meaning, and parts interacting through a shared context ([LLM context is composed without scoping](../../theory/llm-context-is-composed-without-scoping.md)).
- **A bound on their consequences** for the declared use, established by probing.
- **Explanatory dominance:** within the declared use, the part-by-part account carries more of the behavior than the corrections do.

Natural-language content therefore has an **idealized decomposition** (section 2) when a part-by-part analysis fits the budget and the idealization passes this assessment for the question. The same exception can pass for one question and refute for another. Occasional interference between clauses is negligible for a drafting aid. It refutes the guarantee that a model never reveals a secret, because that guarantee quantifies over exactly the excepted cases.

**The regime is a class of consumers.** The idealization holds for models that honor the units' meanings: they follow each part by its meaning and keep interference between parts small. This is not a property of language models as such. A model can be built without it, and such a model is of little use for building larger systems, because nothing built from its prompts could be analysed part by part. Models are trained and chosen for this property, so the bound is selected for, not accidental. The selection is firmer for following a part by its meaning than for keeping parts from interfering (see semantic leakage below). The same selection supplies the pricing evidence: the field names the exceptions (instruction conflict, prompt injection, loss of mid-context instructions) and treats them as defects to measure and fix.

Two conditions keep this from being circular. First, the property is tested per model, independently of the system under analysis, so a failure is not excused by declaring the model not useful. Second, selection acts on common uses. The bound is loosest where selection is weakest: adversarial input, very long contexts, and rare combinations of parts.

**Semantic leakage attacks the non-interference half.** [Semantic leakage](../../sources/semantic-leakage-lms-gonen.ingest.md) is undue influence on a generation from prompt content that should not govern it. It matters here because it breaks the mechanism decomposition depends on, in three ways:

- A part's effect then depends on unrelated parts. A bound measured by probing the part alone does not transfer to the part in its place, so the idealization cannot be discharged part by part.
- It violates no clause, so adding a clause does not repair it ([context contamination operates below an agent's compliance reasoning](../../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md)).
- It grows with the amount of surrounding content, so the bound loosens as the system grows, which is where decomposition is needed most.

Gonen et al. report that instruction tuning increased leakage in the Llama models they compared. Selection for following instructions therefore does not by itself deliver non-interference. The two omitted mechanisms need separate bounds, and the second is the weaker one.

This parallels code. An exact decomposition holds for a conforming implementation, and conformance is a norm fixed by a specification. Here the counterpart is a graded tendency with no specification behind it.

The three forms differ in the warrant their supplied decomposition carries under a consumer. Form gives the default, not the verdict: the question's tolerance and the budget still decide.

| Form | Warrant of the supplied decomposition | What a counterexample shows |
|---|---|---|
| `formal-symbolic` | Exact under a mechanical reference (a specification or an adopted implementation); drops to idealized when fed to an interpreting model. | Under a mechanical reference: a defect in the consumer or the reference. Under an interpreting model: an exception to price or a refutation of the idealization. |
| `natural-language` | Idealized for behavior: exceptions conceded and bounded for a declared use (exact only for what the text permits as a standard). | An exception to price, or a refutation if it is unbounded or dominant for that use. |
| `distributed-parametric` | None supplied. A constructed dictionary must first earn dominance. | Nothing, until a first-order model exists. |

Separate model calls with interfaces enforced by a harness tighten the bound on the second omitted mechanism. A system of prompts and a single prompt built from parts differ in that bound, not in kind.

The KB reserves *near-decomposability* for Simon's dynamic-systems model ([pre-inspection dependency structure predicts accurate local reading](../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)), so this section states its conditions directly and does not borrow the term.

### What form no longer claims

Form does not predict inspection cost for a given question. That follows from the governing reference and from which decompositions work within the budget. Form says only which decomposition comes with the notation.

### Moves between forms

- **[Codification](../../theory/definitions/codification.md)** moves a rule or operation from natural-language into formal-symbolic form. It replaces a judging or opaque consumer with a mechanical one whose rule can be read, which replaces an idealized decomposition with an exact one. That replacement is why codification yields readable rules, scope, and lower inference cost.
- **Adopting a model package** changes the governing reference only. The prompt stays natural-language and gains no exact decomposition, so none of those gains follow. Its decomposition remains idealized.
- **Training** moves content into distributed-parametric form.
- **[Relaxing](../../theory/codification-and-relaxing-navigate-the-bitter-lesson-boundary.md)** replaces a narrower extracted component with a more general one — either across forms (replacing code with a natural-language or learned component) or within the same form.

---

## Boundary cases

The last column answers a class-wide behavioral question at a low budget. An idealized decomposition assumes a model that honors the units' meanings and a question that tolerates bounded exceptions.

| Operative artifact | Form | Governing reference for its consumer | Treatment |
|---|---|---|---|
| Python validator (`commonplace-validate`) | `formal-symbolic` | Specification | Exact decomposition |
| Three-line script | `formal-symbolic` | Specification | Exact decomposition |
| 5M-line coupled codebase | `formal-symbolic` | Specification | Probe (opaque) |
| Stripped binary or flattened netlist | `formal-symbolic` | Specification | Probe (opaque) at this budget; partly recoverable as the budget grows |
| Obfuscated circuit | `formal-symbolic` | Specification | Probe (opaque) |
| Script under a legacy interpreter with no specification | `formal-symbolic` | Adopted implementation | Exact decomposition if the interpreter's rule is affordable to read |
| 4-weight linear model under its runtime | `distributed-parametric` | Specification | Exact decomposition (fits the budget) |
| 70B checkpoint under its runtime | `distributed-parametric` | Specification | Probe (opaque) |
| Ordinary prompt read by whatever model runs | `natural-language` | None | Read what is permitted; idealized decomposition of behavior |
| Three-line prompt under an adopted model package | `natural-language` | Adopted implementation | Idealized decomposition; opaque for a zero-tolerance question |
| System of prompts with harness-enforced interfaces | `natural-language` parts, `formal-symbolic` harness | Parts: adopted implementation or none. Harness: specification | Idealized decomposition with a tighter interference bound |
| Unvalidated YAML read by a model | `formal-symbolic` syntax (mixed if values are prose) | None | Read what is permitted; idealized decomposition or probe for behavior |
| Skill with schema-checked frontmatter and prose steps | Mixed | Frontmatter: specification. Body: none | Frontmatter: exact decomposition. Body: read, then idealized decomposition or probe |
| Workflow engine step waiting on a human approval input | `formal-symbolic` | Specification | Exact decomposition (the human decision is a declared external selection, not an unformalized rule) |
| Exact English instructions carried out without insight (Turing's clerk) | `natural-language` (crosses to `formal-symbolic` only under an explicit formal grammar such as Gherkin) | Specification | Exact decomposition where every step of applying the rule is mechanically checkable |

---

## Decided (locked in 2026-12-09)

- **Vocabulary (operator, 2026-12-09).** Keep the three forms. Add one technical term, recursive decomposition, with its exact and idealized warrants. Define it and opacity inside the form definition. See the vocabulary section above.
- **Keep `representational form` in the four-field record (operator, 2026-12-09).** Keep Field 2 in [axes of artifact analysis](../../theory/axes-of-artifact-analysis.md) and rewrite its justification around the decomposition each notation supplies before inspection work (with localization deciding editing granularity for natural-language and source-level content).
- **Scope of `codification` (operator, 2026-12-09).** Reserve `codification` for moving content into `formal-symbolic` form under a mechanical consumer whose rule can be read. Describe adopting a frozen consumer by the plain phrase *adopting a model package* (changing the governing reference without changing form), removing the *"except adoption-based codification"* caveats from the six downstream notes.
- **Natural-language content under exact rules (operator, 2026-12-09).** Because the governing reference no longer determines form, a workflow step waiting on a human approval input is `formal-symbolic` notation under a `specification` (taking the approval as a declared external selection), while exact English instructions followed without insight by Turing's clerk stay `natural-language` in notation under a `specification` governing reference (crossing into `formal-symbolic` only when restricted to an explicit formal grammar such as Gherkin).
- **Division between `representational-form.md` and theory notes (operator, 2026-12-09).** Keep `representational-form.md` compact: define the three forms, the three governing-reference values, `opaque`, and `exact` versus `idealized decomposition` with its four commitments there, and fold the consumer-class selection and Gonen et al. semantic-leakage argument into [English can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md) rather than adding a separate overlapping note.
