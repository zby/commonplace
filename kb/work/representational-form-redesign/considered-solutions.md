# Considered solutions

This file records the alternatives evaluated against five test cases — **a Python validator**, **a 5M-line tightly coupled codebase**, **a stripped binary / obfuscated circuit**, **a prompt under a pinned, adopted LLM package**, and **trained LLM weights** — and explains why Option D was chosen as the workshop's candidate definition. Option D was revised on 2026-12-09; the descriptions of Options A–C and the status quo are unchanged, and their cells in the six added comparison rows are judgments made at revision time.

## Status quo: Path-relative localization × held-to governing reference (ADR 124)

[Representational form](../../theory/definitions/representational-form.md) currently asks under a consumption path: (1) does the consumer address separate units, and (2) do users hold consumers to a governing reference?

- **What it got right:** Retired the ambiguous phrase *"unique operational semantics"*; separated formalizing one consumer (GCC, a frozen LLM) from establishing shared semantics for C or English; recognized that pinning a model package fixes conformance without guaranteeing task adequacy.
- **Why it fails:**
  - Classifies LLM weights as `formal-symbolic` on the GPU runtime path (collapsing digital execution substrates into symbolic representations).
  - Reclassifies an unchanged English prompt as `formal-symbolic` ("opaque code") when a team adopts a pinned model checkpoint, forcing `codification` to cover both code extraction and model-checkpoint adoption — and forcing downstream notes on scoping, inference cost, and readable repair to add repeated exception clauses excluding adoption-based codification.
  - Treats Python source code and a pinned-LLM prompt as the same representational form, pushing the entire difference between programming languages and fixed-LLM operation out of form into `opaque`.

---

## Option A: Task-level encoding structure alone (drop adoption pinning without a governance home)

Define `representational form` strictly at the task/behavioral level the artifact is retained to shape: `formal-symbolic` (explicit formal syntax and composition rules), `natural-language` (linguistic units combined by language conventions), and `distributed-parametric` (dense numerical state with no task-level units). Drop "adopting a pinned LLM makes a prompt symbolic" completely.

- **Strengths:** Cleanly eliminates both the GPU-runtime weight anomaly and the "English prompt becomes symbolic code by decree" anomaly; restores `codification` to rewriting into `formal-symbolic` form.
- **Weakness:** Without naming **where** conformance pinning lives when an organization *does* hold an operation to a frozen model package (or holds a binary to an ISA), it risks losing [prompting changes failure diagnosis with the semantic reference](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md), which genuinely needs a place to record whether English requirements or a pinned package govern conformance.

---

## Option B: Four representational forms (split symbolic into compositional vs. flat)

Keep ADR 124's held-to-reference criterion, drop the GPU-runtime reclassification of weights, and split reference-bound artifacts by whether they expose intermediate composition rules:

1. `natural-language` (localized, no fixed reference)
2. `compositional-symbolic` (fixed reference **with** exposed intermediate parts: programming languages, schemas, proof certificates)
3. `flat-symbolic` (fixed reference **without** exposed task-level intermediate parts: prompts under a pinned LLM, giant lookup tables, stripped binaries)
4. `distributed-parametric` (non-localized numerical state)

- **Strengths:** Directly encodes the programming-language versus fixed-LLM / lookup-table distinction as a form boundary while keeping ADR 124's reference-adoption move.
- **Weaknesses:**
  - Propagates a fourth form across every artifact-analysis table and retained agentic-system review (`kb/agentic-system-analyses/`).
  - Still claims an unchanged English prompt changes representational form (from `natural-language` to `flat-symbolic`) on a governance decision.
  - Blurs on intermediate cases: a compiled binary with partial symbols, a heavily macro-expanded or 5M-line tangled C program, or a prompt with mechanically parsed JSON slots sits awkwardly on a continuous degradation curve rather than a sharp categorical split.

---

## Option C: Pure operational 2×2 (`mechanistically fixed vs. interpreted` × `non-opaque vs. opaque`)

Replace representational form directly with the two operational axes an evaluator faces for a question $Q$ and budget $B$:

1. **Execution regime:** *mechanistically fixed* (deterministic/declared processor rules) versus *interpreted* (reader/model judgment on each use).
2. **Inspection regime (for $Q, B$):** *non-opaque* (white-box derivation fits budget) versus *opaque* (exceeds budget, forcing black-box probing or unverified approximations).

- **Strengths:** Gives the exact operational decision table for testing and verification. Explains immediately why a stripped binary, an obfuscated circuit, a fixed LLM, and a 5M-line tightly coupled codebase all land in the same `mechanistically fixed + opaque` regime when a question outgrows local derivation.
- **Weakness as a standalone replacement for form:** Conflates **question-relative derivation cost** with **what structural units exist to read and edit** ([addressable theory](../../theory/definitions/addressable-theory.md)):
  - A **3-gate circuit** or **4-weight linear model** has *no* intermediate parts, yet is **non-opaque** because the entire circuit fits inside the inspector's budget.
  - A **5M-line coupled Python codebase** (or a **pinned-LLM prompt**) is **opaque** for global behavioral invariants, yet *still exposes task-level functions or clauses that an author can point at and edit locally* — unlike raw neural weights or a stripped binary, which expose no task-level units to edit at all.

---

## Option D (Selected working candidate): The governing reference and opacity carry the predictions; form names the decomposition a notation supplies

The first version of Option D kept three axes and let task-level representational form predict where an artifact can be edited. Operator review on 2026-12-09 removed that claim and added the rest of this option in six steps:

