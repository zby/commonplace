---
description: "On simulated robot tasks, a trainable critic helped most among single components. We propose testing whether preserving old decisions also requires fixing the shared rule."
source: https://arxiv.org/abs/2209.13900
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [Soft Actor-Critic, Continual World, forward transfer, behavioral cloning]
tags: [continual-learning, learning-theory]
learning_claims: true
---

# Ingest: Disentangling Transfer in Continual Reinforcement Learning

## Classification

This [NeurIPS 2022 paper](https://arxiv.org/abs/2209.13900) reports controlled component comparisons and benchmark results with bootstrap intervals. Maciej Wołczyk and colleagues also authored the original Continual World benchmark (reference 46).

To check the results across experiments (snapshot required), compare the critic and cloning tests on task pairs (Tables 1–2 and 14) with the sequence results for ClonEx-SAC and its alternatives (Tables 6–7). Tables 12–13 vary exploration under the same cloning method; §6 identifies which combination ClonEx-SAC uses.

## Summary

Across 100 ordered pairs of simulated manipulation tasks, the authors test three ways to reuse prior work in Soft Actor-Critic (SAC): initialize the action policy (actor), initialize the action-value estimator (critic), or use the previous policy for initial exploration. With a separate output layer (head) for each task, reusing the trainable critic alone gives the largest mean forward transfer of the three (0.20). Freezing its hidden layers and training only the head gives −1.29 on average, with negative transfer on all 100 pairs (Table 1). Transfer measures normalized area gained over training from scratch, not a fraction of training cost saved. On longer sequences, ClonEx-SAC rehearses past action distributions through task-specific heads, leaves the critic free to adapt and tries previous policies to choose one for initial exploration. On CW20, ten tasks presented twice, final success averaged across tasks is 87% for ClonEx-SAC versus 80% for the comparison method PackNet. Forward transfer is 0.54 versus 0.18 (Table 7).

## Contribution assessment (our opinion)

A strong final policy can conceal slow acquisition, and fast acquisition can conceal severe forgetting. The paper’s most useful advance over the benchmark comparisons it cites is to separate how prior experience enters training, then check whether the pairwise results survive a sequence. The freezing experiment makes a convincing case against relying on fixed critic features from a single prior task here. The evidence is stronger for that practical distinction than for any particular explanation of what the trainable critic transfers.

## Quotes

> CW10 sequence contains 10 different tasks arranged in a fixed order. CW20 consists of CW10 repeated twice,
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — §3.3

> The average performance at time t is defined as P(t) := N1 i=1 pi (t). Its final value, P (T ), is a scalar summary of the performance and is presented in the result tables.
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — §3.4, mean task success

> We utilize all 100 pairs of CW10 tasks, see Section 3.3, to evaluate the impact of critic, actor, and exploration given by SAC. We will say that the actor or the critic are carried over (from the previous tasks) if their parameters are reused as the initialization in the next task; otherwise, the parameters are re-initialized.
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — §4, pairs

> First, the role of the critic is the most important for FT, while exploration and actor play smaller, but non-negligible, parts.
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — §4.1, forward transfer

> In Perfect memory, all the experiences are kept in the buffer. SAC training is applied to data from the current task and offline data from the previous ones. In Behavioral cloning, an additional small buffer is filled at the end of training on each task.
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — §5.2

> in the remaining Behavioral cloning experiments, we regularize only the actor, unless noted otherwise.
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — §5.2

> Table 4: Average performance and forward transfer for Perfect memory and Behavioral cloning methods, as described in Section 5.2. Fine-tuning and PackNet are included for reference. method CW10 perf. CW10 f. transfer CW20 perf. CW20 f. transfer Perfect memory Behavioral cloning Fine-tuning PackNet 0.27 [0.24, 0.30] 0.84 [0.81, 0.86] 0.10 [0.10, 0.10] 0.84 [0.81, 0.86] -1.13 [-1.23, -1.04] 0.41 [0.38, 0.43] 0.31 [0.27, 0.34] 0.26 [0.22, 0.29] 0.09 [0.06, 0.12] 0.83 [0.81, 0.85]
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — Table 4, column-major through first two CW20 performances

> and run training on the CW10 sequence. For all three methods, we observe that for the smallest values of critic regularization, the performance is similar to the version without critic regularization, and then after some threshold, performance visibly deteriorates. In the case of Behavioral cloning, it drops from 0.82 (no critic regularization) to 0.77 (critic regularization coefficient = 0.001) and then further, see Table 15.
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — §5.3, CW10 critic sweep

> robotic tasks, where a simulated Sawyer robot manipulates everyday objects.
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — §3.3

> The forward transfer is computed as a normalized area between the training curve of the measured run and the training curve of a reference curve from training from scratch.
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — §3.4

> When training the new task, we sample data from expert buffers and apply auxiliary losses (with different weights), minimizing the KL divergence between current and saved outputs for the actor and L2 distance for the critic;
> --- `kb/sources/.snapshots/disentangling-transfer-in-continual-reinforcement-learning.md` @ `sha256:75b8367bc8e2f971cfc1f32b463216eb03332ca3b3121e24d7413267752dfec7` — §5.2, auxiliary objectives

## Connections Found

The [proposal to test revision against freezing and reconstruction](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) has a partial parallel here. In multi-head SAC the same inherited critic can help as a starting point and hurt as a fixed feature extractor. But the critic guides training; the actor chooses actions through a head for the specified task. A shared KB rule may determine old answers directly. Whether those answers survive revision needs its own test. The robot tasks also do not compare stated theories with reconstruction from the same records.

## Learning Claims (our opinion)

SAC trains the critic on rewards and estimated future values. The actor updates its policy using those estimates and an incentive to explore. ClonEx-SAC also penalizes departures from saved action distributions on sampled old observations. It uses returns on the new task to choose an old policy for gathering data, not to decide which old value estimates must remain true.

The learner only partly fits the [theory builder](../theory/definitions/theory-builder.md) comparison. A saved target specifies how the old policy would act at one observation. Cloning uses that target as a standard, not as an assumption to test. Neither a low return nor a prediction error states why a commitment failed. Within a run, updated weights guide later actions and updates, but no retained argument against a stated theory guides the next round.

Improvement is a separate finding: even plain fine-tuning on CW10 yields positive transfer (0.31) while losing 0.75 mean success from task completion to sequence end. ClonEx-SAC yields 0.44 transfer with a loss of 0.02 (Table 6). These gains occur [within a fixed decomposition](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): the learner changes mappings from supplied object and gripper coordinates to gripper movements, not the observation interface, task boundaries or division between policy and value estimation.

## Extractable Value

1. **Vary what must stay fixed.** The pair tests measure acquisition. The closer comparison for preserving old behavior is the CW10 sequence of ten distinct tasks. With actor rehearsal held fixed, strong penalties for changing old critic predictions hurt final success. Use the sweep’s own baseline (0.82 without a penalty versus 0.77 at coefficient 0.001, Table 15), not the separate cloning result of 0.84 in Table 4. For a KB, compare identical checks on old decisions with and without a ban on revising the shared rule. [experiment]
2. **Compare selection with simple access.** With actor cloning on CW20, trying old heads and choosing by return gave 0.54 transfer, sampling them uniformly gave 0.51, and random actions gave 0.36. The first two estimates are close on this repeated sequence; on CW10 uniform sampling slightly led (Tables 12–13). Keep uniform sampling as a baseline. The trials themselves change the experience collected, so the gap neither isolates the effect of ranking nor prices the search. [quick-win]

## Limitations (our opinion)

The training budget (snapshot required) is one million environment steps per task (§3.3). ClonEx-SAC combines a cloning buffer of 10,000 examples per task (Appendix A.1) with an exploration strategy that tries every previous head before choosing one (§§5.1 and 6). The paper does not establish how many tasks fit that exploration budget or whether [rehearsal and selection costs erase the gain](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md#cost-can-erase-the-gain). On CW20, PackNet has lower mean forgetting than ClonEx-SAC (0.00 versus 0.02, Table 7) despite lower final success. Neither mean guarantees that every skill survives.

Actor cloning adds little transfer on pairs but reaches 0.41 on CW10 versus 0.31 for fine-tuning (Tables 14 and 4). The comparison does not separate reuse of accumulated skills from a general effect of the extra training loss. CW20 also repeats tasks, so its advantage over CW10 cannot be attributed to a growing repertoire of distinct skills. The near-additive average effects on pairs do not establish independence on individual tasks or longer sequences.

## Recommended Next Action

Extend the [structured-shift test plan](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md#what-would-test-the-conjecture) across successive versions of its release exporter. For example, adding snippet support changes which files the exporter reads, but edits to files it reads still require a manifest check. Let both learners add version-specific exceptions; let only one revise the shared rule for identifying dependencies. At each addition, record new observations needed to recover performance, regressions against each earlier version’s own requirements and the cost of checking.
