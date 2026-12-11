---
description: "Why fixed elementary rules leave class-wide invariants, fault localization, and edit bounds opaque under scale, missing intermediate parts, or obfuscation, and what black-box probing can still warrant."
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [learning-theory, artifact-analysis]
---

# Symbolic specification does not guarantee affordable inspection

A [governing reference](./definitions/governing-reference.md) fixes which executions conform. It does not fix the [notation](./definitions/representational-form.md) or guarantee that a reviewer can afford to derive what the rules imply across cases.

A case is **opaque** when the inspector cannot derive an exact or sufficiently accurate answer from warranted rules within budget. This verdict about [decomposition-based answerability](./definitions/decomposition-based-answerability.md) differs from **black-box** access: an inspector may possess every byte of the code and still lack an affordable derivation. Conversely, an inspector without the source may have a checked certificate that settles a particular property. Observing an output can answer what happened without establishing a rule.

## Inspection versus single-input execution

The inspection that opacity blocks is deriving a warranted answer from the artifact's description and applicable rules (or from a checked proxy such as a proof certificate or sound abstraction tied to them, as in [an inspector reading less than an artifact needs non-reading warrant for the rest](./an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md)), rather than executing the artifact on concrete inputs as a black box. A [sound abstraction](./sound-abstractions-withhold-answers-while-idealizations-accept-errors.md) can establish an exact exclusion or withhold an answer. Silence is not evidence that exceptions fall within tolerance.

If the only question is what an artifact outputs on one concrete input, inspection is unnecessary: running a Python function once and running one forward pass of a fixed LLM are both affordable. Inspection becomes load-bearing when the question spans more cases than the budget can run:

- **Class-wide invariants:** establishing that a property (such as valid JSON output or absence of secret leakage) holds across an entire input domain rather than on sampled trials.
- **Fault localization:** identifying which commitment inside the artifact produced an unwanted outcome so a repair has a target.
- **Bounded-radius edit prediction:** establishing what a proposed edit changes and which invariants elsewhere remain intact without re-probing the entire behavior surface, since [locating an intervention point does not establish safe repair](./locating-an-intervention-point-does-not-establish-safe-repair.md).

An artifact can therefore be affordable to inspect for one local question and opaque for another. Three mechanisms show how a complete symbolic specification can still block affordable inspection.

## Mechanisms of opacity

### Scale

Reading each unit need not make an aggregate affordable to inspect. A program's statements can be readable against its language reference while tracing their combined interactions exceeds the inspector's budget. A natural-language KB can likewise exceed the budget for reading all relevant claims and dependencies. Search, modularity, diffing, and retrieval extend affordable inspection, whereas dense coupling can defeat local reasoning even when every individual unit is clear. There is no single size threshold at which every question about an artifact becomes opaque.

A candidate inspiration for when local inspection stays accurate on a large artifact is [Simon's](../sources/herbert-simon-architecture-of-complexity.ingest.md) near-decomposability for linear dynamic systems. The transfer from dynamic interaction matrices to static artifact dependencies is developed as a conjecture in [Pre-inspection dependency structure is conjectured to predict where local reading is accurate](./pre-inspection-dependency-structure-predicts-accurate-local-reading.md), which states local conditions in terms of **block-and-interface decomposition** (reserving `near-decomposability` for Simon's model) and separates working-set feasibility from summary-reuse savings. Dense cross-cutting dependencies and unencapsulated shared-state hubs defeat that local route.

### Missing intermediate parts

A reference can specify every elementary operation and thereby determine whole-system behavior while exposing no **intermediate parts** between those elementary operations and the whole on the consumption path where the question is asked.

In a neural network the operations, weights and wiring can specify the forward computation exactly. That does not identify a compact rule for how rewording “summarize” will affect outputs. Source code may expose functions and interfaces that support such a derivation; a stripped executable need not retain them. Neither the presence of code nor the absence of source settles the cost for every question.

To give a bounded inspector a shortcut over single-input execution or gate-by-gate tracing, intermediate parts must satisfy three conditions for the question and tolerance:

