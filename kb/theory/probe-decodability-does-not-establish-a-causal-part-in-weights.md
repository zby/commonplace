---
description: "Reading a concept from hidden states with a probe does not establish a local part rule; interventional replacement tests one variable's role on a stated input subset, leaving composition and permanent weight edits open."
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [learning-theory, artifact-analysis, evaluation]
---

# Probe decodability does not establish a causal part in weights

When a trained model uses weights in combination without a stated unit for the task distinction at issue, their [representational form](./definitions/representational-form.md) is `distributed-parametric` on that path. If tracing the primitive operations and wiring exceeds the budget for a class-wide behavioral question, a higher-level decomposition—such as a causal-abstraction alignment, sparse-autoencoder dictionary, or circuit account—may offer another route. To assess [decomposition-based answerability](./definitions/decomposition-based-answerability.md), ask what the inspector can derive from the parts within budget. The case is opaque only if assessment finds neither an exact answer nor one that meets the stated exception tolerance.

Interpretability discussions routinely run four distinct claims together under "finding a representation": observational decodability, single-part interventional replacement, multi-part composition, and safe lasting parameter repair. Each of the first three requires stronger evidence than the one before it. The fourth is a separate question: showing that one edit preserves a stated invariant does not establish a multi-part account of forward behavior, and a forward-behavior account does not show that a permanent weight edit is safe.

## Four distinct claims about an internal state

[Geiger, Lu, Icard, and Potts (2021)](../sources/geiger-causal-abstractions-of-neural-networks.ingest.md) align hidden states of trained NLI classifiers (BERT and BiLSTM on the tree-structured MQNLI dataset) with variables of an explicit natural-logic causal model, where "interchange interventions are used to experimentally verify that the neural representations have the causal properties of their aligned variables." ([Geiger et al. 2021](../sources/geiger-causal-abstractions-of-neural-networks.ingest.md), verbatim). Comparing their probing baselines against their intervention results separates four rungs of warrant:

| Claim | Test required | Observed result on MQNLI | What it licenses for inspection |
|---|---|---|---|
| **1. Decodability** | Train a probe (plus control-task selectivity) to read variable $V$ from state $h$ | High probe accuracy and selectivity across nearly all tested locations | **No part rule.** Shows an external observer can recover $V$ from $h$, not what downstream layers do with $h$ |
| **2. Single-part causal role** | Substitute $h$ from input $e_j$ into run $e_i$ (and vice versa), including swaps predicted to flip the output | Only a small number of locations pass; strongest BERT location forms a 383-of-1,000 mutually compatible swap clique (7 in BiLSTM) | **Interventional evidence for a part's rule on the tested swaps**, not an idealized answer for a broader domain without a warranted exception bound |
| **3. Multi-part composition** | Jointly intervene on multiple candidate variables across shared inputs and verify their composed rule | Not established by single-node tests: alignments were searched one non-leaf variable at a time, and separate cliques need not overlap on the same inputs | Evidence about composition, not just individual parts. An idealized answer requires a bound on the composed rules' exceptions within the question's tolerance |
| **4. Safe lasting edit** | Modify persistent parameters and check both targeted generalization and preservation of unrelated invariants | Not tested (interchange swaps alter one forward pass while leaving trained parameters untouched) | Required before predicting **what a permanent weight edit will do** ([locating an intervention point does not establish safe repair](./locating-an-intervention-point-does-not-establish-safe-repair.md)) |

For Rungs 1 and 2, the paper's contrast is direct: "Probes tell us that information about the relation between the aligned noun phrases is encoded in nearly all of the locations we considered, and using the selectivity metric does not result in any qualitative change. In contrast, our intervention heatmaps indicate only a small number of locations store this information in a causally relevant way." ([Geiger et al. 2021](../sources/geiger-causal-abstractions-of-neural-networks.ingest.md), verbatim). For the strongest BERT object-phrase alignment at layer 4 above `AdjObj`, "with 1000 examples sampled, we found a subset of 383 examples" forming a mutually compatible swap clique ([Geiger et al. 2021](../sources/geiger-causal-abstractions-of-neural-networks.ingest.md), verbatim).

## Why probing fails the part-rule test

A [recursive decomposition](./definitions/recursive-decomposition.md) describes what each part does and how the parts combine, so an inspector can derive system behavior from them ([causal layer and claim modality jointly determine which tests bear](./causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md)). Observational decodability sits at the wrong causal layer: residual streams and lower transformer layers preserve upstream token information that a probe can decode with near-perfect accuracy and high selectivity even at positions the network never consults when computing its decision.

Interventional replacement supplies the missing counterfactual test:

1. Name the proposed part and its rule before running the swap.
2. Substitute the internal state across input pairs, requiring a subset where "if a clique has at least one impactful edge, that guarantees the high-level variable is being used." ([Geiger et al. 2021](../sources/geiger-causal-abstractions-of-neural-networks.ingest.md), verbatim) so trivial no-op agreement cannot pass.
3. Report the compatible input domain explicitly — distinguishing a post-hoc compatible clique (such as the 383-example subset, which proves existence on that subset rather than estimating a 38.3% out-of-sample success rate) from an out-of-sample exception bound on a deployment stream ([domain pricing routes an exception to idealization assessment but does not decide it](./domain-pricing-routes-an-exception-to-idealization-assessment.md)).

Even when a constructed dictionary clears Rungs 2 and 3 for predicting forward-pass behavior across an input class, Rung 4 remains a separate question: transient activation replacement does not test how gradient or rank-one weight updates alter off-target computations.

## Scope

This boundary applies whenever an inspector constructs higher-level units over `distributed-parametric` state after training and claims that a unit carries a causal role. A constructed decomposition proved equivalent to the original on its whole domain, such as a factoring of a small network's weight matrices, is exact for forward behavior and needs no intervention test. That grade does not by itself show that the decomposition answers a given question within budget. A mechanically applied rule at an explicit bottleneck or algebraic vector-binding interface can supply an exact rule for that interface without establishing how learned encoders feeding it behave.

---

Relevant Notes:

- [decomposition-based answerability](./definitions/decomposition-based-answerability.md) — defined-in: a verdict depends on what the warranted rules can establish for a particular question within budget
- [representational form](./definitions/representational-form.md) — defined-in: `distributed-parametric` use combines parameters without a stated unit for the distinction at issue
- [locating an intervention point does not establish safe repair](./locating-an-intervention-point-does-not-establish-safe-repair.md) — extends: separates Rung 2/3 forward-pass intervention handles from Rung 4 invariant preservation under lasting edits
- [causal layer and claim modality jointly determine which tests bear](./causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md) — grounds: observational probe accuracy cannot establish interventional part rules without identifying assumptions or direct interventions
- [domain pricing routes an exception to idealization assessment but does not decide it](./domain-pricing-routes-an-exception-to-idealization-assessment.md) — grounds: an idealized weight decomposition needs a declared use, out-of-sample consequence bound, and explanatory dominance beyond a post-hoc clique
- [Geiger et al., Causal Abstractions of Neural Networks (2021)](../sources/geiger-causal-abstractions-of-neural-networks.ingest.md) — abstracted-from: supplies the probe-versus-interchange-intervention contrast and clique criterion on MQNLI classifiers
