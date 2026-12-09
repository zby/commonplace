# 146 — Define representational form as syntax and derive the decomposition class

**Workshop draft; not in force.** [ADR 124](../../../reference/adr/124-retire-unique-operational-semantics-as-the-form-criterion.md) remains accepted. This draft would supersede it, because it changes the test for form membership. The number is provisional. The draft states Option E from [considered solutions](../considered-solutions.md) as the operator selected and refined it on 2026-12-09. One choice is deferred; it is listed under [Open choices](#open-choices).

**Status:** draft
**Date:** 2026-12-09

## Context

ADR 124 makes symbolic membership depend on whether users hold a consumer to a governing reference. That test gives one label three jobs, and the jobs come apart.

- **An unchanged text changes form.** A team adopts a frozen model and its decoding procedure as the standard for an operation. The English prompt is unchanged, yet it is now recorded as symbolic. Authors still write and revise it by what the English means.
- **Weights become symbolic.** A tensor runtime executes exactly specified arithmetic on a checkpoint. By the same test the checkpoint is symbolic, although nobody can point at a part of it and say what it does.
- **The label predicts nothing about inspection.** A three-line script and a three-line prompt under an adopted model get the same label. A reviewer can answer questions about the first by reading it. For the second the reviewer must measure how far the model follows the text. A stripped binary and its source also share a label, and only one can be read part by part.

The practical question behind a form label is what someone can do with the artifact. It splits in two. *What do I edit?* asks for the units and the kind of change. Every artifact can be edited: a weight can be changed as easily as a word. *Can I edit it in a meaningful way?* asks whether the effect of the change can be predicted. A stripped binary and a checkpoint can be edited at any byte or weight, and for most purposes neither can be edited meaningfully. A single label answered the first question and was read as answering the second.

A third question is separate from both: what the execution is held to, which decides how a failure is diagnosed.

## Decision

Use three terms, one for each question.

**Representational form is the notation an operative part is written in, and notation means syntax only.** It is the symbols used and the grammar that arranges them. No semantics is part of the form, so nothing but rewriting the part changes it. The three named forms are common cases, not an exhaustive classification. They are informal labels with fuzzy boundaries, and the tests below describe typical members:

| Form | Test |
|---|---|
| `formal-symbolic` (`symbolic`) | Discrete symbols arranged under an explicit grammar |
| `natural-language` | Words arranged by the grammar of a human language |
| `distributed-parametric` (`parametric`) | Arrays of numbers in which almost all the content is carried by the magnitudes, whatever their history |

Form answers *what do I edit?*: symbols and grammatical units, words and clauses, or the sizes of numbers. It does not say what the change will do. No form is singled out as editable, so "the localized forms" is no longer a form-level distinction. Nor is there a strict line between the forms: editing a machine instruction and editing a weight are both local changes to a number whose result depends on the rest of the artifact. A boundary case is described by naming its notation, and no conclusion rests on its label. The decomposition class is the precise term.

**The governing reference is the standard that fixes the criterion for a conforming execution.** There are three cases: none, a specification, or an adopted implementation. It decides how a failure is diagnosed. Adopting a model package changes the governing reference and leaves the form and the evidence about the consumer unchanged. Pinning a version is not adoption. "Unique operational semantics" stays retired, as in ADR 124.

Meaning therefore has no home in form. Language users supply the conventional meaning of a unit. An executor supplies behavior. The governing reference, where there is one, settles which executions conform.

**The decomposition class says which kind of decomposition is available to settle a stated question within a budget.** It is stated for an operative part under a consumer, a question (input domain, property, tolerance), a budget, and what the inspector holds. It is assigned in one order:

1. **Exact** if any affordable decomposition settles the question with rules shown to hold throughout the input domain.
2. Otherwise **idealized** if any affordable decomposition answers with exceptions that are bounded within the question's tolerance.
3. Otherwise **opaque**.

The evidence for the particular question decides between exact and idealized. The kind of consumer is the usual cause and not the test. A decomposition that is silent on the question does not count. A claimed source, a decompiler's output and an interpretability dictionary are candidates until they are checked or their discrepancies are bounded. *Opaque* is relative to the case: nothing this inspector holds or can obtain within the budget settles the question. *Not assessed* and *unverified candidate* report the state of a review and are not further classes.

The class answers *can I edit it in a meaningful way?*. What an edit will do is a question like any other: it is answered from a decomposition, exactly, with bounded exceptions, or not at all. The same holds for every prediction about inspection, review evidence and analysis. They are drawn from the class, not from the form. A [recursive decomposition](./recursive-decomposition.md) answers a question from rules for a system's parts, split until each part fits the inspector's budget. This departs from the ordinary sense of the word: a split that does not fit the budget is not a decomposition, so a model is not decomposed by its weights. It has its own definition, because the construct is useful apart from the classes. The definitions of [representational form](./representational-form.md), [governing reference](./governing-reference.md), [recursive decomposition](./recursive-decomposition.md) and [decomposition class](./decomposition-class.md) carry the full statements.

**Codification** stays the name of an operation: rewriting an interpreted decision as formal-symbolic rules for a mechanical consumer. It often moves a question from idealized to exact. It is not a synonym for that move, because a proof can make a question exact with nothing codified.

## Considered alternatives

**Keep ADR 124's test.** It records the change in failure diagnosis on adoption. It lost because it relabels an unchanged prompt and relabels weights, and neither relabelling gives an author or inspector a new unit or rule.

**Define form by the decomposition its notation supplies (Option D).** This kept form as the carrier of inspection predictions and treated opacity as a separate question. It lost on the stripped binary and on code read by a model: the supplied decomposition depends on the consumer and the question, so the label was no longer a fact about the artifact.

**Retire representational form and keep only the class.** This is the cleanest vocabulary. It lost because about 1,100 files use the term, most only to say how a part is written, and because the class does not say what an author edits. A 5M-line codebase and a checkpoint can share the opaque class for a global question, and an author edits functions in one and numbers in the other.

**Add a named form for machine code, or merge it with weights.** A stripped binary resembles a checkpoint more than it resembles source code. Both changes were weighed once form no longer carried predictions. They lost because the resemblance is an inspection fact that the class already records, no strict test separates the candidates, and Commonplace rarely records a binary. The fuzziness is stated instead.

**Let form include the notation's conventional semantics.** This reading held for part of the workshop. It lost because adopting a model changes the semantics that governs a text, so a form that includes semantics can again change with the consumer. With syntax only, the exact semantics of weights under a runtime also stops bearing on their form.

**Let form include the governing semantics, so a prompt under a fixed model is formal-symbolic.** This is ADR 124's result reached by another route. It lost because the label would then mean "reference-governed" and duplicate the governing reference, and `distributed-parametric` would need a carve-out or have no members.

**Name the third class none.** *Opaque* won. It is an adjective like *exact* and *idealized*, it does not read as an unset field in a record, and existing notes already use it in this sense. It names a class for a stated case, not a separate question about an artifact.

**Name the classes strict and fuzzy, or reader and mechanism.** Exact and idealized won. *Idealized* names the warrant such a decomposition needs, and reader versus mechanism wrongly made the consumer the test.

The deciding force was the split between what is edited and whether the edit is meaningful. Form is kept because the first question has a simple answer that depends only on the artifact. The class is added because the second does not. A second force was that each term should change under exactly one kind of event: rewriting the part changes form, adoption changes the governing reference, and new evidence or a new question changes the class. An unchanged Python file tests all three. A model reading it does not make it natural language. Adopting that model does not make its reading exact. A checked analysis can answer a question that neither reader could.

### Open choices

One choice is deferred (operator, 2026-12-09):

- **Analysis records do not add a class field yet.** The method has no default question and budget. Without them two analysts can correctly give different classes to one artifact and appear to disagree. Upgrading the analysis method is left for later and does not block adoption.

One choice is decided (operator, 2026-12-09):

- **`AGENTS.md` keeps *representational form* and adds two rows.** One row registers *decomposition class* with its three class names, exact, idealized and opaque. Bare "exact" and "idealized" stay ordinary English unless said of a decomposition or a class. The other row registers *recursive decomposition* and *atom*. Representational form stays registered because it is the easier term to use. *Governing reference* is not registered at first; it is reached through links from the other two definitions. The vocabulary collision ledger has no entry for any of the three words (checked 2026-12-09).

## Consequences

**Operativity path.** Authors and reviewers reach representational form, decomposition class and recursive decomposition through the `AGENTS.md` vocabulary table, and governing reference through links from those two definitions. They apply them by judgment when they classify an artifact or draw a prediction. Analysts reach them through the [analysis record instructions](../../../agentic-system-analyses/instructions/agentic-analysis-records.md), which keep the form field. The definitions are binding vocabulary; no validator infers a form, a governing reference or a class. The form values read by the systems matrix code and the memory-profile schema keep their names.

**Easier.** An editor can say what changed. Extracting a rule into a validator changes form. Adopting a package changes how a failure is diagnosed. Obtaining a checked analysis changes the class. A reviewer asked for evidence can be told which class applies, and so whether to read, to rely on a measured bound, or to gather evidence about the whole.

**Harder.** A class cannot be stated without its case. Shorthand such as "a prompt is idealized" needs a declared default question and budget. Notes that draw a conclusion from a form label must be restated by class, and that changes their content, not only their wording. Addressability keeps its adopted meaning, having a unit to point at and revise, and the form supplies that unit. The addressable theory definition still changes with this decision, because it relies on "localized" and calls a prompt under an adopted package symbolic.

**Riskier.** Some retained labels mean something different. ADR 124 licenses recording a prompt under an adopted package as symbolic, and this decision records it as `natural-language`. Records written under ADR 124 keep their wording. Where records from the two rules are compared, each must name the rule it was written under.

**Deferred.** The class definition repeats its classification in a class table, a form-by-consumer table and a stripped-binary table. Trimming it to the selection rule, the evidence threshold and one worked reversal, with the examples moved to supporting notes, is left to adoption. Two sources would test the wording independently: translation validation for what ties a source to a binary, and statecharts for when a diagram is a formal notation.

**Scope.** This is a rule for current Commonplace descriptions. It does not reclassify frozen historical evidence, and it does not say when a team should adopt a governing reference. The class has been worked through on the boundary cases in [the supporting material](./opacity-and-budget-material.md) and reviewed twice by a model; it has not been applied to a retained analysis set. Form alone establishes neither affordable inspection nor adequacy for a task. The exact class assumes a mechanism with no bugs and no hardware faults, and uses that must price such faults fall outside it.
