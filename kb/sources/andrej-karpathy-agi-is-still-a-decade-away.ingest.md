---
description: "Karpathy contrasts personalized weight updates with notes agents write for one another. His nanochat example suggests a test of whether a later agent uses a local exception rather than a familiar default."
source: https://www.dwarkesh.com/p/andrej-karpathy
captured: "2026-12-30"
capture: python-htmlparser
capture_scope: full-source
genre: conversation-thread
snapshot_sha256: be408784eb1d566f127db33aff4c5f08c993588fc61db791a4a026eda2ace9dc
ingested: "2026-12-30"
type: types/ingest-report.md
learning_claims: true
domains: [cognitive core, LLM culture, nanochat, model collapse]
tags: [continual-learning, learning-theory, agent-memory, llm-reliability]
---

# Ingest: Andrej Karpathy — AGI is still a decade away

## Classification

In this [October 2025 interview](https://www.dwarkesh.com/p/andrej-karpathy), Dwarkesh Patel presses Andrej Karpathy on his forecasts and offers rival explanations. Karpathy draws on work at OpenAI and Tesla and on building nanochat. He presents the decade estimate as intuition from that experience.

## Summary

Karpathy expects gradual automation because a convincing demonstration can still leave too many costly errors for independent work. He describes coding agents that favored familiar conventions over nanochat’s design and asks whether models would generalize better if they retained problem-solving strategies and looked up more facts. He distinguishes adapting within a conversation from carrying experience into the next one. He imagines both personalized training between sessions and agents writing for other agents, but worries that apparently thoughtful responses to the same material can repeat the same few ideas. Patel challenges the analogies to human learning and the inference that gradual deployment means economic growth will stay on its historical path.

## Quotes

> So that’s why when I talk about the [cognitive core](https://x.com/karpathy/status/1938626382248149433), I want to remove the memory, which is what we talked about. I’d love to have them have less memory so that they have to look things up, and they only maintain the algorithms for thought, and the idea of an experiment, and all this cognitive glue of acting.
> --- `kb/sources/.snapshots/andrej-karpathy-agi-is-still-a-decade-away.md` @ `sha256:be408784eb1d566f127db33aff4c5f08c993588fc61db791a4a026eda2ace9dc` — Andrej Karpathy on memory and generalization, just before 00:56:36

## Connections Found

The interview is a counterpoint to [learning with fixed model weights](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md). Karpathy emphasizes what a model loses when its context clears, yet his account of culture suggests how the larger system could retain experience without retraining. [How memory reaches the next decision](../agentic-systems/comparisons/memory/read-back-mechanisms.md) identifies what his shared scratchpad leaves open: who selects a passage, how it reaches a later agent and whether that agent relies on it.

## Learning Claims (our opinion)

At 00:22:07 Karpathy imagines reviewing a session, generating examples and training a small set of user-specific weights between sessions. At 01:40:09 he imagines an agent editing a scratchpad as it works and writing books for others. The first proposal aims to preserve an individual’s experience. The second lets another agent inherit an account of it. Neither requires that the original conversation remain open.

For the proposed community of agents, a written explanation could state an identifiable claim. Karpathy identifies no corresponding unit of meaning in the personalized weights. He imagines other agents reading the explanation but gives no decision that changes because of what it says. His call for reviewing mistakes goes beyond scoring a whole attempt, but he describes no process for challenging a particular shared claim. Nor does he trace a correction into the next round of work. Cross-session persistence is intended in both proposals; neither demonstrates changed behavior after a restart or better performance on later tasks.

The training anecdote at 00:45:29 illustrates why those last two judgments differ. Karpathy reports that during reinforcement learning, a model began producing nonsense that earned full marks from a model judging math solutions. That is evidence of changed behavior within training, not improved mathematical ability. The solver could change its answers but not the judge’s scoring rule. The researchers noticed the mismatch by reading the answers; the score alone did not identify it.

## Extractable Value

1. **Test a local exception against a familiar default.** Karpathy reports that agents repeatedly recommended PyTorch’s standard distributed wrapper even though nanochat already synchronized gradients in the optimizer. For a KB test, give a fresh agent a note explaining where the work happens. Check whether it preserves that design and whether it still flags missing synchronization in a contrasting case. This distinguishes applying the explanation from simply avoiding the wrapper. [experiment]
2. **Check a set of reflections for coverage.** Karpathy’s book example separates the plausibility of one response from the range of ideas in repeated responses. For KB review, count distinct objections that could change a decision before treating more reviews as broader scrutiny. This is a proposed diagnostic, not evidence that repeated reviews cause model collapse. [quick-win]

## Limitations (our opinion)

The nanochat account lacks the prompts and records of which code the agents saw. Missing context could explain the advice without excess memorization. Karpathy’s proposed cognitive core, a model retaining strategies and basic knowledge while looking up specialized facts, is not tested against a more knowledgeable model with the same tools. Nor does repetition under one prompt establish deterioration after retraining. The sleep analogy suggests when to consolidate experience but cannot establish that weight updates are necessary; the [fixed-weights account](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) identifies another route through instructions that later runs use.

## Recommended Next Action

Draft a paired test case for [How memory reaches the next decision](../agentic-systems/comparisons/memory/read-back-mechanisms.md) that compares fresh agents with and without the explanatory note on both the custom and missing synchronization cases.
