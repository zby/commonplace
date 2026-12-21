---
description: "A symmetry argument bounds when neuron states can merge. It separates constraints on direct learning updates from changes in measured shape or evidence of improved performance."
source: https://arxiv.org/abs/2510.02670
captured: "2026-12-21"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 0f53b81267dfe0f088ab19417eb7ae2bff33e980dd247a67804f4d5831087193
ingested: "2026-12-21"
type: types/ingest-report.md
domains: [permutation-equivariance, neuron-topology, learning-rate, Betti-numbers]
tags: [learning-theory]
learning_claims: true
---

# Ingest: Topological Invariance and Breakdown in Learning

## Classification

[This arXiv preprint](https://arxiv.org/abs/2510.02670) (v1, October 2025) presents proofs and small-network illustrations. Yongyi Yang, Tomaso Poggio, Isaac Chuang and Liu Ziyin list affiliations with the University of Michigan, MIT and NTT Research.

## Summary

What can training change about a set of neurons? The authors treat neurons as blocks of state that can trade places without changing the update except to swap the corresponding outputs. Identical blocks then stay identical. If the update direction is also K-Lipschitz, a step of size η with ηK < 1 preserves the topology of the set of blocks even as their distances change. At or above that bound distinct blocks may merge, but need not. In two-layer sigmoid networks with deliberately structured initial neuron positions, the authors report more pronounced changes in point-cloud shape at large steps. On MNIST even small-step Adam eventually changes the measured shape. The proposed progression from optimization to simplification is a hypothesis, not a consequence of the bound.

## Contribution assessment (our opinion)

The strongest advance over the empirical shape studies discussed in the paper seems to be a way to rule out exact mergers without solving the training dynamics. Comparing a configuration with a copy that swaps just two neurons turns a bound on the whole update into a bound on that pair. This is useful across models that meet the assumptions. Its significance for predicting a phase transition is less clear: geometric distortion alone can change the experimental readout, even when the theorem holds.

## Quotes

No source quotes have been retained yet.

## Connections Found

This paper offers a comparison for [Unexpected Benefits of Self-Modeling in Neural Systems](./unexpected-benefits-self-modeling-neural-systems.ingest.md). That study adds an activation-prediction objective and reports narrower output-weight distributions and lower complexity estimates. Here the authors vary step size within two-layer networks and track the shape of neuron states. Neither measurement establishes that the other study's form of simplification occurred. The topology here concerns a set of vectors, not links between KB artifacts.

## Learning Claims (our opinion)

For two neurons at distance d, the swap argument bounds their next distance between (1 − ηK)d and (1 + ηK)d. The lower bound prevents a merger when positive. Equivariance alone prevents an exact merger from reversing under subsequent equivariant steps. Which state counts matters: for Adam the authors group each neuron's weights with its first and second moment estimates. Equal weights can still have different update histories and move apart.

This sharpens the question of what a direct update can reach. A restriction on parameter trajectories does not show that a needed input–output mapping is unreachable: other configurations might implement it. The experiments vary training settings, not whether the supplied architecture can express a missing correction.

Under the [four conditions for criticism of stated theories](../theory/definitions/theory-builder.md), the training loop identifies numerical blocks but shows no localized claim that a block states. Prediction uses those weights, not the meaning of a stated claim. Loss gradients assign numerical error without offering a criticism of what a claim says. Each step retains updated state for the next, but no result of content-directed criticism passes between steps. The researchers' own hypotheses and tests are outside that loop.

The reported task performance supports learning within a run: retained updates change later predictions. Reported MNIST test accuracy suggests useful classification even at small steps, but does not show that a change in topology improves later predictions. Transfer of retained changes across runs or problems was not tested.

## Extractable Value

1. **Check equality of the state that drives the next update.** Adam supplies a concrete case where comparing weights alone misses retained history. A claim that two units can never diverge needs both equality of the relevant state and a rule that treats equal units alike. [just-a-reference]
2. **Distinguish a forbidden transition from a measured change in shape.** The pairwise bound rules out exact mergers under specified conditions. The MNIST neighborhood counts can change without a merger, so they cannot by themselves identify when that restriction stops holding. [just-a-reference]

## Limitations (our opinion)

A finite set of distinct vectors has discrete topology. The MNIST experiment instead counts components, loops and voids after defining neighbors at one quarter of the current point-cloud diameter (Appendix C.2). Uneven stretching can move pairs across that cutoff without identifying any points. The experiment therefore does not establish exact mergers or a resulting loss of expressive capacity.

Theorem 1 guarantees a continuous map onto the next set and, for a compact starting set, a quotient map. Both allow an invertible map. For example, the equivariant direction U(X) = −KX at ηK = 2 simply reflects every point through the origin. Losing the positive lower bound does not predict when simplification starts.

For Adam, Proposition 3 establishes equivariance, not a Lipschitz bound for the joint weight-and-moment update. Appendix B tracks the largest eigenvalue of the loss Hessian. That local weight-space measurement does not establish the required bound on the joint update, so the late change at small steps does not verify a threshold crossing.

## Recommended Next Action

File this as a source-only reference for distinguishing exact neuron mergers from changes in point-cloud measurements.