1. **Compression across inputs through reuse rather than case listing.** Relative to a fixed constituent vocabulary ([comparing explanation lengths requires fixing the unit vocabulary first](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md)), an unfactored mapping from inputs to behaviors acts like a lookup table that "does not leverage the internal structure (i.e., words and their ordering) in the sentence to achieve a more compressed mapping. The resulting description length of f would be equal to the size of the lookup table, which would grow exponentially with the sentence size." ([Elmoznino et al., 2024](../sources/complexity-based-theory-of-compositionality.ingest.md), verbatim). Reusable parts compress behavior across combinations — as in computer programs where "Modular functions therefore tend to have far lower complexity because the modules only need to be defined once, but can then be reused many times inside the function." ([Elmoznino et al., 2024](../sources/complexity-based-theory-of-compositionality.ingest.md), verbatim), or under systematic input edits where "The difference in the function’s behaviour for two different inputs, w and g(w), can therefore be compactly described by a single vector, whereas in the general non-equivariant case the change in the function’s behaviour can be arbitrarily complex." ([Elmoznino et al., 2024](../sources/complexity-based-theory-of-compositionality.ingest.md), verbatim).
2. **Interface-bounded local reading.** Global compression alone does not guarantee local inspectability if parts remain tightly entangled. Transferring compositionality to bounded inspection requires that, for the question's tolerance, other parts enter a local derivation through compact, accurate interface summaries rather than joint re-evaluation ([pre-inspection dependency structure](./pre-inspection-dependency-structure-predicts-accurate-local-reading.md)).
3. **Exposure on an accessible consumption path.** Elmoznino and co-authors define intrinsic compositionality in principle — "Compositional representations are those that are compressible in principle as simple functions of constituent parts, regardless of whether or not we know what that optimal compression scheme is." ([Elmoznino et al., 2024](../sources/complexity-based-theory-of-compositionality.ingest.md), verbatim) — while noting that recovering optimal intrinsic parts from raw representations is uncomputable: "Like Kolmogorov complexity, then, C(Z) is intractable to compute because it requires an exponentially-large search over all possible tuples (pw , W, f )." ([Elmoznino et al., 2024](../sources/complexity-based-theory-of-compositionality.ingest.md), verbatim). For bounded inspection — our transfer, not the paper's — parts that exist only behind an intractable recovery search provide no affordable shortcut unless a path exposes and checks them.

Under an adopted LLM package, a prompt's English clauses do expose localized semantic responsibilities, but using those clauses to predict behavior requires evidence that their combined departures fit the tolerance ([English can approximate a model-defined prompt language](./english-can-approximate-a-model-defined-prompt-language.md)). Extracted mechanistic features such as sparse autoencoders expose partial activation units on an instrumented path without bounding omitted interactions or certifying invariant preservation ([locating an intervention point does not establish safe repair](./locating-an-intervention-point-does-not-establish-safe-repair.md)). Knowing which clause to edit need not bound the effects of that edit.

### Checked source for a stripped binary

Does a stripped binary ever write outside its working directory? Clean test runs do not establish that it never does. A readable listing claimed to be its source has a different gap: even a proof about the listing need not apply to this binary. If a checked build ties the listing to the binary under the relevant compiler and runtime semantics, an inspector can use the proof. The build check establishes the connection, not the safety property. What changed is the evidence available to the inspector, not the binary's behavior.

### Deliberate obfuscation

A transformation can obstruct inspection without changing the function a program computes. Cryptographic definitions make particular hiding goals precise without equating every hiding goal with practical unreadability.

[Barak and co-authors](../sources/on-the-impossibility-of-obfuscating-programs.ingest.md), Definition 2.2, define a virtual black-box goal: efficient computation from the obfuscated circuit should reveal no more than efficient computation with oracle access to its input–output behavior. Their Theorem 3.11 shows, assuming one-way functions, contrived circuit families whose source can be reconstructed from any equivalent circuit but not from black-box access: a program is a description on which further computations can operate, whereas oracle access need not provide an equivalent opportunity. Their counterexamples rule out a general virtual black-box obfuscator, not obfuscation of every useful program.

A weaker goal is indistinguishability obfuscation: obfuscations of equivalent, same-size circuits are computationally indistinguishable. [Jain, Lin and Sahai](../sources/indistinguishability-obfuscation-well-founded-assumptions.ingest.md), Theorem 1.1, construct it for polynomial-size circuits under stated sub-exponential security assumptions on SXDH, LWE, LPN, and an NC0 pseudorandom generator. Read with their Definition 2.2 and Barak's Definition 7.1, this hides which equivalent circuit was supplied, not everything about the function it computes. Symbolic form guarantees neither readability nor successful hiding.

## What opacity changes

Keep three questions separate:

1. Did execution conform to the reference?
2. What behavior does the reference specify, including permitted variation and failure outputs?
3. Does that behavior satisfy the requirement?

For an adopted frozen package, an undesirable conforming output is an inadequacy against the requirement, not a defect in the reference or an execution failure. Adoption fixes what counts as conforming without making adequacy cheap to establish.

When opacity blocks white-box inspection — and no checked proxy or sublinear randomized check covers the question ([an inspector reading less than an artifact needs non-reading warrant for the rest](./an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md)) — evaluation must fall back on **unverified coarse approximations** ([English can approximate a model-defined prompt language](./english-can-approximate-a-model-defined-prompt-language.md)), **explicitly retained uncertainty**, or **black-box behavioral probing** — treating an engineered symbolic artifact by the methods of empirical testing rather than rule inspection. Behavioral probing yields only three bounded warrants:

