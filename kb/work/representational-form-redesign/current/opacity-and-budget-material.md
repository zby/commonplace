# Supporting material: budget, gaps, routes to probing and boundary cases

This file develops what [recursive decomposition](./recursive-decomposition.md) and [decomposition class](./decomposition-class.md) state briefly: the budget's costs, the layout-search cost, the two gaps, the routes to probing, and the boundary cases. It was extracted from an earlier draft of the form definition and updated for decomposition class. In stage 2 of the [migration staging](./migration-staging.md), fold Sections 1–3 into [symbolic-specification-does-not-guarantee-affordable-inspection.md](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) (retitled around reference-governed execution) and Section 4's extended case matrix into [symbolic-form-holds-consumers-to-a-semantic-reference.md](../../../theory/symbolic-form-holds-consumers-to-a-semantic-reference.md).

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

Two kinds of limit apply together: per-step limits at each visited level (such as holding and checking; [feasibility is the heaviest fork's net load](../../../theory/feasibility-is-the-heaviest-forks-net-load.md)) and total limits summed across all visited branches (such as obtaining, composing, verifying unestablished summaries, and bounding exceptions; [pre-inspection dependency structure predicts accurate local reading](../../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md)). Unvisited branches need not be inspected if their rules or a proof establish non-interference. Establishing that fact, when necessary, counts toward the cost of the answer.

Some costs are prepaid. A reader who knows a notation's syntax gets its unit boundaries without discovery work. Knowing what the units mean is a separate holding: language users supply conventional meanings, and an executor supplies behavior. Constructing a new weight dictionary must be paid for in full, though once validated for an input domain its obtaining cost can be reused across questions on that domain.

One cost is not prepaid by a notation: finding the parts a question touches. Take a configuration file with 2,000 settings and the question *"does anything override `timeout`?"*. If overrides may appear anywhere, the reader scans the whole file to answer no. If every override sits under its setting, one look answers it. The notation and the content are the same, and only the layout differs ([Larkin and Simon 1987](../../../sources/larkin-simon-why-a-diagram.ingest.md) model the same search difference for a sequential list and a location-indexed diagram).

### When no affordable rule settles the question

Inspection can fail on cost or on the kind of answer required:

- **Scale** makes holding and composing exceed the budget.
- **Missing intermediate parts** make obtaining bind, because intermediate rules must be recovered or constructed.
- **Deliberate obfuscation** raises obtaining cost by design.
- **Zero tolerance** rules out an answer with conceded exceptions regardless of cost (while still permitting coarser proved-sound checks; see [sound abstractions withhold answers while idealizations accept bounded errors](./sound-abstractions-withhold-answers-while-idealizations-accept-errors.md)).

Missing parts have different remedies. A stripped binary may have corresponding source; training code is not corresponding source for the behavior a checkpoint learned. Recovering a routine or constructing a feature supplies a candidate rule, not evidence that the rule holds.

[Elmoznino et al.'s complexity-based compositionality](../../../sources/complexity-based-theory-of-compositionality.ingest.md) illustrates what formalizing a single cost looks like: charging only total description length (composing function `K(f)` plus error-correction bits `K(Z|W, f)`) already shows why a zero-error lookup table scales poorly, why parts + exceptions mirror idealized rules, and why recovering intrinsic parts is intractable. Practical inspection differs by admitting whichever cost binds (not description length alone), enforcing per-step limits alongside total limits, and judging exceptions against the question's tolerance rather than their average.

---

## 2. Two rule sets and the two gaps between readable units and an exact class

Every reference-governed system has exact elementary rules (gates, instructions, multiplications). Where no intermediate parts, independent-unit lookup, or checked proxy exist, answering Q requires composing every relevant elementary step within both per-step and total limits, which succeeds only on small computations. What varies across systems is whether higher-level rules exist and how they tie to the governing reference:

| System | Elementary rules | Higher-level rules |
|---|---|---|
| Source code under a specification | Exact; too numerous to compose at scale | Language semantics: exact by compiler/runtime conformance, affordable when modular |
| Prompt under an adopted model | Exact elementary operations; tracing them may exceed the budget | Clause meanings are candidates until composed behavior is checked or its exceptions bounded for the use |
| Stripped binary | Exact; too numerous to compose at scale | Recovered functions/routines growing with budget: exact where verified against the binary, idealized where a heuristic lift has its discrepancies bounded, otherwise a candidate to test |
| Checkpoint with no prompt in question | Exact; too numerous to compose | None supplied |

Units that a reader can identify and give a meaning to therefore do not by themselves yield an exact decomposition. Two gaps separate such units from an exact answer:

- **Reference gap:** the reference assigning unit meanings is not the reference governing behavior. Under an adopted model package, a three-line prompt has clear English clause meanings while the package's weights govern execution: tracing the package's primitive operations may exceed the budget, while the clauses supply candidate rules. If no exact answer is available, the class is idealized only when the composed rules meet the declared tolerance; otherwise it is opaque.
- **Composition gap:** unit meanings come from the governing reference itself, as in a 5M-line codebase, yet composing them for a global invariant exceeds the budget.

Neither gap removes the underlying rules. Either can prevent an inspector from settling the question with them within budget; an independent part's rule or a checked proxy may still settle it.

---

## 3. What each class tells the evaluator to do

| Governing reference \ Decomposition class for Q, B | **Exact** | **Idealized** | **Opaque** |
|---|---|---|---|
| **Reference-governed** *(specification or adopted implementation)* | Answer from the artifact, reference, or checked proxy | Probe parts and composed interfaces to bound exceptions, then compose | Gather evidence about the whole, by probing where access allows: a reference exists, but no affordable decomposition answers Q |
| **No governing reference** *(interpreted)* | Where warranted rules settle the question within budget, for example a checked bound on a decoder's output alphabet. What the text permits is read from settled clauses and is a separate question | Predict consumer behavior from text meanings within the probed bound | Probe the whole for behavior; mark unsettled text edge cases underspecified or ask the author |

With no governing reference, settled text fixes what is permitted. Consumer behavior is usually idealized at best, and probing a model cannot settle what an unpinned requirement permits. Exactness does not depend on adoption: an inspector can prove a bound on a fixed, inspectable consumer that nobody adopted as the standard. Adoption changes how a discrepancy is diagnosed and adds no evidence about the consumer. The opaque class under a governing reference is the second route to black-box behavioral probing: a reference exists, yet no available decomposition answers Q within B.

---

## 4. Boundary cases (for the reference-conformance hub)

### What changes the decomposition class?

- **Change the evidence, not the binary.** Does a stripped binary ever write outside its working directory? A purported source listing and clean test runs cannot establish that it never does. If no other affordable analysis settles the question, the case is opaque. A checked build tying the listing to the binary can change the verdict to exact *if* the source rules then settle the question within budget under the compiler's semantics. A decompiler alone supplies a candidate, not that guarantee. A checked certificate for one invocation can settle what happens on that input; neither that certificate nor a clean run rules out a write on another input.
- **Change the consumer, not the notation.** A validator can enforce an approval field in a YAML record. Give the same record to a model as instructions and the validator's guarantee no longer describes the consumer. To predict the model's behavior from the fields, one needs evidence about how it uses them together. A bounded rate of departures may warrant an idealized answer; legible fields alone do not.
- **Change the rule that executes.** Rewriting “require approval” as a mechanical check can make the presence of approval an exact condition for proceeding. It still does not establish that the approval was adequate. By contrast, adopting the same model and decoder as the [governing reference](./governing-reference.md) changes what counts as correct execution, not how the consumer executes. With the question and evidence unchanged, an idealized prediction remains idealized.
- **Change the cost of obtaining the rules.** Stripping source-level names can put a previously affordable analysis out of reach without changing behavior. A larger budget or a tool that recovers and verifies the relevant routines can restore an exact answer. Neither changes the verdict if the rules still leave the question open.

Each row states what must hold for the illustrated verdict. The form column describes the named part, not its serialization. The classes are final verdicts for assessed cases. If tests support an idealized answer and a specific affordable exact route remains unchecked, report both facts rather than assigning a final class.

| Operative artifact | Representational form | Governing reference | Decomposition class |
|---|---|---|---|
| Python validator or small script | `formal-symbolic` | Specification | Exact for a return-value question settled by the executed rule within budget |
| 5M-line coupled codebase | `formal-symbolic` | Specification | Opaque if no warranted rules settle a global question within budget; exact for a local question settled by a module rule |
| Stripped binary or flattened netlist | `formal-symbolic` | Specification | Opaque if neither the instructions nor a checked proxy settles the question and no bounded approximation suffices. Exact through the source where a checked build and the compiler semantics tie the two. Where the tie is only claimed, the source is an unverified candidate |
| Obfuscated circuit | `formal-symbolic` | Specification | Opaque if recovering or using warranted rules for the question exceeds the budget |
| Script under a legacy interpreter with no specification | `formal-symbolic` | Adopted implementation | Exact if the rule settles the question within budget |
| Python or YAML read by a model | `formal-symbolic` (mixed if values are prose) | None, or adopted implementation | Idealized if tests of the composed instructions bound departures within tolerance; syntax alone gives no verdict |
| 4-weight linear model under its runtime | `distributed-parametric`, with a readable role for each weight | Specification | Exact where the linear rule settles the question within budget |
| 70B checkpoint under its runtime | `distributed-parametric` | Specification | Opaque for a behavioral question when primitive rules cost too much to use and no warranted alternative answers it |
| Ordinary prompt read by whatever model runs | `natural-language` | None | Idealized where the composed instructions' departures are bounded for the use; a general instruction-following test leaves the reading a candidate. What the text permits is read directly |
| Three-line prompt under an adopted model package | `natural-language` | Adopted implementation | Adoption changes no verdict by itself. A zero-tolerance question needs an exact answer, possibly from the decoder; otherwise it is opaque |
| System of prompts with harness-enforced interfaces | `natural-language` parts, `formal-symbolic` harness | Parts: adopted implementation or none. Harness: specification | Exact for a constraint the harness enforces; idealized for a behavioral prediction only if departures measured across the interfaces fit the tolerance |
| Skill with schema-checked frontmatter and prose steps | Mixed | Frontmatter: specification. Body: none | Exact for an enforced schema constraint. Prose instructions need their own evidence about execution |
| Workflow engine step waiting on a human approval input | `formal-symbolic` | Specification | Exact. The human decision is a declared external selection |
| English instructions followed by a clerk, however precise the wording and however reliable the clerk | `natural-language` | None, or a specification | Idealized where the clerk's departures are bounded for the declared use. Without that bound the reading remains a candidate; an unexamined case has no verdict. Observed departures refute the claim that the clerk always follows those instructions. They do not rule out an exact answer to a narrower question. Changing the executor does not change the form. Rewriting the instructions for a mechanism produces a new artifact |
