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

## Option D (working candidate until Option E was selected): The governing reference and opacity carry the predictions; form names the decomposition a notation supplies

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

---

## Option E (selected by the operator, 2026-12-09): classify by decomposition class; drop opacity as a separate question

Option E was raised after Option D was drafted and was revised in conversation the same day. The operator then selected it: artifacts are categorized by their **decomposition class**, not by representational form. The workshop's other files have not caught up. `representational-form.md`, its brief, the ADR draft, `consequences.md` and the README still state Option D.

### The problem it answers

Option D classifies a stripped binary as `formal-symbolic` and a checkpoint as `distributed-parametric`. Its stated criterion does not separate them. `formal-symbolic` supplies "exact compositional meaning for each unit, at the level of the notation", and `distributed-parametric` supplies "nothing above arithmetic". A weight under its runtime also has an exact rule for each unit, a multiply and an add. A stripped binary also supplies nothing above its elementary level. Option D separates the two only by provenance (the binary was compiled from source) and by an unstated difference in the kind of unit.

Option D also answers three questions about one artifact: its form, its governing reference, and its opacity. Form predicts little after the redesign, and opacity carries most of the predictions.

### The classification

Option E asks one question in place of form and opacity. For an artifact under a consumer, a question Q and a budget B: which decomposition is available that answers Q within B?

| Available decomposition | Meaning | Examples, for a class-wide behavioral question at a modest budget |
|---|---|---|
| **Exact** | A decomposition answers Q, and its rules are the ones the consumer applies | A Python validator under its interpreter; a schema under its validator; a 4-weight model |
| **Idealized** | A decomposition answers Q, and its rules are a first-order model of what the consumer does, with exceptions conceded and bounded | A prompt under a model, adopted or not; code or YAML read by a model; steps followed by a real clerk |
| **None** | No decomposition answers Q within B. The system is probed | A checkpoint; a stripped binary; a 5M-line coupled codebase |

*Available* has the meaning it already has in Option D's definition of opacity. It covers the artifact's own structure, a recovered or constructed decomposition, and a checked proxy, and it depends on the budget.

The decomposition is **exact** when the consumer is a mechanism built to apply its rules, such as an interpreter or a validator. It is **idealized** when the consumer works from what the units mean and departs from the rules from time to time, as a human or a model does. The rules then describe the consumer to first order.

### What happens to Option D's terms

- **Opacity is no longer a separate question.** *Opaque for Q and B* is the third class: no available decomposition. The word can stay as the name for that class, so notes that use it remain valid.
- **Exact and idealized become the class names.** In Option D these were the two warrants of a decomposition. With *available* as the criterion, the class and the warrant are the same thing, so one pair of words serves both. The operator considered *strict* and *fuzzy* and returned to exact and idealized on 2026-12-09: they no longer clash with anything, and *idealized* says more, because it points to the four commitments by which such a decomposition is assessed.
- **Representational form stays, defined by notation alone** (operator, 2026-12-09). `formal-symbolic`, `natural-language` and `distributed-parametric` name what the artifact is written in. This is the one fact that does not depend on the question, the budget or the consumer. The decomposition class is derived from the form together with the artifact's structure, the consumer, the question and the budget. The three forms are not claimed to be exhaustive; the classes are, and they carry the predictions. Retiring the term, and redefining it as a default class, were both considered. The second was dropped because a new artificial language written for models would be idealized and would not fit the name `natural-language`.
- **The governing reference is unchanged.**
- **Recursive decomposition, atom, the budget's costs and coarsening are unchanged.** A proved sound abstraction is an exact decomposition that can be silent on Q.

### Test cases

Each verdict is for a class-wide behavioral question at a modest budget, unless stated.

