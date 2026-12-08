---
description: "Conjectures that when dependencies found before inspection route through named interfaces with accurate summaries, unmodeled dependencies stay within tolerance; separates examined material from affordability and classifies opacity remedies."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, artifact-analysis]
---

# Pre-inspection dependency structure is conjectured to predict where local reading is accurate

This note makes a **universal conjecture**: when dependencies detectable before inspection under a fixed unit vocabulary (such as a static call graph or link graph) route through named interfaces and those interface summaries are accurate, no unmodeled dependency outside that graph changes the answer beyond the question's tolerance. Plain decomposability (zero cross-block dependencies needed for the question) is the empty-interface special case; **block-and-interface decomposition** covers both.

Separately from accuracy, a known partition gives an **examined-material identity**: the material an inspector reads equals the target block plus its interface summaries. Affordability depends on which budget binds. Under a working-set limit (how much an inspector can hold at once), verifying summaries block by block can make a question feasible even with no reuse. Under a total-effort budget measured against one full read, local inspection saves effort only when verified summaries are reused across questions rather than re-verified from scratch each time.

The structural idea comes from Herbert Simon's account of nearly decomposable dynamic systems, transferred here as this note's conjecture rather than Simon's claim. Because Simon's matrix measure and aggregation theorem do not transfer to static artifacts, this note reserves `near-decomposability` for Simon's own model and states local conditions explicitly ([a borrowed term's built-in hedge belongs in explicit claim conditions when its measure stays behind](./a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md)). Three adjacent claims live in companion notes: the [budget lemma and necessity conjecture](./an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md), the [explanation-length proxy](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md), and [why locating an intervention point does not establish safe repair](./locating-an-intervention-point-does-not-establish-safe-repair.md).

## The transfer from Simon's model

Simon's [Architecture of Complexity](../sources/herbert-simon-architecture-of-complexity.ingest.md) introduces nearly decomposable systems as a second approximation after perfectly separable systems, covering dynamic systems in which the interactions "among the subsystems are weak, but not negligible." ([Simon, 1962](../sources/herbert-simon-architecture-of-complexity.ingest.md), verbatim). Two propositions follow, quoted verbatim with the capture's typography: "( a ) in a nearly decomposable system, the shortrun behavior of each of the component subsystems is approximately independent of the short-run behavior of the other components; ( b ) in the long run, the behavior of any one of the components depends in only an aggregate way on the behavior of the other components." ([Simon, 1962](../sources/herbert-simon-architecture-of-complexity.ingest.md), verbatim).

In Simon's model, the antecedent — off-block entries in an interaction matrix bounded by a small ε — is measured independently of the dynamical behavior. Transferring that pattern to software, prompts, or KBs reads interaction as dependency between units (calls, citations, shared variables, or weights shared by two computations) and asks whether dependencies visible before inspection under a fixed unit vocabulary are the only ones that matter beyond tolerance.

Two structural patterns defeat local reading even when every individual unit is readable: dense coupling across the artifact, or a hub carrying unencapsulated shared state or broad cross-cutting side effects across blocks. By contrast, a shared routine with many callers behind a narrow, stable interface does not by itself defeat local reading. Which dependencies matter depends on the question and its tolerance: a partition that works for a control-flow question need not work for a data-ownership question or a stricter correctness check.

The conjecture is refuted by a specified artifact and question class where pre-inspection dependencies route through named interfaces with accurate summaries, yet an unmodeled cross-block interaction changes the answer beyond tolerance. Holding summary accuracy fixed blames the failure on the structural claim rather than on a bad summary. [Locating an intervention point does not establish safe repair](./locating-an-intervention-point-does-not-establish-safe-repair.md) illustrates how an interaction negligible for typical behavior can still violate a correctness invariant, so whether visible dependency graphs capture question-relative effects is the main question a worked case must test.

## A classification of opacity obstacles and predicted remedies

Applied to the three sources of [opacity](./symbolic-specification-does-not-guarantee-affordable-inspection.md), the block-and-interface framing classifies three obstacles to affordable local inspection:

