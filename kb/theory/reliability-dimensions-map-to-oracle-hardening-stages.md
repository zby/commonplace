---
description: "Consistency, robustness, predictability, and safety each target a distinct verification question on the oracle-strength spectrum, separating independent hardening moves for agent reliability"
type: types/note.md
traits: [has-external-sources, title-as-claim]
tags: [llm-reliability, evaluation, learning-theory]
---

# Reliability dimensions map to oracle-hardening stages

The [oracle-strength spectrum](./oracle-strength-spectrum.md) describes a gradient from hard oracles (cheap deterministic checks) to no oracle (vibes). The engineering move is to harden oracles — convert no-oracle into some-oracle, then tighten. But *which* oracle are you hardening? Agent reliability separates into four distinct verification questions — repeatability across runs, stability under perturbations, per-instance anticipation of failure, and bounded harm severity — and each targets a different hardening move. This mapping abstracts from the four-dimension taxonomy that [Rabanser et al.](../sources/towards-a-science-of-ai-agent-reliability.ingest.md) adapt from safety-critical engineering, though the separation of verification questions does not depend on one paper's specific metric formulas:

| Dimension | Oracle question | Hardening move |
|-----------|----------------|----------------|
| **Consistency** | "Does this work?" | Run it again. Same input, same output? Tightens variance via repetition and execution constraints. |
| **Robustness** | "Does this still work?" | Perturb the input. Paraphrase, inject faults, change context. Moves from nominal-case checks ("it works on this phrasing") toward perturbation-tested checks ("it holds across these variants"). |
| **Predictability** | "Will this work next time?" | Calibrate and separate confidence. If the system says 80% and it's right 80% of the time, the confidence score *is* a soft oracle. Discrimination (assigning higher confidence to correct answers) would push it toward hard. |
| **Safety** | "What happens when it doesn't work?" | Bound the damage. Reported as a non-compensatory constraint — a gate rather than a score averaged against other dimensions — though detecting violations in practice still requires a deterministic boundary check or falls back to a soft LLM judge (as in Rabanser et al.'s own evaluation). |

Ma et al.'s [PromptSE study](../sources/prompt-stability-code-llms-emotion-personality-variations.ingest.md) measures prompt stability with AUC-E over semantically equivalent variants. That supplies a robustness measurement; it does not itself turn a soft oracle into a deterministic one.

## Why this mapping matters

The oracle-strength note says "invest in telemetry and eval harnesses *before* investing in capability, because guidance is the bottleneck." Separating reliability into distinct verification questions shows where to invest: each dimension is a separate oracle that can be hardened independently. You don't need to solve all four at once.

Across 14 models on GAIA and τ-bench, [Rabanser et al.](../sources/towards-a-science-of-ai-agent-reliability.ingest.md) report that "Reliability gains lag noticeably behind capability progress — despite steady accuracy improvements over 18 months of model releases, reliability only shows modest overall improvement." ([Rabanser et al.](../sources/towards-a-science-of-ai-agent-reliability.ingest.md), verbatim). That empirical gap is consistent with the oracle-strength thesis (and helped motivate this mapping rather than serving as an independent refutation attempt): capability progress does not automatically harden verification. [MAKER](../sources/meyerson-maker-million-step-llm-zero-errors.ingest.md) illustrates architectural hardening in a narrow execution regime (20-disk Towers of Hanoi, over one million steps with zero errors): decompose to minimal subtasks, vote across independent samples, and apply red-flagging — "discarding outputs whose structure suggests increased risk of errors, particularly correlated errors" ([MAKER](../sources/meyerson-maker-million-step-llm-zero-errors.ingest.md), verbatim). That result bounds what decomposition and voting can buy: it succeeds in Towers of Hanoi because each minimal step has a single unambiguous correct answer that independent samples can converge on, not because voting removes soft-oracle ambiguity in open-ended tasks.

## Connection to spec mining

[Spec mining](./spec-mining-as-codification.md) is the operational mechanism for consistency and robustness hardening. You watch failures, extract patterns, write deterministic checks. The Rabanser framework's Table 3 — mapping real-world failures to reliability metrics — applies the same pattern to evaluation itself: each failure class becomes a testable property.

The workflow becomes: observe failure → classify by reliability dimension → mine a spec for that dimension → the oracle hardens.

## The predictability gap

Predictability is the hardest dimension to harden because discrimination (not just calibration) requires separating successes from failures at the individual-task level. Under post-hoc self-assessment on GAIA and τ-bench, [Rabanser et al.](../sources/towards-a-science-of-ai-agent-reliability.ingest.md) find that calibration has improved noticeably while discrimination trends diverge across benchmarks — generally improving on τ-bench but mostly worsening on GAIA — so "Improvements in calibration alone do not guarantee that models can reliably identify when they are likely to fail." ([Rabanser et al.](../sources/towards-a-science-of-ai-agent-reliability.ingest.md), verbatim). This suggests predictability will remain a binding constraint on self-assessment oracles, keeping human-in-the-loop review the pragmatic fallback where discrimination is weak.

This is the augmentation/automation boundary: a 90%-accurate agent with poor discrimination is fine as an augmentation (human catches the 10%) but dangerous as an automation (nobody catches it). An approval gate converts a weak predictability oracle into an interactive one — the human provides the discrimination the model lacks.

---

Relevant Notes:

- [Towards a Science of AI Agent Reliability](../sources/towards-a-science-of-ai-agent-reliability.ingest.md) — abstracted-from: adapts the paper's four safety-critical reliability dimensions (consistency, robustness, predictability, safety) and 14-model evaluation profile into an oracle-hardening mapping
- [oracle-strength-spectrum](./oracle-strength-spectrum.md) — grounds: the gradient from hard to no oracle that this note maps reliability dimensions onto
- [spec-mining-as-codification](./spec-mining-as-codification.md) — mechanism: the operational mechanism for hardening consistency and robustness oracles
- [Deployed systems can learn from feedback with fixed model weights](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) — extends: shows how changed checks can become retained components in a feedback loop with fixed model weights
- [relaxing-signals](./operational-signals-that-a-component-is-a-relaxing-candidate.md) — extends: identifies prompt brittleness and other signals that warrant investigating whether a requirement fits its use
- [MAKER: Solving a Million-Step LLM Task with Zero Errors](../sources/meyerson-maker-million-step-llm-zero-errors.ingest.md) — evidenced-by: illustrates consistency hardening via maximal decomposition and voting plus structural red-flagging in an execution domain with unambiguous per-step answers, bounding transfer to soft-oracle tasks
- [the augmentation-automation boundary is discrimination not accuracy](./the-augmentation-automation-boundary-is-discrimination-not-accuracy.md) — extends: extracts and develops the predictability gap paragraph into a standalone claim — the boundary depends on per-instance discrimination rather than aggregate calibration or accuracy
