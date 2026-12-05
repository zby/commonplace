---
description: "Finding an interpretable feature or editable unit provides an intervention target without establishing that an edit preserves required invariants; separates fault localization from repair verification."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, artifact-analysis]
connected: "2026-12-05"
---

# Locating an intervention point does not establish safe repair

Locating a unit that influences a behavior — whether an interpretable activation feature in a neural model, a weight matrix storing a factual association, or an editable routine in code — supplies a target for intervention. It does not establish that modifying that unit preserves the invariants the rest of the system relies on. An interaction whose effect stays within tolerance for predicting typical behavior can still exceed the tolerance of a correctness check and break a required invariant.

## Mechanistic interpretability cases

Mechanistic interpretability searches for localized units where none are exposed under the model's normal execution path. [Templeton and co-authors](../sources/scaling-monosemanticity-claude-3-sonnet.ingest.md) train sparse autoencoders on middle-layer activations of Claude 3 Sonnet and test discovered features by clamping them during inference. Clamping the Golden Gate Bridge feature to ten times its maximum activation steers behavior consistently with the feature's label: "In this example, the model starts to self-identify as the Golden Gate Bridge!" ([Templeton et al., 2024](../sources/scaling-monosemanticity-claude-3-sonnet.ingest.md), verbatim).

Under the instrumented path that addresses those features, activations are partially localized for the behaviors the dictionary covers, while the weights are not edited and remain distributed-parametric under the interpreter path. The authors explicitly report partial coverage: "we could only find features corresponding to about 60% of the boroughs in the 34M SAE." ([Templeton et al., 2024](../sources/scaling-monosemanticity-claude-3-sonnet.ingest.md), verbatim), calling the extracted set "an incomplete description of the model’s internal representations." ([Templeton et al., 2024](../sources/scaling-monosemanticity-claude-3-sonnet.ingest.md), verbatim). Steering demonstrates thematic behavioral influence; it does not bound omitted interactions or, without a stated requirement, certify that an edit preserves system invariants.

[ROME](../sources/rome-locating-and-editing-factual-associations-in-gpt.ingest.md) makes a parallel move directly on weights. As the captured abstract-level summary reports, the study provides evidence that "factual associations correspond to localized, directly-editable computations." ([ROME ingest](../sources/rome-locating-and-editing-factual-associations-in-gpt.ingest.md), verbatim) and tests rank-one feed-forward updates for both specificity and generalization on counterfactual assertions. Even when a single factual edit reaches targeted paraphrases while leaving tested counterfactual neighbors intact, establishing that it preserves broader behavioral or logical invariants requires checking effects beyond the intervention site.

## Consequence for addressable theories

The same separation holds for symbolic and natural-language artifacts, independently of neural interpretability. In an [addressable theory](./definitions/addressable-theory.md), parts can be inspected and revised individually. Locating a candidate fault and verifying that repairing it preserves required invariants are separate achievements:

- **Broad dependency footprint without broken interfaces.** Consider a shared conversion routine that adds one where its stated rule requires adding two. An execution trace can pinpoint that routine as the repair candidate even when many callers depend on it. Repairing it still requires checking affected callers, though having many callers establishes a broad dependency footprint rather than, by itself, cross-block effects beyond tolerance.
- **Rare-path drift breaking a strict invariant.** Suppose a shared rounding or caching helper produces rare edge-case drift that stays well within tolerance when predicting typical output distributions, yet violates an exact conservation or uniqueness invariant relied on by a downstream caller. A summary accurate enough for typical behavior misses the invariant failure.
- **Separate editability with direct coupling.** Consider the explicitly stated equations `x = y + 1` and `y = 2x`. Each equation is separately addressable and editable, yet changing either alters both variables. Separate editability does not imply independent consequences.

To decide whether a partition supports safe local repair, an inspector must verify that the partition's interface summaries actually capture the dependencies relevant to the invariants the repair must preserve. Cross-block dependencies that summarize within the test's tolerance may allow checking an edit within one block and its interfaces, whereas establishing that the summaries cover those invariants is part of the verification work.

## Scope

- The mechanistic interpretability citations are qualifying empirical cases from single-layer SAE feature steering (Claude 3 Sonnet) and an abstract-level capture of single-edit factual association updates (GPT-2 XL / GPT-J). The separation between locating an intervention point and verifying invariant preservation does not depend on neural substrates; the symbolic examples above witness it directly.
- This note addresses post-edit invariant verification, not how to choose unit boundaries in advance to keep edits sparse (see [localized retention pays when sparse changes have bounded impact in a matching decomposition](./localized-retention-pays-where-change-is-sparse-in-a-matching.md)).

---

Relevant Notes:

- [Addressable theory](./definitions/addressable-theory.md) — defined-in: the graded property exposing individually inspectable and revisable parts, separate from the cost of verifying a repair's effects
- [Representational form](./definitions/representational-form.md) — defined-in: defines `distributed-parametric` and consumption paths behind the SAE activation path versus ordinary interpreter-path weights distinction
- [Pre-inspection dependency structure is conjectured to predict where local reading is accurate](./pre-inspection-dependency-structure-predicts-accurate-local-reading.md) — extends: applies the question-relative tolerance test from reading an artifact to checking whether an edit preserves required invariants
- [An inspector reading less than an artifact needs non-reading warrant for the rest](./an-inspector-reading-less-than-an-artifact-needs-non-reading-warrant.md) — extends: when a repair's dependency footprint exceeds the checker's reading budget, unread callers need non-reading warrant; verified interface summaries are one candidate warrant
- [Explicit retention provides direct targets for selective revision](./only-explicit-retention-is-durable-writable-and-addressable.md) — grounds: cross-substrate operation profile separating edit handles from collateral-effect verification
- [The readable-artifact loop is the tractable unit for continual learning](./readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) — extends: develops the localization-versus-verification split into the continual-learning validation-radius criterion
- [Localized retention pays when sparse changes have bounded impact in a matching decomposition](./localized-retention-pays-where-change-is-sparse-in-a-matching.md) — contrasts: matching unit boundaries to sparse change topology (Parnas) against separating fault localization from invariant-preservation verification after an edit
- [Credit assignment without a chain rule is a debugging problem over an interdependent store](./credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) — contrasts: backward suspect-narrowing over interdependent stores against forward invariant verification once a candidate edit site is located
- [Revision guided by rationale needs faithfulness, not just legibility](./revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md) — contrasts: pre-edit fault-localization error from unfaithful rationales against post-edit invariant failure even at a genuine intervention site
- [Templeton et al., Scaling Monosemanticity](../sources/scaling-monosemanticity-claude-3-sonnet.ingest.md) — evidenced-by: qualifying case showing SAE feature steering yields thematic behavioral influence under partial coverage (~60% of London boroughs in the 34M SAE)
- [ROME](../sources/rome-locating-and-editing-factual-associations-in-gpt.ingest.md) — evidenced-by: qualifying case (abstract-level capture) showing localized rank-one weight edits achieve counterfactual specificity and generalization on single factual associations
