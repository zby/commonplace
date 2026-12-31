---
description: "Schmidhuber separates training a memory controller from writing temporary connections. The parking example shows what can change with a fixed controller and how that differs from revising a wiki or program."
source: https://people.idsia.ch/~juergen/fastweights/ncfastweightsrev.html
captured: "2026-12-31"
capture: python-htmlparser-latex2html
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 9337ee382147cfc572c148d63c6b6f0dde4067080ef9e2f0b8b0d6a044cf7461
ingested: "2026-12-31"
occasion: "What can change while the underlying model stays fixed, and how does that compare with keeping discoveries in a wiki or program?"
type: types/ingest-report.md
learning_claims: true
domains: [fast weights, temporary variable binding, temporal credit assignment]
tags: [continual-learning, learning-theory]
---

# Ingest: Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks

## Classification

This [1992 Neural Computation paper](https://people.idsia.ch/~juergen/fastweights/ncfastweightsrev.html) derives a supervised sequence learning algorithm and reports two experiments. Author: Jürgen Schmidhuber, Technische Universität München, credits Klaus Bergner with conducting the experiments.

## Summary

Two feedforward networks can respond differently to the same input depending on earlier events. One network reads its current connection strengths (fast weights) to produce an answer. The other, a controller, then writes changes to those weights. Schmidhuber derives how to train the controller from later output errors. In continuous online training, networks without hidden units met the paper’s error criterion on two tasks: signal only the first B after an A, and recall one of three parking positions after a variable delay. The parking task supplied a separate detector and answer unit for each position. The system had to retain the association, not invent the categories.

## Contribution assessment (our opinion)

The important problem is how a delayed error can teach a system what to store earlier. Schmidhuber credits Möller and Thrun with essentially the same weight update. The stronger contribution here appears to be the gradient derivation for changing inputs and targets, backed by examples where the resulting writes are easy to inspect. That makes temporary connectivity a credible alternative to storing history in recurrent activations for these tasks. A storage advantage remains conjectural without a matched comparison.

## Quotes

> The basic idea is to use a slowly learning feed-forward network $S$ (with a set of randomly initialized weights $W_S$) whose input at time $t$ is the vector $x(t)$ and whose output is transformed into immediate weight changes for a second `fast-weight' network $F$.
> --- `kb/sources/.snapshots/schmidhuber-learning-to-control-fast-weight-memories.md` @ `sha256:9337ee382147cfc572c148d63c6b6f0dde4067080ef9e2f0b8b0d6a044cf7461` — The Architecture and the Algorithm, controller and memory

> For all weights $w_{ij} \in W_S$ (from unit $i$ to unit $j$) we are interested in the increment \begin{equation} \triangle w_{ij} = - \eta \frac{\partial \bar{E}}{\partial w_{ij}} = - \eta \sum_{t>0} \frac{\partial E(t)}{\partial w_{ij}} = - \eta \sum_{t>0} \sum_{w_{ab}\in W_F} \frac{\partial E(t)}{\partial w_{ab}(t-1)} \frac{\partial w_{ab}(t-1)}{\partial w_{ij}} . \end{equation} (2)
> --- `kb/sources/.snapshots/schmidhuber-learning-to-control-fast-weight-memories.md` @ `sha256:9337ee382147cfc572c148d63c6b6f0dde4067080ef9e2f0b8b0d6a044cf7461` — The Architecture and the Algorithm, equation (2)

> It was trained by activating the WHERE-IS-MY-CAR? unit at randomly chosen time steps and by providing the desired output for $F$, which was the activation of the unit corresponding to the current slot $P_i$, as long as the car was parked in one of the three slots.
> --- `kb/sources/.snapshots/schmidhuber-learning-to-control-fast-weight-memories.md` @ `sha256:9337ee382147cfc572c148d63c6b6f0dde4067080ef9e2f0b8b0d6a044cf7461` — Learning Temporary Variable Binding, training signal

> As it was expected, $S$ learned to `bind' parking slot units to the WHERE-IS-MY-CAR?-unit by means of strong temporary fast-weight connections.
> --- `kb/sources/.snapshots/schmidhuber-learning-to-control-fast-weight-memories.md` @ `sha256:9337ee382147cfc572c148d63c6b6f0dde4067080ef9e2f0b8b0d6a044cf7461` — Learning Temporary Variable Binding, temporary connections

## Connections Found

The paper gives a useful contrast for [credit assignment in a mixed prose-and-code store](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md). With controller parameters held fixed, different events can still change the second network’s weights. With a fixed language model, a discovery can instead change a wiki claim a later agent reads or a program branch it runs. The difference matters when an answer is wrong. The paper differentiates the loss through earlier writes to train the writer. A failed task supplies no comparable derivative telling us how to edit the claim, the branch or the rule that selected it.

## Learning Claims (our opinion)

In the typical flip-flop solution, A raises the weight on the B input. The first B uses that weight before the controller lowers it, so a second B gets a different response. This is learning over successive events in Commonplace’s sense: a retained change alters later behavior. It uses the controller’s existing rule. Training changes the rule itself. The offline algorithm defers controller updates until the episode ends; both experiments instead updated the controller online without episode resets. Neither tests a frozen controller across runs.

The parking task sharpens the [theory builder](../theory/definitions/theory-builder.md) boundary for the two networks alone:

- **Localized content:** With one query input and three named outputs, the strong connection identifies a particular current location. That is unusually direct evidence for a localized fact in weights, not for a separately stated rule about when to overwrite it.
- **Consumption:** With the query active, identity outputs and no hidden units, the three connection strengths directly give the answer. The location is used, not merely recoverable by an observer.
- **Content-directed criticism:** Target errors drive gradients. The system states no objection to the binding or its write rule and cannot question the supplied target through this update.
- **Iteration:** Updated controller weights shape subsequent writes within the stream. This is repeated error correction, but no result of stated criticism passes to another round.

Reaching the error criterion from random controller initialization supports improvement on these streams. Writing a new location alone does not show improved capacity to remember locations. The experiments show neither transfer to new problems nor retention after a restart.

## Extractable Value

1. **Separate the remembered answer from the method that produces it.** A new parking position changes the answer under an existing rule. A wiki entry recording the latest result can do the same. A revised wiki instruction or program can instead change how later cases are handled. Ask what survives a reset and which later decision uses it. [quick-win]
2. **Distinguish reading a fact from diagnosing its writer.** Even when one connection visibly carries the answer, training the writer requires tracking how earlier updates affected it. In a KB, locating the wrong entry likewise leaves open whether the fault lies in the entry or the procedure that produced it. [quick-win]

## Limitations (our opinion)

The success criterion was error no greater than 0.05 for 100 consecutive steps during training, not a held-out test of long delays. The flip-flop runs reached it within 300 steps with one controller output per weight and 800 with products of paired outputs. The learning rate also changed, so the timings do not isolate the write interface. The parking experiment used only the direct interface and one predefined question. It tests binding within that [fixed design](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), not discovery of new variables or management of competing bindings. Neither experiment compares neural storage with durable text or code.

## Recommended Next Action

Add the parking example to [Credit assignment without a chain rule](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) as a worked contrast between correcting a stored answer and correcting the procedure that writes future answers.
