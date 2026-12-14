---
description: "Matched swaps in a symbolic model and a neural network test whether a hidden state plays a named causal role, distinguishing local use from decodability and lasting repair."
source: https://arxiv.org/abs/2106.02997
captured: "2026-12-09"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 20830e480493be6c4d424b7ac311d3767c690010f196e584e8d553c01c891b5a
ingested: "2026-12-09"
occasion: "What evidence distinguishes an encoded relation from one the model uses?"
type: types/ingest-report.md
tags: [learning-theory, artifact-analysis, evaluation]
learning_claims: true
domains: [causal abstraction, interchange interventions, natural language inference]
---

# Ingest: Causal Abstractions of Neural Networks

## Classification

Atticus Geiger, Hanson Lu, Thomas Icard and Christopher Potts (Stanford) give a formal criterion, illustrate it with an addition network, and test it on trained classifiers in a [NeurIPS 2021 paper](https://arxiv.org/abs/2106.02997).

## Summary

Can a network use a phrase relation to reach a decision even though its architecture has no named slot for that relation? The authors take a hidden state from one example and substitute it at the same location in another. They make the corresponding substitution in a symbolic model and compare the two predicted answers. On templated, position-aligned sentence pairs, with labeled subphrases included in training, the strongest BERT result concerned the relation between the two object noun phrases. At layer four above the premise's object adjective, the two answers agreed for every ordered swap within a subset of 383 of 1,000 correctly classified examples, including a swap that changed the answer. The corresponding BiLSTM subset contained seven examples. Probes could read the relation from many BERT locations; far fewer supported the predicted changes.

## Contribution assessment (our opinion)

The advance over probing is a prediction that can be wrong even when the probe is perfect: a state might encode the right relation yet fail to produce the answer that replacing that relation entails. The authors build on prior interchange interventions and causal abstraction theory by turning a proposed correspondence into a test across pairs of inputs. Nearby rival accounts of the object phrase, formed by adding or dropping lexical inputs, all held on smaller subsets. That makes a stronger case for this particular explanation, not for the uniqueness of the algorithm or its prevalence in ordinary language models.

## Quotes

> behavior. In this method, neural representations are aligned with variables in interpretable causal models, and then interchange interventions are used to experimentally verify that the neural representations have the causal properties of their aligned variables. We apply this method in a case study to analyze neural models
> --- `kb/sources/.snapshots/geiger-causal-abstractions-of-neural-networks.md:30-32` @ `sha256:20830e480493be6c4d424b7ac311d3767c690010f196e584e8d553c01c891b5a` — Abstract, interchange interventions verify causal properties of aligned variables

> We choose to measure the largest clique with at least one impactful edge, because (1) the causal abstraction relation holds with full force on that clique, but other measures such as the total number of connections lack this theoretical grounding, and (2) if a clique has at least one impactful edge, that guarantees the high-level variable is being used.
> --- `kb/sources/.snapshots/geiger-causal-abstractions-of-neural-networks.md:954-957` @ `sha256:20830e480493be6c4d424b7ac311d3767c690010f196e584e8d553c01c891b5a` — Section 5.1, clique criterion on an input subset with at least one impactful swap

> intervention results for comparison. Probes tell us that information about the relation between the aligned noun phrases is encoded in nearly all of the locations we considered, and using the selectivity metric does not result in any qualitative change. In contrast, our intervention heatmaps indicate only a small number of locations store this information in a causally relevant way. Clearly, our intervention experiments are far more discriminating than probes. Appendix D provides examples involving
> --- `kb/sources/.snapshots/geiger-causal-abstractions-of-neural-networks.md:1028-1032` @ `sha256:20830e480493be6c4d424b7ac311d3767c690010f196e584e8d553c01c891b5a` — Section 5.2, probes encode relation broadly while interventions isolate causally relevant locations

> hypothesis we have most evidence for is that the BERT model computes a representation of the NPObj node with the alignment shown in Figure 3. Remarkably, with 1000 examples sampled, we found a subset of 383 examples where NPObj CNatLog is an abstraction of BERT.
> --- `kb/sources/.snapshots/geiger-causal-abstractions-of-neural-networks.md:815-821` @ `sha256:20830e480493be6c4d424b7ac311d3767c690010f196e584e8d553c01c891b5a` — Table 1a caption, 383-of-1000 BERT clique for NPObj

## Connections Found

The object-phrase swap is a worked example of a [checkable causal obligation](../theory/formal-systems-assess-explanatory-reach-through-causal-and-proof.md): name the intermediate value, predict the replacement answer, then test the prediction. Unlike [concept bottleneck models](./concept-bottleneck-models-paper-v3.ingest.md), the classifier has no installed concept slot to correct. The researchers look for a counterpart after training. Success means the answer changed as predicted when a change was due, not that the new answer is better. This puts a useful boundary on [what locating an intervention point establishes](../theory/locating-an-intervention-point-does-not-establish-safe-repair.md): the object-phrase result concerns swaps within the identified subset, not a persistent change to the computation.

## Learning Claims (our opinion)

Fine-tuning adjusts BERT's parameters against supplied sentence and phrase labels. Removing the labeled subphrase examples lowered test accuracy from 88.50% to 54.51% on the hard MQNLI split. This supports a gain on unseen inputs under the supplied task decomposition. It does not show that the extra supervision caused the particular alignment: the ablation reports accuracy, not the swap test.

Against the [theory-builder criteria](../theory/definitions/theory-builder.md), the researchers state the content of a variable; the network supplies a transient vector, not a separately stated rule. The swaps provide direct evidence for consumption of that content on the tested subset. Content-directed criticism belongs to the researchers: they test consequences of the alignment and use the strongest result to examine rival phrase boundaries. That is iteration in the analysis, not a training loop in which the classifier criticizes and revises the rule. The trained parameters persist across predictions; the swapped value lasts for one prediction. No subsequent model update uses the intervention findings.

## Extractable Value

1. **Give localization claims a counterfactual test.** Ask what the consumer would do if a candidate part took its value from a different case. State the expected answer before the swap, and include a case where leaving the original answer unchanged would fail. This tests a proposed causal role rather than whether an observer can name the content. [quick-win]
2. **Specify where the correspondence holds.** For one proposed variable and one location, report the set of inputs whose values can be exchanged in both directions with the predicted effects. This guards against treating an isolated steering success as a reusable interface; it does not license permanent edits even on that set. [experiment]

## Limitations (our opinion)

The labeling algorithm supplied the candidate variables, and the alignment search considered selected token positions one variable at a time. Separate successes need not occur on the same examples or compose into a working tree. Conversely, failure at these locations does not exclude a relation spread across several positions. The 383 examples form a mutually compatible set selected after testing, not an estimate that 38.3% of future swaps will work. The study distinguishes a hidden state's causal role from mere decodability; it does not compare the cost or reliability of revising competing representational forms.

## Recommended Next Action

Use the object-phrase swap to distinguish what can be read from a state, what its replacement makes the consumer do, and what remains unknown about lasting repair.