- **Scale (known partition, still too expensive).** A block-and-interface decomposition is known, yet the target block exceeds the inspector's budget or a shared-state hub couples it to the rest. *Predicted remedy:* further hierarchical subdivision or tighter interface encapsulation.
- **Missing intermediate parts / the reference's form (partition unaligned or unknown).** The units exposed by the consumption path do not align with the question: runtime kernels and tensor operands expose numerical operations without supplying a readable instruction-level rule. A coarse semantic description of a prompt may still answer the question, as [the English approximation account](./english-can-approximate-a-model-defined-prompt-language.md) explains; opacity persists where that description fails tolerance and cannot be refined affordably. *Predicted remedy:* switch to a different unit vocabulary or consumption path (such as a semantic abstraction or mechanistic features).
- **Deliberate obfuscation (partition hidden or disrupted).** For transformations that raise cross-block coupling or strip interface names, local reading fails until the transformation is inverted or interfaces are recovered. Whether cryptographic obfuscation operates through decomposition at all remains open (see Open Questions).

Opacity's definition does not depend on this classification succeeding. Because the three mechanisms can coexist in one artifact, testing the remedy predictions requires isolating a single obstacle.

## Scope

- **Transfer status.** Simon's result is a theorem about linear dynamic systems described by a nearly decomposable interaction matrix. Reading interaction as dependency between an artifact's units is this note's transfer; it needs a worked case on a real codebase or KB dependency graph before entering any definition as more than a conjectured mechanism.
- **Structure versus cost.** Pre-inspection dependency structure is a property of the artifact under a unit vocabulary; opacity is a cost judgment on top of it, relative to the question, known partitions, summary verification, and budget. Composing a model from understood numerical operations does not by itself supply an affordable instruction-level description, and a coarse semantic decomposition may supply one without locating separate parameter blocks.

## Open Questions

- **Selection bias (statistical hypothesis).** Among artifacts that have been inspected successfully, does the share exhibiting pre-inspection block-and-interface structure overstate the share among all artifacts of that kind (refutable by a sample drawn without regard to inspection success)? And how much of any observed prevalence comes from *observation selection* versus *construction selection* (budget-bounded authors building artifacts they can inspect)? The two predict different outcomes for artifacts not authored piecewise, such as learned neural weights.
- **Obfuscation mechanisms by transformation class.** Under a fixed unit vocabulary, which observable change does a given obfuscation produce: (a) cross-block coupling in the dependency graph rises (for example, control-flow flattening into a central dispatcher); (b) the dependency graph stays intact while interface names or summaries are stripped (for example, identifier renaming); or (c) neither changes materially while inspection cost still rises (for example, cryptographic hardness)? Case (c) would establish a route to opacity that does not pass through decomposition; case (b) separates having a partition from retaining its summaries.
- **Worked case.** Test on a real codebase or KB dependency graph whether pre-inspection syntactic boundaries predict where accurate block-and-interface summaries keep answers within tolerance, and whether summary-verification costs amortize across questions.

---

Relevant Notes:

- [A borrowed term's built-in hedge belongs in explicit claim conditions when its measure stays behind](./a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md) — grounds: explains why this note keeps `near-decomposability` for Simon's model and states an independent pre-inspection structural criterion for local claims
- [An inspector reading less than an artifact needs non-reading warrant for the rest](./an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — extends: separates the analytic budget lemma from the deterministic necessity conjecture and probabilistic counterexamples
- [Comparing explanation lengths requires fixing the unit vocabulary first](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md) — extends: supplies the qualitative MDL explanation-length proxy and its fixed-vocabulary rule
- [Locating an intervention point does not establish safe repair](./locating-an-intervention-point-does-not-establish-safe-repair.md) — extends: applies question-relative tolerance from reading an artifact to checking whether a localized edit preserves required invariants
- [Symbolic specification does not guarantee affordable inspection](./symbolic-specification-does-not-guarantee-affordable-inspection.md) — grounds: defines the three mechanisms of opacity that this note classifies by block-and-interface obstacle and predicted remedy
- [Representational form](./definitions/representational-form.md) — defined-in: defines the opaque modifier and consumption-path localization
- [Localized retention pays when sparse changes have bounded impact in a matching decomposition](./localized-retention-pays-where-change-is-sparse-in-a-matching.md) — contrasts: change locality after Parnas against interaction locality inspired by Simon; its impact closure is an interaction condition stated in change terms
- [Simon, The Architecture of Complexity](../sources/herbert-simon-architecture-of-complexity.ingest.md) — abstracted-from: the matrix definition of near-decomposability and its two propositions, from which this transfer conjecture is drawn
