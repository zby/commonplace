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

---

## Option E (proposed by the operator, 2026-12-09): classify by the supplied decomposition; keep the notation labels as a convenience

Option E was raised after Option D was drafted. It is not yet the candidate. `representational-form.md` still states Option D.

### The problem it answers

Option D classifies a stripped binary as `formal-symbolic` and a checkpoint as `distributed-parametric`. Its stated criterion does not separate them. `formal-symbolic` supplies "exact compositional meaning for each unit, at the level of the notation", and `distributed-parametric` supplies "nothing above arithmetic". A weight under its runtime also has an exact rule for each unit, a multiply and an add. A stripped binary also supplies nothing above its elementary level. Option D separates the two only by provenance (the binary was compiled from source) and by an unstated difference in the kind of unit.

### The classification

Option E classifies an artifact under a consumer by the decomposition it supplies before any inspection work. Two questions decide the class:

1. Does the artifact supply units above the elementary level the consumer executes?
2. If it does, does a mechanism built to apply the units' rules consume them, or does a reader, human or model, interpret them?

| Supplied decomposition | Answer to the two questions | Examples |
|---|---|---|
| **Exact** | Higher-level units, applied by a mechanism | Source code under its interpreter or compiler; a schema under its validator |
| **Idealized** | Higher-level units, interpreted by a reader | A prompt under a model, adopted or not; code or YAML read by a model; exact English steps followed by a real clerk |
| **None** | Elementary rules only | A checkpoint; a stripped binary; a flattened netlist |

The first question is needed because warrant alone gives no third class. Every artifact under a mechanical consumer has exact elementary rules, so by warrant alone a checkpoint would be exact.

The class is separate from opacity, as form is in Option D. A 5M-line codebase supplies an exact decomposition and is opaque for a global question because of scale. A 4-weight model supplies none and is not opaque, because it is an atom.

The working name is **supplied decomposition**, with the values exact, idealized and none. It reuses *recursive decomposition* and its two warrants, and adds no other term.

### The notation labels

`formal-symbolic`, `natural-language` and `distributed-parametric` stay as labels for the notation. They are a convenience and predict nothing by themselves. In the common case they map onto the classes:

| Notation label | Usual class | Cases where the two differ |
|---|---|---|
| `formal-symbolic` | Exact | A stripped binary is none. Code read by a model is idealized |
| `natural-language` | Idealized | No case found (see the clerk below) |
| `distributed-parametric` | None | No case found |

Where the two differ, the class is the more precise statement.

### Test cases

| Case | Option D | Option E |
|---|---|---|
| Python validator | `formal-symbolic`; exact decomposition | Exact |
| 5M-line coupled codebase | `formal-symbolic`; opaque by scale | Exact; opaque by scale |
| Stripped binary, obfuscated circuit | `formal-symbolic`; opaque, separated from weights only by provenance | None; same class as weights |
| Prompt under an adopted model package | `natural-language`; idealized | Idealized, before and after adoption |
| Trained weights | `distributed-parametric`; none supplied | None |
| Python or YAML read by a model | `formal-symbolic` that "drops to idealized" | Idealized |
| Exact English steps followed by a clerk | `natural-language` under a specification, with an exact decomposition | Two cases. A real clerk: idealized. The rules as a program for an ideal executor: exact, and the rules are then a formal notation |
| 4-weight model | `distributed-parametric`; not opaque | None; not opaque, because it is an atom |

### What it gains

- A stripped binary and a checkpoint share a class, and the criterion says why.
- Adopting a model package still changes nothing. The prompt is idealized before and after.
- Moves that the notation labels could not name become moves between classes. Codification moves an operation from idealized to exact. Training moves content into none. Stripping, compiling without symbols, and obfuscating move an artifact from exact to none. Decompiling moves it back, to exact where the recovery is checked and to idealized where it is a heuristic lift.
- Option D's exceptions become plain cases. `formal-symbolic` that "drops to idealized" under a model is idealized. The clerk case splits in two (operator, 2026-12-09). A real clerk departs from the rules from time to time, so the rules predict the clerk's behavior with exceptions, and the class is idealized. The rules taken with an ideal executor are a Turing machine. That is the exact class, and the rules are then functioning as a formal notation whatever words they use.
- Being held to the rules does not make a consumer exact. It decides who is at fault when the consumer departs. Whether departures occur depends on the consumer: a mechanism built to apply the rules, or a reader.

### What it costs

- **It classifies an artifact under a consumer, not an artifact.** One Python file is exact under an interpreter and idealized when a model reads it. The operator accepted this on 2026-12-09: a model reading code has the kind of decomposition a human reader has. The language semantics tells either reader what the code should do, and nothing holds the reader to it. A reading consumer also has an inspector's difficulties. It works out what the code does by decomposing it, so the costs that make code opaque to an inspector (scale, coupling, long composition) are where its behavior departs from the semantics. The exceptions of this idealization therefore grow with the same costs. ADR 124 was also relative to the consumer, and that produced the two anomalies this workshop started from. Option E avoids both: adoption does not move a prompt, and a tensor runtime does not move weights out of none.
- **The first question is graded.** A binary with partial symbols supplies some higher-level units. "The elementary level the consumer executes" also needs a statement for each consumer.
- **Shipped aids are undecided.** Debug symbols, or a validated dictionary shipped with a checkpoint, might count as supplied.
- **It reopens locked decisions 1, 2 and 4** in the workshop README: the three forms as the classification, representational form as Field 2 of the four-field record, and the treatment of clerk-followed English.
- **Migration grows.** Citers that use the notation labels stay valid because the labels are kept. Every place that draws a prediction from a label must change to the class, and Field 2 would record a value for each consumer.

### Note: exact assumes a working mechanism

The exact class assumes an interpreter or processor with no bugs and no hardware faults. Strictly, that is also an idealization. People make it automatically, and the definition makes it too: it treats exact and idealized as two classes and does not qualify "exact" each time. A definition that carried the qualification everywhere would be very hard to state precisely (operator, 2026-12-09). The assumption matters only for unusually strict uses, such as security work that must price induced memory faults.

### Open before adoption

- The name. *Supplied decomposition* is a working name.
- Whether the four-field record keeps the notation label, the class, or both.
- A rule for graded cases and for shipped aids.
