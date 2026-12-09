---
description: "Definition — representational form classifies an operative part's notation by the decomposition it supplies; governing reference and opacity separately decide operational treatment."
type: types/definition.md
brief: representational-form.brief.md
tags: [learning-theory, artifact-analysis]
---

# Representational form

Representational form names the notation an [operative part](../../theory/definitions/operative-part.md) is written in, classified by the decomposition that notation supplies before any inspection work. Commonplace uses three coarse forms: **formal-symbolic** (shortened to **symbolic** where unambiguous), **natural-language**, and **distributed-parametric** (abbreviated **parametric** in tables). Mixed artifacts are split by operative part when parts carry different review evidence, invalidation needs, or rollback paths.

Form answers what decomposition comes with the notation, not how an evaluator must treat the system in use. Two separate questions decide that operational treatment under a consumer:

1. **Governing reference:** is the consumer held to a reference that settles what it does with the artifact?
2. **Opacity:** does a **recursive decomposition** answer question Q within budget B at the warrant Q requires?

Form gives the default decomposition warrant — exact for `formal-symbolic`, idealized for `natural-language`, none for `distributed-parametric` — while the governing reference, the question's tolerance, and the inspector's budget decide the verdict.

## The three forms

Each form is defined by what its notation supplies before any analysis, decompilation, or probing:

- **`formal-symbolic`** (*`symbolic`* for short): a notation with explicit syntax and composition rules that a mechanical consumer can apply part by part. Source code, schemas, route tables, machine code, and gate netlists are formal-symbolic.
- **`natural-language`**: units composed by the conventions of a human language. Notes, policies, skills, and prompts are natural-language.
- **`distributed-parametric`** (*`parametric`* in tables): numerical parameters whose notation supplies no unit decomposition above arithmetic — checkpoints, adapters, embedding spaces, and learned controllers. By contrast, a learned decision tree exposes explicit `formal-symbolic` branch predicates, and a keyed lookup table exposes independently addressed entries.

| Form | Decomposition supplied by the notation | Limit |
|---|---|---|
| `formal-symbolic` | Exact compositional meaning for each unit, at the level of the notation | Reaching task-level behavior takes composing those meanings, which can exceed the budget |
| `natural-language` | Conventional task-level meaning for each unit | An idealization for any mechanical consumer; exact only as the standard when no mechanical reference governs |
| `distributed-parametric` | Nothing above arithmetic | Any task-level decomposition must be constructed and validated |

