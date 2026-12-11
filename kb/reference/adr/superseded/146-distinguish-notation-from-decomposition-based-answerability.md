---
description: "Classify an operative part by notation, use the governing reference for conformance, and report what an inspector can derive using decomposition-based answerability."
type: reference/types/adr.md
status: superseded
tags: []
---

# 146 — Distinguish notation from decomposition-based answerability

**Status:** superseded
**Date:** 2026-12-09

## Context

ADR 124 assigned form on a consumption path. It first asks whether the path gives the artifact localized units, and then whether users hold the consumer to a governing reference. Two results of that test recur as problems.

- **An unchanged text changes form.** A team adopts a frozen model and its decoding procedure as the standard for an operation. The English prompt is unchanged, yet it is now recorded as symbolic. Authors still write and revise it by what the English means.
- **Weights become symbolic on the runtime path.** A tensor runtime executes exactly specified arithmetic on a checkpoint, so on that path the weights are recorded as symbolic data.

ADR 124 itself says that affordable inspection is a separate question from membership. Readers still infer it from the label, because the label is all they have. A three-line script and a three-line prompt under an adopted model get the same label. For most behavioral questions a reviewer answers the first by reading it and must measure the second.

The practical question behind a form label is what someone can do with the artifact, and it splits in two. *What do I edit?* asks for the units and the kind of change. Every artifact can be edited directly: a weight can be changed as easily as a word. *Can I edit it in a meaningful way?* asks whether the effect of the change can be predicted. One label was answering the first question and being read as an answer to the second. A third question is separate from both: what the execution is held to, which decides how a failure is diagnosed.

## Decision

Use one term for each question. The four linked definitions carry the tests; this section states the roles.

- **[Representational form](../../../theory/definitions/representational-form.md) is an informal label for how an operative part is written.** It names the notation, meaning syntax only, and so answers *what do I edit?*. The three labels `formal-symbolic`, `natural-language` and `distributed-parametric` are kept. They have fuzzy boundaries and are not exhaustive, and no conclusion rests on the label of a boundary case. At a fixed layer, changing the consumer does not change the notation. Distinguish serialized text from the array it encodes; when a vector's layout does not distinguish opcodes, pixels or weights, report the layout.
- **The [governing reference](../../../theory/definitions/governing-reference.md) is the mechanical standard that fixes what counts as a conforming execution of one operation by one consumer.** There may be none, a specification, or an adopted implementation. The standard may admit several outcomes or specify a distribution. One observed outcome cannot establish that a sampler implements that distribution. An execution can conform and still fail the requirement it was meant to meet. Adopting a model package changes the governing reference for that operation. It does not change the form, it does not establish a semantics for English in general, and it adds no evidence about how the package behaves. Pinning a version is not adoption. The phrase "unique operational semantics" stays retired as a Commonplace criterion, as in ADR 124.
- **[Decomposition-based answerability](../../../theory/definitions/decomposition-based-answerability.md) is the precise term.** For an artifact under a given consumer, ask what the inspector can derive within budget from the parts and composition rules of a [recursive decomposition](../../../theory/definitions/recursive-decomposition.md). An exact answer takes precedence; failing that, an idealized answer must meet the question's tolerance. If neither kind of answer is available, the case is opaque. If a bounded answer is established but a specific affordable exact route remains unchecked, report the bounded answer and the outstanding check, not a final verdict. The rules support the prediction; the verdict reports what kind of answer they support. Opaque does not mean unanswerable by other means, such as observing a counterexample.
- **Recursive decomposition has its own definition.** It describes a system by parts, local rules and their composition. A certificate may establish a rule whose entire domain is one input. An observed input–output pair reports what happened, not what must happen on that input. Decomposition-based answerability, not the existence of the decomposition, depends on what the inspector can answer within budget.

Authors use form to describe an artifact and the verdict to draw a conclusion about inspecting or editing it.

**Codification** names an operation: rewriting an interpreted decision as formal-symbolic rules for a mechanical consumer. Adopting a model package is not codification. Codification often moves a question from idealized to exact, and a proof can do the same with nothing codified.

**Vocabulary and records.** `AGENTS.md` keeps *representational form* and adds two rows: *decomposition-based answerability (exact, idealized, opaque)* and *recursive decomposition, atom*. Bare "exact" and "idealized" stay ordinary English unless said of a decomposition or an inspection verdict. *Governing reference* is not registered at first and is reached through links. Analysis records keep the form field and add no verdict field.

## Considered alternatives

**Keep ADR 124's test.** It records the change in failure diagnosis on adoption. It lost because it relabels an unchanged prompt and relabels weights, and neither relabelling gives an author or inspector a new unit or rule.

**Classify by task-level notation and drop the governing reference (Option A).** It lost because nothing then records whether an English requirement or a pinned package governs conformance, and failure diagnosis depends on that.

**Split symbolic into compositional and flat (Option B).** This keeps ADR 124's test and adds a form for reference-bound artifacts with no exposed intermediate parts. It lost because an unchanged prompt still changes form on adoption, and because a binary with partial symbols or a tangled large program sits on a sliding scale that a categorical split cuts arbitrarily.

