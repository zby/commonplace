# 146 — Classify representational form by notation, not by governing reference

> **Superseded within the workshop (2026-12-09).** This draft states the earlier Option D design. The operator has since selected Option E: see [decomposition class](./current/decomposition-class.md) and [migration staging](./current/migration-staging.md). The Option E draft is [current/adr-draft.md](./current/adr-draft.md).

**Workshop draft; not in force.** [ADR 124](../../reference/adr/124-retire-unique-operational-semantics-as-the-form-criterion.md) remains accepted. This draft would supersede it because it changes the classification test. The number is provisional. The wording on checked abstractions and hidden-state replacements incorporates the five [source-test refinements](./source-test-cases.md#refinements-folded-into-the-candidate-2026-12-09) for review, not as already accepted decisions.

## Context

A team adopts a frozen model and its decoding procedure as the standard for an operation. Neither the English prompt nor the model changes. What changes is how the team diagnoses a surprising result. If the model ignored an English requirement, its execution can be at fault. If the package itself defines conforming execution, the same result can refute a prediction made from the English text or fail the requirement without being an execution fault. Calling the prompt code at the moment of adoption obscures that distinction. It also suggests that adoption exposes a rule the team can inspect or replace, as extracting a validator would.

The converse problem arises with weights. A processor addresses individual numbers, but its ability to multiply a weight does not identify a rule for the task the model performs. The architect needs three different answers: what parts the artifact offers to read, what settles a disagreement about execution, and what those parts can establish at affordable cost.

## Decision

Keep **representational form** as the second field of the [four-field artifact record](../../theory/axes-of-artifact-analysis.md). Classify each operative part by the decomposition its notation supplies, before an inspector constructs or recovers one:

| Form | What the notation supplies |
|---|---|
| `formal-symbolic` (`symbolic`) | Explicit units and rules for composing them at the notation’s own level. Machine instructions qualify even when the binary exposes no source routines. |
| `natural-language` | Words and clauses with conventional task-level meanings. A reader can identify and revise a clause without knowing exactly what effect the edit will have. |
| `distributed-parametric` | Numerical parameters and their arithmetic, without a supplied division into units for the learned task. Identifying a behavioral part takes additional evidence. |

**Ask separately what governs conformance** on each consumer path: no governing reference, a specification, or an adopted implementation. Record missing evidence as *unestablished*, not *none*. Pinning identifies a version; adoption makes the package the standard for the operation. Neither gives the package authority over English generally. Keep “unique operational semantics” retired: describing what a consumer computes does not establish what its users hold it to. A specification may permit variation, require an external choice, exclude a guarantee, or itself be defective.

Reserve **codification** for moving a formerly interpreted decision into formal-symbolic rules that a mechanical consumer applies and an inspector can read. A schema that checks the presence of a prose instruction codifies the presence check, not the instruction. Adopting a model package can constrain execution without codifying the prompt. Conversely, English instructions that a clerk can follow mechanically remain natural-language under a specification. A workflow engine’s rule to wait for approval is formal-symbolic; the human choice is its input.

**Judge opacity for a stated question, tolerance and inspection budget.** A *recursive decomposition* gives rules for parts and for combining them, splitting again until each remaining rule can be checked as a whole. A system small enough to check whole is already at that base case. The artifact is opaque for the question if no available decomposition gives a sufficiently warranted answer from its description within budget. Each step and the total work must fit. Obtaining the parts, finding those relevant to the question, holding and combining their rules, bounding exceptions and checking the answer can each cost enough to prevent inspection. No single cost measure is prescribed. Running the artifact on one input answers for that run; it is not a decomposition.

- An **exact** decomposition uses the reference’s rules or rules checked to cover them. It need not answer every question. An interval from 1 to 3 proves positivity but cannot say whether 2 is reachable: it represents both a program that can reach 2 and one that cannot. Silence is not an exception. A counterexample to a claimed guarantee calls the consumer, the reference, or the abstraction and its check into question.
- An **idealized** decomposition gives answers while conceding exceptions. Name the use and tolerance, say how the consumer can depart from a part’s expected behavior or other parts can interfere, bound those departures with evidence for that use, and show that the part rules account for the result rather than leaving most of it to exceptions. Such a decomposition cannot warrant a zero-exception guarantee. Reading information from a hidden state does not establish its causal role: test the predicted effect of replacing it on stated inputs. Evidence for that intervention does not by itself establish how parts compose, predict untested inputs, or warrant a lasting edit to the weights.

## Considered alternatives

**Keep ADR 124’s test.** It preserves the failure-diagnosis distinction, but it changes the form of unchanged prose on adoption and classifies weights as symbolic when addressed by a runtime. Neither reclassification gives the inspector a new part or rule.

**Classify by task-level notation alone.** This gets the prompt and weights right but leaves no place to record why an unchanged output can switch from an execution failure to a conforming but inadequate result.

**Add a fourth form for reference-bound artifacts without exposed intermediate parts.** This still reclassifies prose on adoption. It also requires a categorical boundary between a stripped binary, one with partial symbols and a coupled source program, where the practical difference depends on the question and budget.

**Replace form with execution and inspection tests alone.** Those tests can give the same verdict for a coupled codebase and a checkpoint. They do not tell an editor that the code supplies named routines and composition rules while the weights supply neither at the task level. Keep form for that question, not as a shortcut to an inspection verdict.

## Consequences

Authors and reviewers use the root vocabulary links to classify artifacts; analysts use the [analysis record instructions](../../agentic-system-analyses/instructions/agentic-analysis-records.md) to record the operative part and its consumer. The definitions govern those judgments; no validator infers form or reference adoption. No fifth field is needed. The form definition owns the classification, governing-reference question and inspection test. The [English prompt account](../../theory/english-can-approximate-a-model-defined-prompt-language.md) explains when a model respects clause meanings and how interference from unrelated text can defeat part-by-part prediction.

An editor can now say precisely what changed: extracting a rule can change form; adopting a package changes the conformance test; recovering and checking an abstraction can make a question answerable without changing either. An addressable clause is a place to edit, not a guarantee of local effects.

**Scope.** This is a rule for current Commonplace descriptions. It neither reclassifies frozen historical evidence nor prescribes when to adopt a reference. Form alone establishes neither affordable inspection nor adequacy for the task. An exact analysis of four weights is compatible with their distributed-parametric form, just as an unaffordable whole-program analysis is compatible with formal-symbolic source.