- **Distribution-free refutation of universal claims.** One checkable counterexample refutes a universal behavioral claim without needing a probability distribution over inputs, blaming the claim together with its execution conditions. Where the reference declares stochastic decoding, a single sampled output may reflect permitted variation rather than a refuter of a distributional property ([execution indeterminism is a property of the sampling process](./execution-indeterminism-is-a-property-of-the-sampling-process.md)).
- **Stream-bound prevalence.** Over unbounded discrete input domains (such as prompts or arbitrary strings) no uniform probability distribution exists, and even over finite domains no deployment-independent input distribution exists. Sampled accuracy (such as "80% correct") belongs to the pair of artifact and named request stream or synthetic test distribution; concentration bounds hold only while future inputs draw from that stationary distribution and lose warrant under distribution shift.
- **Contrast-grain causal discrimination, not internal mechanism verification.** Passive accuracy slices (such as high accuracy on "simple" questions and low accuracy on "hard" ones) constrain interventional claims only up to consistency bounds ([causal layer and claim modality jointly determine which tests bear](./causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md)), leaving correlated factors bundled inside "difficulty" — compositional depth, input length, rare phrasing, memory load — confounded. Controlled input interventions that vary one factor while holding specified rivals fixed can refute competing behavioral explanations and corroborate a surviving coarse account at no finer grain than the independently varied contrast ([an experiment identifies only the contrast it actually runs](./an-experiment-identifies-only-the-contrast-it-actually-runs.md); [competing causal theories can guide distinguishing experiments](./competing-causal-theories-can-guide-distinguishing-experiments.md)). Because probes intervene on inputs rather than internal rules, distinct gate-level computations can agree across the tested grid and diverge outside it, whereas inspecting intermediate parts in a programming language reads the governing branch directly.

## Scope

- **Relative judgment and non-exhaustive mechanisms.** Opacity is relative to a behavioral question or edit, a consumption path, available tools and proxies, tolerance, and an acceptable budget. Scale, missing intermediate parts, and deliberate obfuscation are non-exhaustive mechanisms that can coexist in one artifact. No universal ordering of representational forms by inspection cost follows, and not every question about an adopted model or large codebase is opaque.
- **Source transfers.** Elmoznino and co-authors formalize in-principle Kolmogorov compositionality for representation decoding rather than search or verification effort; adding interface-bounded local reading and path exposure is this note's transfer to bounded inspection. The cryptographic obfuscation results bound formal computational indistinguishability against polynomial-time adversaries rather than human readability thresholds.

---

Relevant Notes:

- [Representational form](./definitions/representational-form.md) — defined-in: notation identifies units to inspect, not the cost of deriving their consequences
- [A governing reference fixes conformance, not notation](./a-governing-reference-fixes-conformance-not-notation.md) — grounds: adoption fixes conformance to a reference without supplying an affordable reading route
- [Axes of artifact analysis](./axes-of-artifact-analysis.md) — grounds: representational form and consumption path fix what an inspector examines
- [Inspectable artifact, not supervision, defeats the blackbox problem](./inspectable-artifact-not-supervision-defeats-the-blackbox-problem.md) — contrasts: readable code offers an inspection opportunity through intermediate rules, not a guarantee for every question and budget
- [Pre-inspection dependency structure is conjectured to predict where local reading is accurate](./pre-inspection-dependency-structure-predicts-accurate-local-reading.md) — mechanism: develops the block-and-interface conjecture and classifies remedies across scale, missing aligned parts, and obfuscation
- [An inspector reading less than an artifact needs non-reading warrant for the rest](./an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — extends: separates the analytic budget lemma, checked proxies, and probabilistic spot-checks from deterministic block-and-interface necessity
- [Comparing explanation lengths requires fixing the unit vocabulary first](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md) — extends: fixes the constituent unit vocabulary required before comparing lookup-table and reusable-part explanation lengths
- [English can approximate a model-defined prompt language](./english-can-approximate-a-model-defined-prompt-language.md) — extends: treats prompt clauses as a coarse empirical approximation where reference-governed intermediate parts are absent
- [Locating an intervention point does not establish safe repair](./locating-an-intervention-point-does-not-establish-safe-repair.md) — extends: separates finding a behavioral handle or feature from verifying invariant preservation across the rest of the system
- [Causal layer and claim modality jointly determine which tests bear](./causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md) — grounds: bounds what passive accuracy slices can establish about interventional failure mechanisms
- [An experiment identifies only the contrast it actually runs](./an-experiment-identifies-only-the-contrast-it-actually-runs.md) — grounds: bounds controlled behavioral probing to the treatment grain of the independently varied input contrast
- [Simon, The Architecture of Complexity](../sources/herbert-simon-architecture-of-complexity.ingest.md) — abstracted-from: near-decomposability for dynamic systems as the structural inspiration for scale-bounded local inspection
- [Elmoznino et al., A Complexity-Based Theory of Compositionality](../sources/complexity-based-theory-of-compositionality.ingest.md) — abstracted-from: supplies the lookup-table exponential cost, modular reuse, equivariance, and intrinsic-intractability premises transferred here to intermediate parts
- [On the impossibility of obfuscating programs](../sources/on-the-impossibility-of-obfuscating-programs.ingest.md) — evidenced-by: bounds the hiding claim; circuit descriptions can reveal more than black-box oracle access, ruling out general virtual black-box obfuscation
- [Indistinguishability obfuscation from well-founded assumptions](../sources/indistinguishability-obfuscation-well-founded-assumptions.ingest.md) — evidenced-by: bounds deliberate hiding to computational indistinguishability among equivalent same-size circuits under the stated assumptions
