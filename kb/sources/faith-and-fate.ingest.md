---
description: "Dziri et al. find errors in scratchpads even for correct answers. Their graph checks distinguish a bad operation from a valid step on bad inputs, a useful distinction when deciding what to retain from a successful run."
source: https://arxiv.org/abs/2305.18654
captured: "2026-12-20"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: ca77b84bd2d71726d386f66d1795ef2d711b1a6848d15c3aade3aa823a4480b4
ingested: "2026-12-20"
type: types/ingest-report.md
domains: [compositional-generalization, computation-graphs, scratchpad-training, error-propagation]
tags: [llm-reliability, learning-theory, evaluation]
learning_claims: true
---

# Ingest: Faith and Fate: Limits of Transformers on Compositionality

## Classification

This [NeurIPS 2023 paper](https://arxiv.org/abs/2305.18654) combines controlled task generation, model evaluations and conditional bounds on error accumulation. Nouha Dziri, Ximing Lu and colleagues at AI2 and three universities specify the reference algorithms, prompts and training splits in the appendices.

## Summary

The authors represent one solution algorithm per task as a graph of operations and intermediate values. For long multiplication, logic grids and a dynamic programming problem, they compare direct answers with scratchpads that spell out the graph in dependency order. Scratchpad examples often helped GPT-4 over answer-only examples, but accuracy fell as complexity rose. GPT-3 fine-tuned on answers or on the chosen scratchpads achieved near-perfect accuracy within familiar splits yet generalized poorly to deeper or wider graphs. Checking generated steps revealed both correct operations on wrong inputs and correct values that did not follow from the stated calculation. The authors suggest that models match familiar sequences of partial computations rather than reliably executing the algorithm.

## Contribution assessment (our opinion)

The strongest contribution is a way to challenge claims of algorithm mastery that survive ordinary held-out accuracy tests. Beyond the training-term frequencies discussed in prior work, the authors compare whole chains of dependencies and locate errors within them. Our alternative interpretation is that much of the decline on longer chains may reflect **bookkeeping errors**. A model could choose the right operation but lose track of which intermediate value to use. In long multiplication, for example, it could add the carry from the wrong column. The results alone cannot tell us how much of the decline comes from losing track of values rather than failing to work out which operations to compose.

## Quotes

No source quotes have been retained yet.

## Connections Found

The paper supplies naturally occurring examples for [why a checked outcome does not warrant abstracting its explanation](../theory/checked-outcome-licenses-episode-retention-not-abstraction.md). In the scratchpad analysis of four-digit by two-digit multiplication, a size unseen in that training setting, 82.3% of **correct final answers** had at least one error in the generated graph (§3.2.3). Unlike the note's example of deliberately inserting faulty steps, these errors appeared in the model's own work. The check can discredit a stated route without identifying what actually produced the answer.

## Learning Claims (our opinion)

GPT-3 fine-tuning rewarded prediction of target sequences. The authors found that in multiplication and dynamic programming, the computations feeding a generated step appeared more often in training for correct than for incorrect answers (§3.2.2). This supports investigating shortcuts, but does not show that the model retrieved those computations. Weight changes persisted across test problems and altered behavior. The gains over prompting support improvement on familiar problem classes, not reliable transfer beyond them. Few-shot gains alone show an effect within the prompt, not persistence across prompts.

Under the [four conditions for criticism of stated theories](../theory/definitions/theory-builder.md), the distinction is between the solver and the researchers' analysis. **Localization:** scratchpads state individually checkable calculations; the study does not locate corresponding rules in the weights. **Consumption:** changing demonstration format affected accuracy, but the study did not establish that the solver used a particular stated intermediate value. **Criticism:** researchers checked individual operations against their arguments; the solver received sequence supervision, not those diagnoses. **Iteration:** updates carried forward through training, but no reported round used the graph criticisms to revise and retest a stated solver rule.

This illustrates the [limits of inference from training within a fixed decomposition](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md). The researchers chose the algorithms and how to serialize their steps. Failure to extrapolate with those targets does not show that the model could not represent a solution or that another decomposition would fail.

## Extractable Value

1. **Check a step twice.** Where an operation can be replayed, compare its reported result both with the reference value and with the result on its recorded inputs. Correct execution on bad inputs directs investigation upstream. A correct value inconsistent with those inputs instead calls the stated derivation into question. This works even on runs that passed the final check. [quick-win]
2. **Hold out dependency structures, not just cases.** For a workflow with a known dependency graph, compare new cases at familiar depths with cases requiring longer chains of the same operations. Record how often the component chains occurred in examples. This tests transfer beyond familiar combinations without treating overlap as proof of memorization. [experiment]

## Limitations (our opinion)

Graph depth belongs to the chosen algorithm, not necessarily to the problem. The authors count a node absent from the reference graph as incorrect (§3.2.3), so disagreement alone cannot rule out every alternative route. They lack activation evidence (§8). Moreover, comparing training overlap **after** generation can favor correct traces simply because incorrect intermediate values are rare in correct training examples.

The parallel bound assumes independent errors and a perfect combiner that rarely maps different inputs to the same output. The iterative bound assumes persistent risk of leaving a correct state; near-certain eventual failure requires recovery to be rare relative to that risk (Appendix D). Neither bound establishes those rates for a workflow that checks and retries intermediate steps. The experiments did not compare such a workflow with single-generation scratchpads.

## Recommended Next Action

Add the four-digit by two-digit multiplication case to [A checked outcome licenses retaining an episode, not abstracting its explanation](../theory/checked-outcome-licenses-episode-retention-not-abstraction.md) as a worked example of checking a reported operation separately from its result.
