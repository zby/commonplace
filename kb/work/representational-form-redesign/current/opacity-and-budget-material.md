# Supporting material: budget, gaps, routes to probing and boundary cases

Its tables predate the split of recursive decomposition into its own definition and the *candidate* grade; where they disagree with the definitions, the definitions hold. This file develops what [recursive decomposition](./recursive-decomposition.md) and [decomposition class](./decomposition-class.md) state briefly: the budget's costs, the layout-search cost, the two gaps, the routes to probing, and the boundary cases. It was extracted from an earlier draft of the form definition and updated for decomposition class. In stage 2 of the [migration staging](./migration-staging.md), fold Sections 1–3 into [symbolic-specification-does-not-guarantee-affordable-inspection.md](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) (retitled around reference-governed execution) and Section 4's extended case matrix into [symbolic-form-holds-consumers-to-a-semantic-reference.md](../../../theory/symbolic-form-holds-consumers-to-a-semantic-reference.md).

---

## 1. What the inspection budget counts

An inspection budget is not a single scalar. A recursive decomposition can incur different kinds of cost, and any of them can bind — for example:

| Example cost | What it pays for | Typical unit |
|---|---|---|
| Obtaining | Finding the parts and their rules: reading layout, decompiling, training a dictionary | Search effort, tooling, compute |
| Holding | Keeping in view the rules needed at one visited level | Working memory, context window |
| Composing | Getting from the local rules to the answer | Steps, depth, time |
| Bounding exceptions | For an idealized decomposition, probing to establish the bound and bearing remaining exceptions | Samples, error consequences |
| Checking | Letting a second inspector confirm each step | Step size a checker must redo |

