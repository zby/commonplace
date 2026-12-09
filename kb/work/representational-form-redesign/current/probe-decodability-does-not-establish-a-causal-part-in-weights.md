---
description: "Reading a concept from hidden states with a probe does not establish a local part rule; interventional replacement tests one variable's role on a stated input subset, leaving composition and permanent weight edits open."
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [learning-theory, artifact-analysis, evaluation]
---

# Probe decodability does not establish a causal part in weights

The `distributed-parametric` weights of a large trained model come with no task-level units in their notation ([representational form](./representational-form.md)). For a class-wide behavioral question, a checkpoint's operations and wiring may be too costly to trace. Its [decomposition class](./decomposition-class.md) is opaque if no other warranted rules answer the question within budget. Interfaces that the architecture specifies are the exception (see Scope). Any higher-level decomposition — whether a causal-abstraction alignment, a sparse-autoencoder dictionary, or a circuit account — must be constructed and validated against the network. Interpretability discussions routinely run four distinct claims together under "finding a representation": observational decodability, single-part interventional replacement, multi-part composition, and safe lasting parameter repair. Each of the first three requires stronger evidence than the one before it. The fourth is a separate question: showing that one edit preserves a stated invariant does not establish a multi-part account of forward behavior, and such an account does not show that an edit is safe.

## Four distinct claims about an internal state

[Geiger, Lu, Icard, and Potts (2021)](../../../sources/geiger-causal-abstractions-of-neural-networks.ingest.md) align hidden states of trained NLI classifiers (BERT and BiLSTM on the tree-structured MQNLI dataset) with variables of an explicit natural-logic causal model, where "interchange interventions are used to experimentally verify that the neural representations have the causal properties of their aligned variables." ([Geiger et al. 2021](../../../sources/geiger-causal-abstractions-of-neural-networks.ingest.md), verbatim). Comparing their probing baselines against their intervention results separates four rungs of warrant:

| Claim | Test required | Observed result on MQNLI | What it licenses for inspection |
|---|---|---|---|
| **1. Decodability** | Train a probe (plus control-task selectivity) to read variable $V$ from state $h$ | High probe accuracy and selectivity across nearly all tested locations | **No part rule.** Shows an external observer can recover $V$ from $h$, not what downstream layers do with $h$ |
| **2. Single-part causal role** | Substitute $h$ from input $e_j$ into run $e_i$ (and vice versa), including swaps predicted to flip the output | Only a small number of locations pass; strongest BERT location forms a 383-of-1,000 mutually compatible swap clique (7 in BiLSTM) | **Interventional evidence for a part's rule on the tested swaps** (idealized outside it only if an out-of-sample consequence bound is separately established) |
| **3. Multi-part composition** | Jointly intervene on multiple candidate variables across shared inputs and verify their composed rule | Not established by single-node tests: alignments were searched one non-leaf variable at a time, and separate cliques need not overlap on the same inputs | Evidence about composition, not just individual parts. An idealized answer requires a bound on the composed rules' exceptions within the question's tolerance |
| **4. Safe lasting edit** | Modify persistent parameters and check both targeted generalization and preservation of unrelated invariants | Not tested (interchange swaps alter one forward pass while leaving trained parameters untouched) | Required before predicting **what a permanent weight edit will do** ([locating an intervention point does not establish safe repair](../../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md)) |

For Rungs 1 and 2, the paper's contrast is direct: "Probes tell us that information about the relation between the aligned noun phrases is encoded in nearly all of the locations we considered, and using the selectivity metric does not result in any qualitative change. In contrast, our intervention heatmaps indicate only a small number of locations store this information in a causally relevant way." ([Geiger et al. 2021](../../../sources/geiger-causal-abstractions-of-neural-networks.ingest.md), verbatim). For the strongest BERT object-phrase alignment at layer 4 above `AdjObj`, "with 1000 examples sampled, we found a subset of 383 examples" forming a mutually compatible swap clique ([Geiger et al. 2021](../../../sources/geiger-causal-abstractions-of-neural-networks.ingest.md), verbatim).

## Why probing fails the part-rule test

A [recursive decomposition](./recursive-decomposition.md) assigns a part a local rule so an inspector can compose that rule with downstream rules to predict system behavior ([causal layer and claim modality jointly determine which tests bear](../../../theory/causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md)). Observational decodability sits at the wrong causal layer: residual streams and lower transformer layers preserve upstream token information that a probe can decode with near-perfect accuracy and high selectivity even at positions the network never consults when computing its decision.

Interventional replacement supplies the missing counterfactual test:

1. Name the candidate part and its proposed symbolic rule before running the swap.
2. Substitute the internal state across input pairs, requiring a subset where "if a clique has at least one impactful edge, that guarantees the high-level variable is being used." ([Geiger et al. 2021](../../../sources/geiger-causal-abstractions-of-neural-networks.ingest.md), verbatim) so trivial no-op agreement cannot pass.
3. Report the compatible input domain explicitly — distinguishing a post-hoc compatible clique (such as the 383-example subset, which proves existence on that subset rather than estimating a 38.3% out-of-sample success rate) from an out-of-sample exception bound on a deployment stream ([domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md)).

Even when a constructed dictionary clears Rungs 2 and 3 for predicting forward-pass behavior across an input class, Rung 4 remains a separate question: transient activation replacement does not test how gradient or rank-one weight updates alter off-target computations.

## Scope

This boundary applies whenever an inspector constructs higher-level units over `distributed-parametric` state after training and claims that a unit carries a causal role. A constructed decomposition that is proved equivalent to the original on its whole domain, such as a factoring of a small network's weight matrices, is exact for forward behavior and needs no intervention test. Architectures that install explicit symbolic bottlenecks or algebraic vector-binding interfaces by specification carry exact rules at those declared interfaces, though learned encoders feeding them remain subject to the same interventional check.

---

Relevant Notes:

- [decomposition class](./decomposition-class.md) — defined-in: for a class-wide behavioral question a large checkpoint is usually in the opaque class until constructed parts pass these tests
- [representational form](./representational-form.md) — defined-in: `distributed-parametric` notation usually comes with no task-level units
- [locating an intervention point does not establish safe repair](../../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md) — extends: separates Rung 2/3 forward-pass intervention handles from Rung 4 invariant preservation under lasting edits
- [causal layer and claim modality jointly determine which tests bear](../../../theory/causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md) — grounds: observational probe accuracy cannot establish interventional part rules without identifying assumptions or direct interventions
- [domain pricing routes an exception to idealization assessment but does not decide it](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md) — grounds: an idealized weight decomposition needs a declared use, out-of-sample consequence bound, and explanatory dominance beyond a post-hoc clique
- [Geiger et al., Causal Abstractions of Neural Networks (2021)](../../../sources/geiger-causal-abstractions-of-neural-networks.ingest.md) — abstracted-from: supplies the probe-versus-interchange-intervention contrast and clique criterion on MQNLI classifiers