`formal-symbolic` and `natural-language` are **the localized forms**: a reference assigns each unit a meaning (the notation's semantics for `formal-symbolic`, the shared language for `natural-language`). [Addressability](../../theory/definitions/addressable-theory.md) follows localization: a unit is addressable for revision when a reference assigns it a meaning at the grain of the intended change. Predicting what that revision will do is a separate question that requires a decomposition.

Localization and consumer rules explain both boundaries around prompts:

- **What separates a prompt from weights.** Natural-language units are localized at the task level: the clause *"preserve personal names"* states its topic directly, and that meaning comes from the shared language rather than the consumer. A weight has an arithmetic rule and no task-level meaning of its own. Even when a prompt under an adopted model and the model's checkpoint both require probing to check an edit, the prompt still exposes units an author can point at, read, and revise by intent; the checkpoint exposes none.
- **What separates a prompt from code.** A `formal-symbolic` notation admits a mechanical consumer whose own rule can be read: the language semantics states how whole-program meaning follows from its parts. Opacity can then arise only inside the artifact — through scale, stripping intermediate abstractions, or obfuscation — so a three-line script admits an exact decomposition, while a stripped binary keeps exact instruction meanings and nothing above them. A `natural-language` notation admits only a human or a model consumer. Under a model, its behavior is either unsettled (no governing reference) or settled by an opaque model package, so no exact behavioral decomposition exists whatever the prompt's size.

## Governing reference

The governing reference belongs to the relation between an artifact and a consumer for an operation. It settles what counts as a conforming execution, without changing the artifact's representational form:

1. **No governing reference (interpreted):** no mechanical reference fixes permitted outputs. A human or model reinterprets the artifact on each consumption. An unsettled boundary is underspecification; violating a settled clause is interpreter noncompliance.
2. **A specification:** users hold consumers to an articulated language standard, schema, or formal semantics — such as the C11 standard, JSON Schema, an instruction-set specification, or Python's language reference. A compiler or runtime that departs from the specification is buggy ([implementations do not establish shared semantics](../../theory/implementations-do-not-establish-shared-semantics.md)).
3. **An adopted implementation:** users adopt a frozen consumer package as the conformance reference for an operation, such as a legacy interpreter with no written specification, or an LLM checkpoint paired with its decoding procedure and runtime settings.

In the second and third cases the consumer is **reference-governed**: a mechanical reference settles what conforms — including any declared variation, external selection, or excluded guarantee — without reader judgment. Pinning a model version is a precondition for adopting an implementation, not the same act: a pinned model whose outputs repeat remains interpreted until users adopt the package as the conformance standard.

The governing reference settles failure diagnosis, which opacity cannot ([prompting changes failure diagnosis with the semantic reference](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md)):

- With **no governing reference**, an unwanted output from a prompt is diagnosed against the English requirement as underspecification or interpreter noncompliance.
- Under **an adopted implementation**, execution conforms to the package (including declared sampling variation). Missing the caller's goal is inadequacy of the prompt–package program to the requirement, while the author's English reading acts as a coarse behavioral prediction tested against the package.

Because the governing reference attaches to the artifact–consumer relation and does not determine form, one stored object can sit under different references without changing form. Model weights executed by a tensor runtime sit under the runtime's arithmetic specification while remaining `distributed-parametric`, and adopting a model package changes conformance governance while leaving the prompt `natural-language`.

## Recursive decomposition and opacity

A **recursive decomposition** (*decomposition* for short) answers a question about a system without running it on every case. It splits the system into parts, assigns each part a local rule, and composes those rules into an answer — either about behavior across a class of inputs or about what a lasting edit will do, two distinct questions that require separate warrants. Reading source structure, decompiling, applying an interpretability dictionary, and reading a prompt clause by clause are ways to obtain one.

The recursion runs down to **atoms**: parts small enough that their rule as a whole fits the budget without further splitting. A 3-gate circuit or a 4-weight linear model is an atom — the one-level base case where no intermediate parts exist and none are needed. At every level of a deeper tree, the same condition holds: the local rules held in view at that level, together with their composition, fit the budget. Under a per-step working-set limit — or under a total-effort budget when untouched parts' rules are already established — the budget binds per level rather than on total system size: the inspector descends only the branches the question touches and uses untouched parts by their rules alone. Where untouched summaries must be verified from scratch, that verification still counts toward total effort unless reused across questions ([pre-inspection dependency structure predicts accurate local reading](../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)). Better tools or domain expertise enlarge what fits as an atom.

**Decomposition is not execution.** Execution runs the system on a single input (such as one forward pass). For any reference-governed system execution is exact and cheap, answers for that input only, and becomes black-box probing when repeated across inputs. Two neighboring cases fit inside recursive decomposition without dividing the whole artifact into modules:

- **Independent single-part read:** reading one addressed unit whose answer does not depend on the unread remainder, such as one entry in a large route table, is a decomposition in which one part suffices.
- **Checked proxy:** checking a proxy tied to the artifact — a proof certificate, a type or schema invariant, or a proved sound abstraction — relocates the recursive decomposition onto the proxy ([an inspector reading less than an artifact needs non-reading warrant for the rest](../../theory/an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md)).

Every digital artifact has exact local rules at the elementary level (gates, instructions, multiplications). Where no intermediate parts, independent-unit lookup, or checked proxy exist, the elementary level is the only level, and it suffices only when the entire artifact is small enough to be an atom.

An accessible artifact, together with its governing reference, is **opaque** for question Q and budget B when no available recursive decomposition (of the artifact or of a checked proxy tied to it), of the warrant Q requires, answers Q within B. Unlike a closed **black box** whose internals are inaccessible (such as a hosted vendor API), an opaque artifact is open to view yet leaves a bounded inspector no affordable answer from its description — forcing evaluation back onto black-box behavioral probing ([symbolic specification does not guarantee affordable inspection](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md)).

### What the budget counts

An inspection budget is not a single scalar. A decomposition can incur different kinds of cost, and any of them can bind — for example:

| Example cost | What it pays for | Typical unit |
|---|---|---|
| Obtaining | Finding the parts and their rules: reading layout, decompiling, training a dictionary | Search effort, tooling, compute |
| Holding | Keeping in view the rules needed at one level | Working memory, context window |
| Composing | Getting from the local rules to the answer | Steps, depth, time |
| Bounding exceptions | For an idealized decomposition, probing to establish the bound and bearing remaining exceptions | Samples, error consequences |
| Checking | Letting a second inspector confirm each step | Step size a checker must redo |

Two kinds of limit apply together: per-step limits (such as holding and checking; [feasibility is the heaviest fork's net load](../../theory/feasibility-is-the-heaviest-forks-net-load.md)) and total limits across all steps (such as obtaining, composing, and bounding exceptions). A decomposition fits the budget only when it meets both. Some costs are prepaid. A reader who knows a notation gets its unit boundaries and local unit rules without discovery work. A constructed weight dictionary must be paid for in full.

One cost is not prepaid by a notation: finding the parts a question touches. Take a configuration file with 2,000 settings and the question "does anything override `timeout`?". If overrides may appear anywhere, the reader scans the whole file to answer no. If every override sits under its setting, one look answers it. The notation and the content are the same, and only the layout differs ([Larkin and Simon 1987](../../sources/larkin-simon-why-a-diagram.ingest.md) model the same difference for a list and a diagram).

Common causes of opacity are binding costs rather than classes of artifact:

- **Scale** makes holding and composing exceed the budget.
- **Missing intermediate parts** make obtaining bind, because intermediate rules must be recovered or constructed.
- **Deliberate obfuscation** raises obtaining cost by design.
- **A zero-tolerance question** makes exception cost unbounded, ruling out idealized decompositions.

At a low budget, a stripped binary, a 70B checkpoint, and a 5M-line tightly coupled codebase all fail source-structure reading and are probed as black boxes. They diverge only in which decomposition might succeed at a higher budget: a stripped binary was compiled from compact source that decompilation may recover, whereas trained weights were fitted directly at the parameter level with no compact higher-level decomposition guaranteed.

[Elmoznino et al.'s complexity-based compositionality](../../sources/complexity-based-theory-of-compositionality.ingest.md) illustrates what formalizing a single cost looks like: charging only total description length (composing function plus error-correction bits) already shows why a zero-error lookup table scales poorly, why parts + exceptions mirror idealized rules, and why recovering intrinsic parts is intractable. Practical inspection differs by admitting whichever cost binds (not description length alone), enforcing per-step limits alongside total limits, and judging exceptions against the question's tolerance rather than their average.

## Exact and idealized warrants

A recursive decomposition carries one of two warrants:

- **Exact decomposition:** every part rule and composition rule is the governing reference's own, or a coarser rule checked to cover it (such as a proved sound abstraction). The check can be prepaid, as with a soundness proof done once. A counterexample shows a defect in the consumer, the reference, or the covering check. Modular code under its language semantics is the standard case.
- **Idealized decomposition:** at least one atom rule (*the part does what its description says*) or composition rule (*the parts do not interfere*) comes from a first-order model of the governing reference rather than the reference itself. Exceptions are conceded and bounded. The decomposition is warranted when it fits the budget and passes idealization assessment for Q: a declared use, named omitted mechanisms, an empirically probed consequence bound, and explanatory dominance ([domain pricing routes an exception to idealization assessment but does not decide it](../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md)). A counterexample is an exception to price, or a refutation when unbounded or dominant for the declared use.

| Atom | Its rule as a whole | Warrant |
|---|---|---|
| 3-gate circuit | Truth table read off the gates | Exact |
| Library function | Stated contract | Exact if verified against the reference; idealized if taken from prose docs |
| Model call with a short prompt | Conventional meaning of the prompt | Idealized, with its exception bound established by probing |

**Coarsening is not idealizing.** An exact decomposition can fit the budget and still return **no answer** to Q. This happens when its coarser sound rules merge two cases that Q must separate. An interval analysis that gives `[1, 3]` proves `x > 0`. It is silent on whether `x = 2` is reachable ([Cousot and Cousot 1977](../../sources/cousot-abstract-interpretation-1977.ingest.md)).

The two kinds of loss differ:

- A proved sound abstraction *coarsens*. It loses answers and never gives a false one. Widening in a solver is the same trade: it gives up precision to make composing fit the budget.
- An idealized decomposition *answers and concedes bounded exceptions*. An unproved heuristic abstraction of a codebase is of this kind.

A zero-tolerance question, such as a security guarantee, therefore rejects an idealized decomposition and accepts a coarser proved-sound one. A silent decomposition does not by itself make the system opaque for Q. The system is opaque only when no other available decomposition answers Q within the budget.

The warrant also changes what probing does. An exact decomposition needs no probing for the answer it gives. An idealized decomposition probes part by part to bound the exceptions, then composes across the parts. Opacity leaves only probing of the whole.

### Two rule sets and the two gaps from localization

Every reference-governed system has exact elementary rules; what varies is whether higher-level rules exist and how they tie to the governing reference:

| System | Elementary rules | Higher-level rules |
|---|---|---|
| Source code under a specification | Exact; too numerous to compose at scale | Language semantics: exact by compiler/runtime conformance, affordable when modular |
| Prompt under an adopted model | Exact; too numerous to compose | Natural-language meanings: empirically tied, idealized, affordable |
| Stripped binary | Exact; too numerous to compose at scale | Recovered functions/routines growing with budget: exact where verified against the binary, idealized where lifted heuristically |
| Checkpoint with no prompt in question | Exact; too numerous to compose | None supplied |

Localization alone therefore does not yield an exact decomposition. Two gaps separate a localized notation from an exact answer:

- **Reference gap:** the reference assigning unit meanings is not the reference governing behavior. Under an adopted model package, a three-line prompt has clear English clause meanings while the package's weights govern execution: exact rules exceed the budget across an input class, and English supplies an affordable idealized decomposition — non-opaque for tolerant questions, opaque for zero-tolerance ones.
- **Composition gap:** unit meanings come from the governing reference itself, as in a 5M-line codebase, yet composing them for a global invariant exceeds the budget.

A localized artifact admits an exact decomposition through its notation only when neither gap opens; otherwise exact answers require an atom-sized system or a checked proxy. Under a consumer, the three forms carry distinct default warrants:

| Form | Warrant of the notation-supplied decomposition | What a counterexample shows |
|---|---|---|
| `formal-symbolic` | Exact under a mechanical reference (specification or adopted implementation); drops to idealized when read by an interpreting model | Under a mechanical reference: a defect in consumer, reference, or covering check. Under an interpreting model: an exception to price or refutation of the idealization |
| `natural-language` | Idealized for behavior (exact only for what the text permits, when no reference governs) | An exception to price, or a refutation if unbounded or dominant for the declared use |
| `distributed-parametric` | None supplied; a constructed dictionary must pass interventional replacement and earn dominance | Nothing, until a first-order model exists |

### Part-by-part reading of natural language and constructed weight dictionaries

Analysing a multi-part prompt or a multi-prompt workflow part by part relies on a first-order idealization: each part does what its language says, and the parts do not interfere. The idealization holds only for a **selected class of consumers**. These are models trained and chosen to follow instructions by their conventional meanings and to keep interference between parts small. Two conditions keep this from being circular. The property is tested per model, independently of the system under analysis. The bound is loosest where selection is weakest: adversarial inputs, long contexts, and rare combinations.

Even on selected models, the two omitted mechanisms need separate bounds. One is the consumer departing from a part's meaning. The other is interference between parts in an unscoped context ([LLM context is composed without scoping](../../theory/llm-context-is-composed-without-scoping.md)).

[Semantic leakage](../../sources/semantic-leakage-lms-gonen.ingest.md) is undue influence from surrounding prompt content. Gonen et al. report that it increased after instruction tuning in the Llama models they compared. It attacks non-interference in three ways:

- A bound measured by probing a part alone does not transfer to the part in its context.
- Adding a clause does not repair it, because no clause was violated ([context contamination operates below an agent's compliance reasoning](../../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md)).
- It grows with the surrounding context, which is where decomposition is needed most.

Separate model calls with narrow interfaces enforced by a harness tighten the interference bound. The decomposition stays idealized.

For `distributed-parametric` weights, an idealized decomposition must be constructed, for example as a sparse-autoencoder or causal-abstraction dictionary. Showing that a probe can decode a variable from an internal state does not validate it. Validation requires **interventional replacement** on a stated input set: substituting the internal state produces the predicted change in output ([Geiger et al. 2021](../../sources/geiger-causal-abstractions-of-neural-networks.ingest.md)). A successful replacement for one variable still leaves two things open. It does not show that several variables compose. It does not show that a lasting parameter edit is safe ([locating an intervention point does not establish safe repair](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md)).

### Two routes to black-box treatment

| Governing reference \ Best warrant fitting Q, B | **Exact decomposition** | **Idealized decomposition** | **Opaque for Q, B** |
|---|---|---|---|
| **Reference-governed** *(specification or adopted implementation)* | Answer from the artifact, reference, or checked proxy | Probe parts to bound exceptions, then compose across parts | Probe the whole: a reference exists, but no affordable decomposition answers Q |
| **No governing reference** *(interpreted)* | Read what the text permits | Predict consumer behavior from text meanings within the probed bound | Probe both permission edge cases and behavior |

With no governing reference, text can settle what is permitted while consumer behavior reaches at best idealized warrant. Opacity is the second route to black-box treatment: a governing reference exists, yet no decomposition of the required warrant answers Q within B.

## Moves and boundary cases

### Moves between forms

- **[Codification](../../theory/definitions/codification.md)** moves a rule or operation from `natural-language` into `formal-symbolic` form under a mechanical consumer whose rule can be read, replacing an idealized decomposition with an exact one — yielding readable rules, scope, and lower inference cost.
- **Adopting a model package** changes the governing reference without changing form: the prompt remains `natural-language` and gains conformance governance without an exact decomposition.
- **Training** moves content into `distributed-parametric` form.
- **[Relaxing](../../theory/codification-and-relaxing-navigate-the-bitter-lesson-boundary.md)** replaces a narrower extracted component with a more general one, either across forms or within the same form.

### Boundary cases

For a class-wide behavioral question at a modest budget (assuming a selected model and bounded-exception tolerance where idealized):

| Operative artifact | Form | Governing reference | Treatment |
|---|---|---|---|
| Python validator (`commonplace-validate`) | `formal-symbolic` | Specification | Exact decomposition |
| Three-line script | `formal-symbolic` | Specification | Exact decomposition |
| 5M-line coupled codebase | `formal-symbolic` | Specification | Probe (opaque; or coarser proved-sound static check if one answers Q) |
| Stripped binary or flattened netlist | `formal-symbolic` | Specification | Probe (opaque at low budget; partly recoverable as budget grows) |
| Obfuscated circuit | `formal-symbolic` | Specification | Probe (opaque) |
| Script under a legacy interpreter with no specification | `formal-symbolic` | Adopted implementation | Exact decomposition if the interpreter's rule is affordable to read |
| 4-weight linear model under its runtime | `distributed-parametric` | Specification | Exact decomposition (atom fits budget) |
| 70B checkpoint under its runtime | `distributed-parametric` | Specification | Probe (opaque) |
| Ordinary prompt read by whatever model runs | `natural-language` | None | Read what is permitted; idealized decomposition of behavior |
| Three-line prompt under an adopted model package | `natural-language` | Adopted implementation | Idealized decomposition; opaque for a zero-tolerance question |
| System of prompts with harness-enforced interfaces | `natural-language` parts, `formal-symbolic` harness | Parts: adopted implementation or none; Harness: specification | Idealized decomposition with a tighter interference bound |
| Unvalidated YAML read by a model | `formal-symbolic` syntax (mixed if values are prose) | None | Read what is permitted; idealized decomposition or probe for behavior |
| Skill with schema-checked frontmatter and prose steps | Mixed | Frontmatter: specification; Body: none | Frontmatter: exact decomposition; Body: read, then idealized decomposition or probe |
| Workflow engine step waiting on a human approval input | `formal-symbolic` | Specification | Exact decomposition (human decision is a declared external selection) |
| Exact English instructions carried out without insight (Turing's clerk) | `natural-language` (`formal-symbolic` only under an explicit formal grammar such as Gherkin) | Specification | Exact decomposition where every step of applying the rule is mechanically checkable |

## Exclusions

- **Not [storage substrate](../../theory/definitions/storage-substrate.md).** Markdown in a repository can be `natural-language`, `formal-symbolic`, or mixed by operative part; a vector store can expose `natural-language` records while its retrieval ranking depends on `distributed-parametric` embeddings.
- **Not [behavioral authority](../../theory/definitions/behavioral-authority.md) or governing reference.** Form names the decomposition a notation supplies; authority records consumer, channel, and force; the governing reference records what settles conformance on that path.
- **Not consumption path.** **Prompt** names a model-input supply role rather than a fourth form: a stored note or policy is not a prompt merely by being retrievable later, and an assembled prompt can mix `natural-language` and `formal-symbolic` operative parts. Name the specific artifact when the category adds nothing; use **prompt** when model-input supply is the point; use **natural-language** when representational form matters; keep **prose** for editorial surface, quotations, and named review machinery.
- **Not deployment scope.** *Localized* means a reference assigns separately identifiable units meaning, not that content is deployment-specific; deployment-specific facts can be retained in any form, including weights.

## Misuse Cases

- Calling learned weights `formal-symbolic` because a tensor runtime executes specification-governed float arithmetic. The checkpoint's notation still supplies no unit decomposition above arithmetic.
- Calling learned weights *"opaque"* as if opacity were their representational form. Their form is `distributed-parametric`; opacity is their question- and budget-relative inspection verdict.
- Calling a prompt `formal-symbolic` or *codified* because outputs repeat under a pinned model or because a frozen model package was adopted as the conformance reference. Pinning is not adoption, and adoption changes the governing reference while leaving the prompt `natural-language`.
- Treating an unwanted output under an adopted model package as a defect in the reference rather than inadequacy of the prompt–package program to the requirement.
- Calling free-text policy strings `formal-symbolic` or *codified* because they sit inside JSON or YAML. Schema validation codifies the envelope predicates it checks while leaving free-text rule strings `natural-language`.
- Calling `natural-language` fragments, bullets, or field values *"prose"* when classifying form; the boundary is linguistic convention versus mechanical syntax, not continuous prose style.
- Treating passive probe decodability as a validated decomposition of `distributed-parametric` weights, when validation requires interventional replacement on a stated input set and still does not certify lasting weight edits.

---

Relevant Notes:

- [operative part](../../theory/definitions/operative-part.md) — defined-in: the unit for splitting mixed artifacts when parts carry different review evidence, invalidation needs, or rollback paths
- [codification](../../theory/definitions/codification.md) — defined-in: moving an operation from natural-language into formal-symbolic form under a mechanical consumer whose rule can be read
- [constraining](../../theory/definitions/constraining.md) — defined-in: narrowing permitted interpretations or behaviors across interpreted and reference-governed regimes
- [storage substrate](../../theory/definitions/storage-substrate.md) — contrasts: where retained state persists, separate from the decomposition its notation supplies
- [behavioral authority](../../theory/definitions/behavioral-authority.md) — contrasts: consumer, channel, and force on a consumption path, separate from notation form
- [addressable theory](../../theory/definitions/addressable-theory.md) — extends: localization supplies units addressable for revision, while decomposition separately answers what a revision will do
- [symbolic specification does not guarantee affordable inspection](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: develops the opacity mechanisms, obfuscation bounds, and behavioral-probing warrants
- [english can approximate a model-defined prompt language](../../theory/english-can-approximate-a-model-defined-prompt-language.md) — extends: develops coarse English reading of prompts under an adopted model package
- [codification and relaxing navigate the bitter-lesson boundary](../../theory/codification-and-relaxing-navigate-the-bitter-lesson-boundary.md) — extends: when to relax a narrower extracted component