**Replace form with two operational axes, execution and inspection (Option C).** It lost because it has no middle case for an answer with bounded exceptions, and because it does not say what an author edits: a large codebase and a checkpoint can land in one cell.

**Define form by the decomposition its notation supplies (Option D).** This kept form as the carrier of inspection conclusions. It lost on the stripped binary and on code read by a model: which rules settle a question depends on the consumer, the inspector's evidence and the cost of using them, so the label was no longer a fact about the artifact.

**Redefine each form by its usual inspection verdict.** It lost on an artificial language written for models, whose formal grammar settles syntax but does not establish how the model executes its instructions. The name `formal-symbolic` would then not fit.

**Retire representational form and keep only the verdict.** It lost because the term is used in about 1,100 files, and because the verdict does not say what an author edits.

**Let form include meaning.** Two versions were tried. Including the notation's conventional meaning names the units an author writes by, but syntax alone already identifies those units, and meaning then needs a second home anyway. Including the governing semantics makes a prompt under a fixed model formal-symbolic again; the label would then duplicate the governing reference, and `distributed-parametric` would have no members.

**Add a named form for machine code, or merge it with weights.** A stripped binary resembles a checkpoint more than it resembles source code. That resemblance is a fact about decomposition, which the verdict records. No strict test separates the candidates, so the fuzziness of the labels is stated instead.

**Define decomposition by what answers a question within budget.** This would make the same structure count or not count as the question changed. The network's primitive operations and wiring describe its computation exactly; whether an inspector can use them to settle a behavioral question belongs to the verdict.

**Other names.** *Decomposition class* suggests a grade of the decomposition itself. *Decomposition-based answerability* names what is assessed and distinguishes deriving an answer from observing it. *None* for the third verdict lost to *opaque*, which is an adjective like the other two and does not read as an unset field. *Strict* and *fuzzy*, and *reader* and *mechanism*, lost to *exact* and *idealized*.

The deciding force was the split between what is edited and whether the edit is meaningful. The first question has a simple answer that needs only the artifact, so form is kept for it. The second depends on the consumer, the question, the budget and the evidence, so it needs its own term. An unchanged Python file shows the three terms apart, with the question held fixed. Having a model read it does not change its form. Adopting that model as the standard changes how a failure is diagnosed and adds no evidence. Obtaining a checked analysis can make an exact answer available within budget.

One choice is deferred: adding a verdict field to analysis records. The method has no default question and budget, and without them two analysts can correctly give different verdicts to one artifact and appear to disagree.

## Consequences

**Operativity path.** Authors and reviewers reach representational form, decomposition-based answerability and recursive decomposition through the `AGENTS.md` vocabulary table, and governing reference through links from those definitions. They apply the terms by judgment; no validator infers any of them. Analysts reach form through the [analysis record instructions](../../../agentic-system-analyses/instructions/agentic-analysis-records.md). The instructions classify by notation at a named layer. The definition of codification requires rewriting the rule for mechanical execution. The systems matrix code and the memory-profile schema accept three form values and keep them. Where a record requires one of the three labels, name the layer and actual layout in the text. A required nearest label is a recording convention, not evidence that an ambiguous byte vector encodes instructions or weights.

**Easier.** An editor can say what changed. Rewriting a rule as a validator changes form. Adopting a package changes how a failure is diagnosed. Obtaining a checked analysis can change which questions have exact answers within budget. A reviewer can be told the verdict for the case, and so whether to read, to rely on a measured bound, or to gather evidence about the whole.

**Harder.** A verdict cannot be stated without its case. Shorthand such as "a prompt is idealized" needs a declared default. Notes that draw a conclusion from a form label must instead state what the inspector can establish, and that changes their content. The addressable theory definition changes, because it relies on "localized" and calls a prompt under an adopted package symbolic. "Decomposition" is used in a sense narrower than the ordinary one, and readers must be told.

**Riskier.** Some retained labels mean something different. ADR 124 licenses recording a prompt under an adopted package as symbolic, and this decision records it as `natural-language`. Records written under ADR 124 keep their wording. Where records from the two rules are compared, each names the rule it was written under, taken from the method revision it pins. Where that cannot be established, the comparison is marked unresolved. Until the notes that draw conclusions from form are restated, current theory holds claims under both rules.

**Scope.** This is a rule for current Commonplace descriptions. It does not reclassify frozen historical evidence, and it does not say when a team should adopt a governing reference. An exact deduction holds under the stated semantics and on its stated domain; it need not predict behavior on other inputs. The test has been worked through on boundary cases in the workshop and has not been applied to a retained analysis set. Form alone establishes neither affordable inspection nor adequacy for a task.

---

Relevant Notes:

- [ADR 124](./124-retire-unique-operational-semantics-as-the-form-criterion.md) — supersedes: replaces the path-relative membership test with notation at the stated layer; retains the distinction between conformance and task adequacy.
- [ADR 147](../147-classify-representational-form-on-the-consumption-path.md) — superseded-by: restores consumption-path classification without making package adoption a change of form.