| Case | Option D | Option E |
|---|---|---|
| Python validator | `formal-symbolic`; exact decomposition | Exact |
| 5M-line coupled codebase | `formal-symbolic`; opaque by scale | None for a global question. Exact for a question about one module |
| Stripped binary, obfuscated circuit | `formal-symbolic`; opaque, separated from weights only by provenance | None. Exact or idealized for questions a recovery answers at a higher budget |
| Prompt under an adopted model package | `natural-language`; idealized | Idealized, before and after adoption. None for a question that tolerates no exceptions |
| Trained weights | `distributed-parametric`; opaque | None. Idealized only for a narrow behavior where interpretability work has built and tested a decomposition |
| Python or YAML read by a model | `formal-symbolic` that "drops to idealized" | Idealized |
| Exact English steps followed by a clerk | `natural-language` under a specification, with an exact decomposition | Idealized. The form stays `natural-language` whoever executes the steps |
| 4-weight model | `distributed-parametric`; not opaque | Exact, because it is an atom |

### What it gains

- One classification carries the predictions. It tells an evaluator what to do: answer from the decomposition, probe the parts to bound the exceptions and then compose, or probe the whole.
- A stripped binary, a checkpoint and a large coupled codebase share a class at a low budget. This was the operator's first observation in this workshop, and Option E states it directly.
- Adopting a model package still changes nothing. The prompt is idealized before and after.
- Moves become moves between classes. Codification moves an operation from idealized to exact. Stripping or obfuscating moves an artifact from exact to none. Decompiling, or building an interpretability dictionary, moves it from none to exact or idealized for the questions the result answers.
- The clerk case splits in two (operator, 2026-12-09). A real clerk departs from the rules from time to time, so the class is idealized. The rules taken with an ideal executor are a Turing machine, and that is the exact class. After review the same day, the ideal-executor case was dropped as an example: it would need the instructions to be written in a restricted English, which is a different notation. Changing only the executor does not change the form, and English instructions stay `natural-language`.
- Being held to the rules does not make a decomposition exact. It decides who is at fault when the consumer departs. Whether departures occur depends on the consumer.

### What it costs

- **A class statement needs a question and a budget.** "A prompt is idealized" is shorthand for "for most behavioral questions at a modest budget". The boundary table in Option D already states its verdicts this way.
- **It depends on the consumer.** One Python file is exact under an interpreter and idealized when a model reads it. The operator accepted this on 2026-12-09: a model reading code has the kind of decomposition a human reader has. A reading consumer also has an inspector's difficulties. It works out what the code does by decomposing it, so the costs that defeat an inspector (scale, coupling, long composition) are where its behavior departs from the semantics.
- **It is close to Option C, and must answer Option C's weakness.** Option C replaced form with operational verdicts and was rejected because a 5M-line codebase and a checkpoint landed in one cell, although the codebase still exposes functions an author can point at and edit. Option E answers this in two ways. The class is per question, so the codebase is exact for a local question and the checkpoint is not. The notation label and [addressability](../../theory/definitions/addressable-theory.md) still record that the codebase has units to edit.
- **The class changes when a tool appears.** A published decompiler or dictionary makes a decomposition available. The class is a fact about what an inspector can do now, not about the artifact alone.
- **It reopens locked decisions 1, 2 and 4** in the workshop README, and the constraint that opacity stays a separately defined term. Field 2 of the four-field record would need a decision: the notation label, the class for a stated question, or both.
- **Migration grows.** Citers that use the notation labels or the word opaque stay valid. Every place that draws a prediction from a notation label, must change.

### Note: exact assumes a working mechanism

The exact class assumes an interpreter or processor with no bugs and no hardware faults. Taken literally, that is also an idealization. People make it automatically, and the definition makes it too: it treats exact and idealized as two classes and does not qualify "exact" each time. A definition that carried the qualification everywhere would be very hard to state precisely (operator, 2026-12-09). The assumption matters only for unusually strict uses, such as security work that must price induced memory faults.

### Open before adoption

- The `AGENTS.md` vocabulary entry for **decomposition class**. The term has its own definition file. *Representational form* stays registered, with a simpler meaning: the notation alone.
- Whether the four-field record adds the class beside representational form.
- Whether *opaque* stays as the name of the third class or is replaced by *none*.

Later the same day the operator named the third class *opaque* instead of *none*. The text above keeps *none* as it was written; the definitions in `current/` use *opaque*.
