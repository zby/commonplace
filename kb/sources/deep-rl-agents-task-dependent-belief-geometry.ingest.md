---
description: "Probes and activation edits on small reward-trained transformers: which hidden-state distinctions training sharpens, which ones the policy uses, and why reading a variable differs from writing it"
source: https://arxiv.org/abs/2612.32546
captured: "2026-12-23"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 9f9d67b4c94429113d34ea09baeef7e8e83bb6ae10278fbb7ea3e97a29635898
ingested: "2026-12-23"
type: types/ingest-report.md
tags: [learning-theory, artifact-analysis, evaluation, observability]
learning_claims: true
domains: [belief-state geometry, partially observable reinforcement learning, activation steering, linear probes]
---

# Ingest: Deep reinforcement learning agents represent and use task-dependent belief geometry

## Classification

An experimental interpretability paper: it trains agents in controlled environments, compares probes with exact Bayesian posteriors, and edits activations to test use. The [arXiv version](https://arxiv.org/abs/2612.32546) says it was accepted at ICLR 2027.
Author: Alexandros Vardakostas, Alexander Boyd and Fernando E. Rosas (XOR Labs; Rosas also has university affiliations). The paper extends earlier work on belief geometry in transformers that Boyd and Rosas co-authored.

## Summary

Does an agent trained only on reward keep an estimate of the hidden state, and does its policy use that estimate? Here "belief" means a Bayesian probability distribution over hidden environment states, not a stated claim. The authors train small transformers in environments where the exact distribution can be computed, read it from activations with affine probes, and then edit the activations. In three-state environments, training sharpened mainly the distinctions that control needed. When two states called for the same action, the difference between them became harder to decode but did not disappear (within-action-class R² fell from 0.875 at matched initialization to 0.798). Swapping those two states' probabilities changed under 1% of actions, against 46% in agents that needed the distinction. When only one of two independent factors earned reward, only that factor's belief became accurately decodable. In the RockSample exploration benchmark, five of eight agents checked one rock often, barely updated the decoded belief about it, and almost never collected it when it was good. In the three successful agents, edits fitted on paired episodes with one rock's sensor readings flipped changed collection of that rock with little effect on the others. Edits fitted by regression moved the probe reading further but changed behavior less.

## Contribution assessment (our opinion)

The question matters because decoding results are often read as evidence of use. The paper's main advance is to vary what control requires while keeping the hidden states fixed, then test both decodability and use. The exact posteriors, 15 seeds per small-environment condition and matched-initialization comparison make the task-dependence result fairly convincing within these environments. The contrast between edits that satisfy the probe and edits that move behavior may prove the more reusable result, although it rests on three agents in one benchmark and its explanation is offered as tentative. The paper positions itself as adding tests of use to earlier decoding studies of recurrent agents; we have not checked that priority claim. The small scale narrows the result's reach without undermining it. Extension to large models or approximate beliefs is potential, not demonstrated value.

## Quotes

No source quotes have been retained yet.

## Connections Found

The paper is a second empirical case for the claim that [probe decodability does not establish a causal part in weights](../theory/probe-decodability-does-not-establish-a-causal-part-in-weights.md), this time in reward-trained agents. A distinction stayed decodable while valid edits to it had almost no effect on action. It also adds a step the note does not separate: a direction that reads a variable well may be a poor way to write it. The edits do not run the interchange test in [Geiger et al.](./geiger-causal-abstractions-of-neural-networks.ingest.md). That study swaps whole hidden states and checks the answer a symbolic model predicts; this one writes fitted changes and measures behavior over whole episodes.

For [locating an intervention point does not establish safe repair](../theory/locating-an-intervention-point-does-not-establish-safe-repair.md), the paper supplies measured side effects. At the same site and with the same target belief, the regression-fitted edit cut collection of other good rocks from 97.8% to 89.9% and exits from 99.9% to 81.4%; the paired-episode edit left them at 97.3% and 99.3%. Each method used its own tuned strength. These are temporary activation edits, so they do not test lasting changes to weights.

The paper gives a partial answer to [which distinctions can a learner drop?](../theory/questions/which-distinctions-can-a-learner-drop.md) Reward training can make behavior nearly insensitive to an unneeded distinction without erasing it from the activations. Whether that saves training examples, or lets later updates transfer across the pooled cases, was not measured.

## Learning Claims (our opinion)

**Mechanism.** Policy-gradient training adjusts weights from reward alone. The probe's belief targets never reach the agent. The authors conjecture that limited resources or a bias toward simplicity favor the coarsest belief sufficient for optimal control. The results fit the direction of that conjecture: needed coordinates sharpened most, whether need was set by the effects of actions or by reward. They do not show that agents reach the coarsest form. The unneeded coordinate remained decodable, and decodability rose modestly even in the condition where one constant action was optimal. Neither resource limits nor simplicity bias was varied, so the proposed cause is untested.

**Relation to our account.** The retained change is in the weights, which are `distributed-parametric` in our terms; the belief itself is recomputed in activations during each episode. The paper separates three things that "dropping a distinction" can run together: the distinction becomes less accessible to a probe, the policy stops responding to it, or it is erased. The evidence supports the first two in part and contradicts the third. Even the second is bounded. Pushing the unneeded coordinate far outside valid beliefs lowered reward-state occupancy from 0.44 to 0.33, while a random direction of similar size had no effect. The defensible claim is therefore insensitivity to valid belief changes, not that the policy acts "only" on required coordinates.

**Theory-builder conditions.** Judged against the [four conditions](../theory/definitions/theory-builder.md):

- *Localized content:* weak and constructed. The researchers specify the belief and fit the map that finds it; the network states nothing. The edits give evidence that the located state carries the content, on tested agents and inputs.
- *Consumption:* strong for the required coordinates in the tested agents, because edits shift action in the predicted direction. The authors limit this themselves: the policy acts on the state the probe reads from, not on the decoded number.
- *Content-directed criticism:* absent from the described training process. Reward adjusts parameters without identifying an error in what a belief says. The researchers do the criticizing.
- *Iteration:* training iterates on reward, but no criticism of stated content feeds the next round. The probe and steering findings were not used to retrain the agents.

**Learning and improvement.** Training changed later behavior and raised return, so learning and improvement on the training task are both shown. Weight changes persist across episodes; a steering edit lasts only while it is applied. The transfer result is not further learning by the agent. An external controller, given the transition model and the new reward schedule, chose the action and steered the agent to the belief that produces it. The agent could be led only to actions it already took in some state.

**What was held fixed.** State spaces, action sets, small transformer designs and the researchers' belief variables were all supplied. The comparisons show what training did within those choices. They do not show that a belief-shaped decomposition is the best account of the network, or that agents would discover suitable state variables in an open environment.

## Extractable Value

1. **Treat reading and writing a hidden variable as separate claims.** A probe needs one direction along which the variable is visible; an edit must reproduce the other changes that accompany it. In RockSample at 30M steps, the regression-fitted edit moved the decoded belief for bad rocks to 1.09 but raised collection only to 67.3%. The paired-episode edit moved it to 0.69 and raised collection to 92.5%. This extends the KB's decode-versus-use distinction: a probe agreeing with an edit does not show the edit worked. The separation should travel beyond this benchmark; the size of the gap may not. [quick-win]
2. **Separate reduced access, behavioral insensitivity and erasure.** The three-state experiments show the first two without the third. This sharpens our open question about dropped distinctions and warns against inferring that a model has forgotten something because it no longer acts on it. It also shows why the claimed range of edits must be stated, since extreme edits gave a different answer from valid ones. [quick-win]
3. **Build edits from matched counterfactual histories, and measure what else changes.** Flip one piece of evidence, hold the recorded positions and actions fixed, and fit the edit to the resulting activation difference. Then report effects on non-target behavior as well as the target. This needs a counterfactual that can be constructed, and as tested it writes only the flipped belief. [experiment]
4. **Use controls that rule out named alternatives.** Shuffled and random inputs test whether the probe score depends on the real history. Matched initialization replays the same histories through the untrained network, separating training from what the architecture already exposes. Probing within one action class tests whether the score merely reflects the chosen action. Random-direction edits test whether any push of that size would do. In the constant-action condition, changing only the histories used for the untrained baseline reversed the apparent direction of one training effect. [experiment]
5. **Compare evidence received with belief change to expose a hidden failure.** The neglected rock was checked in 83–86% of episodes, yet the decoded belief moved only 16–21% as much as the exact one. Low return alone would not show where evidence stopped registering. The method sees only variables chosen in advance, can miss nonlinear encodings, and does not say whether poor tracking caused the neglect. [just-a-reference]

## Limitations (our opinion)

**The diagnosis of neglected rocks is correlational.** A section heading says a missing belief "explains" lower returns, but the appendix says the association does not establish that poor representation caused the failure. Steering was tested only on the three successful agents. It shows that those agents use their rock beliefs, not why the other five ignore a rock. A policy that never learned to collect the rock could equally leave its belief undeveloped.

**The transfer result shows controllability more than practical transfer.** The external controller already knows the environment and new reward, and selects the desired action before steering. The paper reports the controller acting on the exact belief, but no baseline that executes its choice directly from the decoded belief. That simpler route could make steering unnecessary. Transfer was also partial: it closed 51% or 74% of the gap to an approximate reference, with strength tuned on the new reward, and lowered reward from the factor that was not steered.

**Decodability is not a measure of how much the network represents.** The probes are affine, and an untrained network already exposed much of the belief. The matched-initialization and within-action checks were reported for the three-state agents, not for the reward-relevance experiment, where differences in visited histories could contribute to the contrast. A better fit to a coarse belief does not show that the network runs the corresponding filter, as the authors acknowledge.

**The scope is small and the write-gap explanation is open.** The environments have exact, compact posteriors and need little deliberate information gathering. The RockSample steering evidence comes from three agents, and the regression edits were also larger in some cases, so size may explain part of their side effects. The gap narrowed with more training. Nothing here tests language models, stated rules, or lasting weight edits. The authors link released code; this ingest did not inspect or run it.

## Recommended Next Action

Update [Probe decodability does not establish a causal part in weights](../theory/probe-decodability-does-not-establish-a-causal-part-in-weights.md) with the RockSample comparison, adding that an edit which moves the probe reading may still fail to reproduce the state the policy uses, and stating the three-agent, forward-pass-only scope.
