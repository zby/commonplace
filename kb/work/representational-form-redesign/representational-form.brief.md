---
type: types/write-brief.md
description: "Commission for representational-form.md: define the three forms by notation-supplied decomposition, keep governing reference and opacity separate, and define recursive decomposition with exact and idealized warrants."
---

# Brief: Representational form

## Intent

Define `representational form` (`formal-symbolic` / `symbolic`, `natural-language`, `distributed-parametric` / `parametric`) by the decomposition an operative part's notation supplies before inspection work, while keeping the **governing reference** (`none`, `specification`, `adopted implementation`) and **opacity** (whether a **recursive decomposition** answers question Q within budget B at the warrant Q requires) as separate operational questions inside the same definition note. An architect or reviewer consulting this definition should be able to classify mixed artifacts by operative part, separate prompts from both code and weights, diagnose failures by governing reference, and distinguish exact from idealized decomposition warrants.

## Must keep

- Both boundaries around prompts: task-level unit localization separating prompts from weights, and readable mechanical consumer rules separating `formal-symbolic` code from `natural-language` prompts.
- Governing reference on the artifact–consumer relation: preserve the failure-diagnosis split from `prompting-changes-failure-diagnosis-with-the-semantic-reference.md` and keep model-version pinning distinct from adopting a frozen package as a conformance reference.
- `Recursive decomposition` (with `atom` as its one-level base case, separate warrants for predicting across an input class versus predicting a lasting edit, and non-modular shortcuts via independent single-part reads and checked proxies) contrasted with single-input execution.
- Inspection budget costs presented explicitly as illustrative, non-exhaustive examples under joint per-step and total limits, retaining the layout-search qualification on prepaid notation units.
- Separation of proved-sound *coarsening* (losing answers and going silent without false answers, accepted by zero-tolerance questions) from *idealizing* (answering with conceded, bounded exceptions under the four ideal-type commitments, rejected by zero-tolerance questions).
- Interventional replacement on a stated input set (rather than passive probe decodability) as the prerequisite for constructed weight decompositions, and consumer-class selection plus unscoped-context interference bounds for part-by-part natural-language reading.
- `Codification` reserved for moving an operation into `formal-symbolic` form under a mechanical consumer whose rule can be read, contrasted with *adopting a model package*; Turing's clerk instructions kept `natural-language` under a `specification` governing reference (crossing into `formal-symbolic` only under an explicit formal grammar), while workflow human-approval steps stay `formal-symbolic` with a declared external selection.

## Must exclude

- Reclassifying model weights under a tensor runtime or an English prompt under an adopted model package as `formal-symbolic`, or carrying historical ADR meta-commentary in the reader-facing definition.
- Presenting the example budget costs as an exhaustive taxonomy or fixing a single scalar budget metric such as description length alone.
- Using `near-decomposability` for prompt, workflow, or code modularity (reserved in the vocabulary collision ledger strictly for Simon's dynamic-systems model).
- Introducing unapproved technical coinages beyond `recursive decomposition` (`exact` and `idealized` decomposition, `atom`), such as *execution governance*, *mechanistically fixed*, *implementation-pinned*, *exact/idealized non-opacity*, *localized semantics*, *decomposition approach*, or *derivation* (which collides with `derived-from` and formal-semantics derivability).
- Treating passive probe decodability as a validated weight decomposition, or treating forward-pass interventional replacement as establishing lasting parameter-edit safety.

## Reserved decisions

- Adding or renaming registered terms in the root `AGENTS.md` vocabulary table, or splitting sections out of `representational-form.md` into sibling notes (`symbolic-specification-does-not-guarantee-affordable-inspection.md`, `english-can-approximate-a-model-defined-prompt-language.md`) without coordinated migration across dependent definitions and hubs.