- A stripped binary, trained weights, and a 5M-line coupled codebase all fail under the same decomposition at a low budget. They are treated the same way, and the cause is opacity, not form.
- Form must still separate prompts from code, and prompts from weights. Natural-language units are localized at the level of the task: the shared language assigns each unit a task-level meaning.
- A prompt built from parts, or a system built from prompts, can be analysed part by part. That analysis is an idealization with conceded exceptions, so a second warrant is needed beside the exact one.
- The idealization holds for models that honor the units' meanings. Semantic leakage matters because it breaks the non-interference half of that condition.
- Vocabulary: keep the three forms. The option is stated in the current definition's words (governing reference, opaque, localized) plus one technical term, recursive decomposition. The word was chosen over *derivation* and *reading* because it points at the recursion: parts are split again until each is an atom that fits the budget.
- The budget is practical, so it admits whatever cost binds an inspector — for example obtaining a decomposition, holding its rules, composing them, bounding exceptions, or checking. Some costs bind at each step and others in total, and a decomposition must meet both limits. The complexity-based account of compositionality ([ingest](../../sources/complexity-based-theory-of-compositionality.ingest.md)) serves as a formal example of one cost, description length, where lengths simply add.

The revised option is:

1. **Governing reference (what settles right versus wrong execution):** none (interpreted), a specification, or an adopted implementation (a frozen consumer package, such as an LLM checkpoint with its decoding settings). It no longer determines form.
2. **Opacity (for question Q and budget B):** no available recursive decomposition, of the warrant the question needs, answers the question within the budget. A system small enough to understand whole is an atom, the base case, and is not opaque. Scale, missing intermediate parts, and obfuscation are causes, not classes; each is one of the budget's costs binding. A decomposition carries one of two warrants, and the question's tolerance decides which is enough:
   - **Exact:** it uses the governing reference's own local rules, or coarser rules checked within the budget to cover them (coarsening loses answers without ever giving a false one). A counterexample shows a defect in the consumer, the reference, or the covering check.
   - **Idealized:** it uses a first-order model of the governing reference, with exceptions conceded and bounded for a declared use. A counterexample is an exception to price, or a refutation when unbounded or dominant.
3. **Representational form (notation):** `formal-symbolic`, `natural-language`, `distributed-parametric`. Each form is the decomposition its notation supplies before any inspection work: exact compositional meaning at the level of the notation; conventional task-level meaning for each unit; or nothing above arithmetic. Form therefore gives the default decomposition warrant: exact, idealized, or none.

Option C's 2×2 survives as the routes to black-box treatment, with the idealized decomposition as a middle column: probe the parts to bound the exceptions, then compose across them.

### Why the idealized decomposition is needed

Without it, Option D has only two verdicts for a prompt under an adopted model: answerable from its parts, which is false without qualification, or opaque, which puts a prompt in the same cell as a checkpoint. Neither matches practice. People build and analyse systems of prompts part by part, and the analysis works for questions that tolerate bounded exceptions. The idealized decomposition states when that analysis is warranted, and why it fails for a zero-tolerance question such as a security guarantee.

### Summary comparison across test cases

| Criterion | Status quo (ADR 124) | Option A (Encoding only) | Option B (4 forms) | Option C (Operational 2×2 only) | **Option D (Governing reference + opacity; form as supplied decomposition)** |
|---|---|---|---|---|---|
| Avoids "GPU weights are symbolic" | No | Yes | Yes | Yes | **Yes** |
| Avoids "English prompt is symbolic code" | No | Yes | No (`flat-symbolic`) | Yes | **Yes** (`natural-language`; adoption changes the governing reference only) |
| Preserves pinned-LLM failure-diagnosis flip | Yes | Needs new home | Yes | Yes | **Yes** (via the governing reference) |
| Distinguishes 5M-line Python from raw weights | Partially | Yes | Blurs at scale | No (both `mechanistic + opaque`) | **Only by supplied decomposition** (both are opaque at a low budget; code keeps exact meaning for each unit, weights supply nothing above arithmetic) |
| Treats a stripped binary like weights at a low budget | No | No | Partially (`flat-symbolic`) | Yes | **Yes** (both opaque; neither notation supplies a decomposition above the elementary level) |
| Handles 4-weight toy model vs. 70B LLM | Awkward | Needs `opaque` | Both `distributed-parametric` | Separates by `opaque` | **Yes** (same form, opposite opacity verdict) |
| Separates a prompt from code | By governance only | Yes | No (pinned prompt is `flat-symbolic`) | No | **Yes** (exact versus idealized decomposition) |
| Separates a prompt from weights when both lack an exact decomposition | No (pinned prompt is symbolic and opaque) | By label only | By label only | No (same cell) | **Yes** (task-level localization gives the prompt an idealized decomposition) |
| Explains part-by-part analysis of prompt systems | No | No | No | No | **Yes** (idealized decomposition, conditional on a model that honors the units' meanings) |
| Says what the budget counts | No ("acceptable cost" is left open) | No | No | No (a single budget B) | **Yes** (example per-step and total costs; non-exhaustive, no measure fixed) |
| Adds registered vocabulary | No | No | Yes (a fourth form) | Yes (replaces form) | **One term** (recursive decomposition, defined inside the form definition) |
| Removes adoption-codification exception boilerplate across KB | No | Yes | Partially | Rewrites all form refs | **Yes** (`codification` = move to `formal-symbolic`; adopting a package = governance) |
