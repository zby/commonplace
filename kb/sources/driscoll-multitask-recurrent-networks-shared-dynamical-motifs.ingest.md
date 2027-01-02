---
description: "Prior reversal practice sped acquisition of MemoryAnti when only new cue weights could change. Those weights cannot affect earlier trials if the new cue stays at zero."
source: https://pmc-oa-opendata.s3.amazonaws.com/PMC11239504.1/PMC11239504.1.pdf
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
doi: "10.1038/s41593-024-01668-6"
genre: scientific-paper
snapshot_sha256: a66312b6c5ba824077e5b4392c57789af85998743e4ee31822ab7a91108c9029
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
learning_claims: true
domains: [multitask recurrent networks, dynamical motifs, fixed point interpolation, rule input transfer]
tags: [continual-learning, learning-theory]
---

# Ingest: Flexible multitask computation in recurrent networks utilizes shared dynamical motifs

## Classification

This [Nature Neuroscience paper](https://doi.org/10.1038/s41593-024-01668-6) reports controlled training and perturbation experiments in artificial networks. Laura N. Driscoll performed the analyses. The authors report depositing trained networks, processed data and analysis code.

## Summary

How can one recurrent network perform different tasks with the same connections? Across 15 related tasks, the authors identify dynamical motifs: recurring patterns of how network activity evolves to perform a computation. For example, a ring of nearly stationary states preserves a direction while a stimulus is absent. As the authors gradually changed the task cue, they could trace a continuous family of such rings. In a network with nonnegative activations, silencing a group of units disrupted delayed responses across tasks while largely sparing earlier stimulus processing (Fig. 5). To test transfer, the authors froze all weights except those from a new task cue. Networks acquired MemoryAnti (point opposite a vanished stimulus) faster after practicing memory and reversal than after practicing two tasks without reversal. In a separate comparison across held-out tasks, fully trainable single-task networks eventually outperformed cue-only transfer on the match and nonmatch tasks. ReactAnti was easy either way despite a similarly poor match to prior activity.

## Contribution assessment (our opinion)

The advance over the selective deficits that Driscoll and colleagues attribute to Yang et al. (their ref. 21) appears to be an explanation of what the affected units do. The timing of the disruption fits the authors’ account of how a stored direction becomes available for output. That is more informative than activity overlap alone, though timing alone cannot distinguish lost memory from failed readout. It offers a promising way to test reuse in other networks, though the evidence for the same mechanism in brains remains conjectural.

## Quotes

> MemoryPro: Move in same direction as stimulus (ϕresponse = θstimulus) after memory. MemoryAnti: Move in opposite direction as stimulus (ϕresponse = θstimulus + π) after memory. Stimulus disappears for memory period and remains off during response.
> --- `kb/sources/.snapshots/driscoll-multitask-recurrent-networks-shared-dynamical-motifs.md` @ `sha256:a66312b6c5ba824077e5b4392c57789af85998743e4ee31822ab7a91108c9029` — Methods, memory response

> Networks were pre-trained on a set of tasks while all weights were plastic. The same network was then trained on a novel task by only learning weights for a single new one-hot rule input.
> --- `kb/sources/.snapshots/driscoll-multitask-recurrent-networks-shared-dynamical-motifs.md` @ `sha256:a66312b6c5ba824077e5b4392c57789af85998743e4ee31822ab7a91108c9029` — Fig. 6a

> To determine if the anti stimulus and delayed response dynamical motifs were sufficient, we pre-trained a network on tasks containing these motifs (DelayAnti and MemoryPro). Pre-training on this minimal set with relevant motifs achieved similar speed and proficiency as pre-training on all tasks (Fig. 6b, blue), suggesting that these motifs were sufficient. Conversely, pre-training on tasks lacking the anti motif (orange) or no pre-training (green) resulted in significantly slower learning or failure to learn MemoryAnti entirely (Fig. 6b).
> --- `kb/sources/.snapshots/driscoll-multitask-recurrent-networks-shared-dynamical-motifs.md` @ `sha256:a66312b6c5ba824077e5b4392c57789af85998743e4ee31822ab7a91108c9029` — Fig. 6b, MemoryAnti

> Tasks with unique dynamical motifs had at least one task period where the maximum correlation to other task periods was low (ReactAnti, ReactNonMatch2Sample and ReactMatch2Sample). These tasks could not be learned as well using this pre-training method compared to full network training, except for ReactAnti, which was easily learned by either training approach
> --- `kb/sources/.snapshots/driscoll-multitask-recurrent-networks-shared-dynamical-motifs.md` @ `sha256:a66312b6c5ba824077e5b4392c57789af85998743e4ee31822ab7a91108c9029` — Extended Data Fig. 10

> DelayedAnti: Move in opposite direction as stimulus (ϕresponse = θstimulus + π) after delay. Stimulus remains on throughout stimulus and response periods.
> --- `kb/sources/.snapshots/driscoll-multitask-recurrent-networks-shared-dynamical-motifs.md` @ `sha256:a66312b6c5ba824077e5b4392c57789af85998743e4ee31822ab7a91108c9029` — Methods, delayed response

## Connections Found

For [accumulation versus compounding](../theory/improvements-can-accumulate-without-compounding.md), the question is whether earlier work made later improvement cheaper. On MemoryAnti, the pair with reversal practice gave similar acquisition speed and proficiency to pretraining on all 14 other tasks. The comparison between two-task curricula shows that prior task composition mattered even at fixed task count (Fig. 6b, pretraining labels and learning curves). This is evidence for one transfer step, not sustained gains across additions.

We infer a separate reason earlier behavior can survive. If the new cue stays at zero throughout an otherwise identical trial, the changed weights contribute nothing at any step. That protection requires no independently editable motifs.

The slower runs qualify how to diagnose [limits of a fixed decomposition](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md). The authors report slower acquisition or failure in the comparisons without reversal practice or without pretraining. Yet a network pretrained without reversal practice developed distinct reversal dynamics by changing only the cue weights (Fig. 6b–f). Absence from the observed repertoire did not imply impossibility under the permitted update.

## Learning Claims (our opinion)

During pretraining, backpropagation through time adjusted all weights and biases against errors in fixation and response direction. A continuously supplied one-hot cue identified the task. Recurrent activity carried stimulus history across delays. During transfer, only one vector changed: the weights connecting the held-out cue to the recurrent units. Changing that vector can steer the network into a different region of its state space even though recurrent connections and the output mapping stay fixed.

The weight changes count as [learning](../theory/definitions/generate-and-test-learning.md) because they persist and alter behavior on later trials, including on a different task. The stimulus held during a single delay is transient by contrast. The improvement was faster acquisition of MemoryAnti under restricted adaptation, not faster responses within a trial.

The network and training procedure show useful reuse without demonstrating [theory building](../theory/definitions/theory-builder.md). Lesions locate causal contributions, and state substitutions affect responses. Neither shows that the network acts on [separately stated commitments](../theory/definitions/addressable-theory.md) about a subtask. Output errors change the weights used on later batches. The researchers state and test the motif explanation; the learner does not carry criticism of that explanation into its next update.

## Extractable Value

1. **Vary prior coverage at fixed task count.** The two-task comparison (snapshot required) links the task definitions in Methods to the pretraining pairs and results in Fig. 6b–r. Both pairs included MemoryPro, which requires remembering a direction. The pair with DelayAnti (DelayedAnti in Methods) also practiced reversing a visible direction. Networks pretrained with DelayPro instead acquired MemoryAnti more slowly. This is a useful control for asking whether prior coverage, rather than library size, reduces the work of adding a procedure. [experiment]
2. **Check final quality when a stage is unfamiliar.** The authors correlated patterns of activity variance across units, measuring each unit’s variance over stimuli. They matched each held-out task period to the most similar period in other tasks (Methods, “Transfer learning”). The match and nonmatch tasks each had a poorly matched period and reached lower performance with cue-only transfer than with full single-task training. ReactAnti also had a poorly matched period but was easy either way (Extended Data Fig. 10c–g). Treat a missing counterpart as a reason to test final quality, not a veto on reuse. [quick-win]
3. **Test compatibility at the handoff.** For the same intended response direction, substituting a memory state from another integration task preserved performance in the reported example; a category-memory state did not (Extended Data Fig. 7). This tests whether the next stage can actually use the substitute, beyond observing that two stages produce similar outputs. [experiment]

## Limitations (our opinion)

The authors interpret fast transfer as reuse of the reversal and memory motifs. Swapping whole training tasks cannot by itself distinguish reuse of the same reversal dynamics from easier access to another solution. The lesions test execution, not whether losing a motif slows subsequent acquisition. The single-task baseline changes both pretraining and which weights can change. A [local gain in productivity](../theory/improvements-can-accumulate-without-compounding.md) need not repay the cost of pretraining.

The zero-input condition matters because the methods describe noise on every input during training. The paper does not report a before-and-after performance series on old tasks under noisy cues over repeated additions. It supplies task identity rather than testing whether the learner can recognize which capability to invoke. These limits matter for transferring the result to a KB with shared instructions and fallible task routing.

Continuity of the ring alone does not establish that corresponding states represent the same direction. Conversely, a discontinuity along one straight path between cues cannot exclude another continuous path. Nor do motifs necessarily correspond to discrete groups of units: the alignment was weaker with signed tanh activations. The strongest localization examples should not be read as a general map of independently replaceable parts.

## Recommended Next Action

Draft a KB test for [Improvements can accumulate without compounding](../theory/improvements-can-accumulate-without-compounding.md). Give agents equal-sized procedure libraries that differ in coverage of one required step. Allow only a new task-specific instruction and measure effort to reach a fixed quality threshold. To test whether the instruction stays out of earlier tasks as a zero cue would, let agents select instructions themselves and record routing errors alongside regressions.