Two kinds of limit apply together: per-step limits at each visited level (such as holding and checking; [feasibility is the heaviest fork's net load](../../../theory/feasibility-is-the-heaviest-forks-net-load.md)) and total limits summed across all visited branches (such as obtaining, composing, verifying unestablished summaries, and bounding exceptions; [pre-inspection dependency structure predicts accurate local reading](../../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)). Untouched branches enter by their established rules alone, so system size outside the visited branches does not bind. A decomposition fits the budget only when it meets both limits.

Some costs are prepaid. A reader who knows a notation's syntax gets its unit boundaries without discovery work. Knowing what the units mean is a separate holding: language users supply conventional meanings, and an executor supplies behavior. Constructing a new weight dictionary must be paid for in full, though once validated for an input domain its obtaining cost can be reused across questions on that domain.

One cost is not prepaid by a notation: finding the parts a question touches. Take a configuration file with 2,000 settings and the question *"does anything override `timeout`?"*. If overrides may appear anywhere, the reader scans the whole file to answer no. If every override sits under its setting, one look answers it. The notation and the content are the same, and only the layout differs ([Larkin and Simon 1987](../../../sources/larkin-simon-why-a-diagram.ingest.md) model the same search difference for a sequential list and a location-indexed diagram).

### Causes of the opaque class as binding costs

Common causes of the opaque class are binding costs, not kinds of artifact:

- **Scale** makes holding and composing exceed the budget.
- **Missing intermediate parts** make obtaining bind, because intermediate rules must be recovered or constructed.
- **Deliberate obfuscation** raises obtaining cost by design.
- **A zero-tolerance question** makes exception cost unbounded, ruling out idealized decompositions (while still permitting coarser proved-sound checks; see [coarsening goes silent where idealization concedes exceptions](./coarsening-goes-silent-where-idealization-concedes-exceptions.md)).

At a low budget, a stripped binary, a 70B checkpoint, and a 5M-line tightly coupled codebase all fail source-structure reading and are probed as black boxes. They differ in which decomposition might become available. A stripped binary was compiled from compact source. If the inspector holds that source, a checked build ties it to the binary, and the compiler and runtime semantics are relied on, the class is exact through the source for the questions the source settles; decompilation may also recover structure at a higher budget. Trained weights were fitted directly at the parameter level, their training code is not a decomposition of what they compute, and no compact higher-level decomposition is guaranteed.

[Elmoznino et al.'s complexity-based compositionality](../../../sources/complexity-based-theory-of-compositionality.ingest.md) illustrates what formalizing a single cost looks like: charging only total description length (composing function `K(f)` plus error-correction bits `K(Z|W, f)`) already shows why a zero-error lookup table scales poorly, why parts + exceptions mirror idealized rules, and why recovering intrinsic parts is intractable. Practical inspection differs by admitting whichever cost binds (not description length alone), enforcing per-step limits alongside total limits, and judging exceptions against the question's tolerance rather than their average.

---

## 2. Two rule sets and the two gaps between readable units and an exact class

Every reference-governed system has exact elementary rules (gates, instructions, multiplications). Where no intermediate parts, independent-unit lookup, or checked proxy exist, answering Q requires composing every relevant elementary step within both per-step and total limits, which succeeds only on small computations. What varies across systems is whether higher-level rules exist and how they tie to the governing reference:

| System | Elementary rules | Higher-level rules |
|---|---|---|
| Source code under a specification | Exact; too numerous to compose at scale | Language semantics: exact by compiler/runtime conformance, affordable when modular |
| Prompt under an adopted model | Exact; too numerous to compose | Natural-language meanings: empirically tied, idealized, affordable |
| Stripped binary | Exact; too numerous to compose at scale | Recovered functions/routines growing with budget: exact where verified against the binary, idealized where a heuristic lift has its discrepancies bounded, otherwise a candidate to test |
| Checkpoint with no prompt in question | Exact; too numerous to compose | None supplied |

Units that a reader can identify and give a meaning to therefore do not by themselves yield an exact decomposition. Two gaps separate such units from an exact answer:

- **Reference gap:** the reference assigning unit meanings is not the reference governing behavior. Under an adopted model package, a three-line prompt has clear English clause meanings while the package's weights govern execution: outside any decoder-enforced structural constraint, exact rules exceed the budget across an input class, and English supplies an affordable idealized decomposition. The class is idealized for a tolerant question and opaque for one that tolerates no exceptions.
- **Composition gap:** unit meanings come from the governing reference itself, as in a 5M-line codebase, yet composing them for a global invariant exceeds the budget.

An artifact with such units admits an exact decomposition through its notation only when neither gap opens; otherwise exact answers require an atom-sized computation, an independent single-part read, or a checked proxy.

---

## 3. What each class tells the evaluator to do

| Governing reference \ Decomposition class for Q, B | **Exact** | **Idealized** | **Opaque** |
|---|---|---|---|
| **Reference-governed** *(specification or adopted implementation)* | Answer from the artifact, reference, or checked proxy | Probe parts and composed interfaces to bound exceptions, then compose | Gather evidence about the whole, by probing where access allows: a reference exists, but no affordable decomposition answers Q |
| **No governing reference** *(interpreted)* | Only where a fixed, identified mechanism is inspected directly, such as a decoder's output alphabet. What the text permits is read from settled clauses and is a separate question | Predict consumer behavior from text meanings within the probed bound | Probe the whole for behavior; mark unsettled text edge cases underspecified or ask the author |

With no governing reference, settled text fixes what is permitted. Consumer behavior is usually idealized at best, and probing a model cannot settle what an unpinned requirement permits. Exactness does not depend on adoption: an inspector can prove a bound on a fixed, inspectable consumer that nobody adopted as the standard. Adoption changes how a discrepancy is diagnosed and adds no evidence about the consumer. The opaque class under a governing reference is the second route to black-box behavioral probing: a reference exists, yet no available decomposition answers Q within B.

---

## 4. Boundary cases (for the reference-conformance hub)

Each class is for a class-wide behavioral question at a modest budget. Idealized rows assume a selected model and a question that tolerates bounded exceptions.

| Operative artifact | Representational form | Governing reference | Decomposition class |
|---|---|---|---|
| Python validator (`commonplace-validate`) | `formal-symbolic` | Specification | Exact |
| Self-contained three-line script | `formal-symbolic` | Specification | Exact |
| 5M-line coupled codebase | `formal-symbolic` | Specification | Opaque for a global question, unless a coarser proved-sound check answers it. Exact for a question about one module |
| Stripped binary or flattened netlist | `formal-symbolic` | Specification | Opaque when the source is not available. Exact through the source where a checked build and the compiler semantics tie the two. Where the tie is only claimed, the source is an unverified candidate |
| Obfuscated circuit | `formal-symbolic` | Specification | Opaque |
| Script under a legacy interpreter with no specification | `formal-symbolic` | Adopted implementation | Exact if the interpreter's rule is affordable to read |
| Python or YAML read by a model | `formal-symbolic` (mixed if values are prose) | None, or adopted implementation | Idealized |
| 4-weight linear model under its runtime | `distributed-parametric`, with a readable role for each weight | Specification | Exact, because it is an atom |
| 70B checkpoint under its runtime | `distributed-parametric` | Specification | Opaque |
| Ordinary prompt read by whatever model runs | `natural-language` | None | Idealized for behavior where the model has been tested for following instructions; otherwise the reading is a candidate. What the text permits is read directly |
| Three-line prompt under an adopted model package | `natural-language` | Adopted implementation | Idealized. Opaque for a question that tolerates no exceptions |
| System of prompts with harness-enforced interfaces | `natural-language` parts, `formal-symbolic` harness | Parts: adopted implementation or none. Harness: specification | Parts: idealized, with a tighter interference bound. Harness: exact |
| Skill with schema-checked frontmatter and prose steps | Mixed | Frontmatter: specification. Body: none | Frontmatter: exact. Body: idealized |
| Workflow engine step waiting on a human approval input | `formal-symbolic` | Specification | Exact. The human decision is a declared external selection |
| English instructions followed by a clerk, however precise the wording and however reliable the clerk | `natural-language` | None, or a specification | Idealized where the clerk's departures are bounded for the declared use; not assessed until then. A real clerk departs from the instructions from time to time, so the class is not exact. Changing the executor does not change the form. Rewriting the instructions for a mechanism produces a new artifact |
