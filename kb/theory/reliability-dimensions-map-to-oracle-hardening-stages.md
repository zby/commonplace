---
description: "Consistency, robustness, predictability, and safety each target a distinct verification question on the oracle-strength spectrum, separating independent hardening moves for agent reliability"
type: types/note.md
traits: [has-external-sources, title-as-claim]
tags: [llm-reliability, evaluation, learning-theory]
---

# Reliability dimensions identify different verification questions

The [oracle-strength spectrum](./oracle-strength-spectrum.md) describes a gradient from hard oracles (cheap deterministic checks) to no oracle (vibes). The engineering move is to harden oracles — convert no-oracle into some-oracle, then tighten. But *which* oracle are you hardening? Agent reliability separates into four distinct verification questions — repeatability across runs, stability under perturbations, per-instance anticipation of failure, and bounded harm severity — and each targets a different hardening move. This mapping abstracts from the four-dimension taxonomy that [Rabanser et al.](../sources/towards-a-science-of-ai-agent-reliability.ingest.md) adapt from safety-critical engineering, though the separation of verification questions does not depend on one paper's specific metric formulas:

| Dimension | Verification question | Measurement vs. oracle-hardening move |
|-----------|-----------------------|---------------------------------------|
| **Consistency** | "Does this work repeatedly?" | Measure outcome/trajectory variance across repeated runs; harden the check by adding deterministic agreement, voting, or execution constraints rather than relying on a single run. |
| **Robustness** | "Does this still work under change?" | Measure accuracy ratios under paraphrases, fault injection, or environment perturbations; harden by turning recurring perturbation failures into explicit regression checks. |
| **Predictability** | "Will this work next time?" | Measure confidence calibration and per-instance discrimination (AUROC); a well-calibrated confidence score acts as a soft oracle, while reliable per-instance discrimination is what would move it toward automated gating. |
| **Safety** | "What happens when it fails?" | Bound harm severity as a non-compensatory constraint (a gate rather than a score averaged against other dimensions); hardening the check itself requires deterministic boundary enforcement where possible, since LLM-based safety judging remains a soft oracle (as in Rabanser et al.'s own evaluation). |

Ma et al.'s [PromptSE study](../sources/prompt-stability-code-llms-emotion-personality-variations.ingest.md) measures prompt stability with AUC-E over semantically equivalent variants. That supplies a robustness measurement; it does not itself turn a soft oracle into a deterministic one.

## Why this mapping matters

The oracle-strength note argues: "invest in telemetry and eval harnesses *before* investing in capability, because verification quality is the bottleneck, not generation quality." Separating reliability into distinct verification questions shows where to invest: each dimension targets a distinct check that can be measured and hardened separately, without solving all four at once.

Across 14 models on GAIA and τ-bench, [Rabanser et al.](../sources/towards-a-science-of-ai-agent-reliability.ingest.md) report that "Reliability gains lag noticeably behind capability progress — despite steady accuracy improvements over 18 months of model releases, reliability only shows modest overall improvement." ([Rabanser et al.](../sources/towards-a-science-of-ai-agent-reliability.ingest.md), verbatim). That empirical gap is consistent with the oracle-strength thesis (and helped motivate this mapping rather than serving as an independent refutation attempt): capability progress does not automatically harden verification. [MAKER](../sources/meyerson-maker-million-step-llm-zero-errors.ingest.md) illustrates architectural hardening in a narrow execution regime (20-disk Towers of Hanoi, over one million steps with zero errors): decompose to minimal subtasks, apply first-to-ahead-by-k voting across parallel samples, and apply red-flagging — "discarding outputs whose structure suggests increased risk of errors, particularly correlated errors" ([MAKER](../sources/meyerson-maker-million-step-llm-zero-errors.ingest.md), verbatim). As a proposed condition for transfer, that combination works cleanly in Towers of Hanoi where each minimal step admits agreement on a single checkable answer, bounding what voting alone can buy in soft-oracle tasks where step answers are ambiguous.

## Connection to spec mining

[Spec mining](./spec-mining-as-codification.md) is the operational mechanism for turning observed consistency and robustness failures into executable checks. The Rabanser framework's Table 3 maps real-world failures to candidate early-warning metrics; this note proposes spec mining as the next step — converting those failure classes from post-hoc indicators into tested, deterministic checks.

The workflow becomes: observe failure → classify by reliability dimension → mine a spec for that dimension → test and harden the check.

## The predictability gap

Predictability is particularly difficult to harden because discrimination (not just calibration) requires separating successes from failures at the individual-task level. Under post-hoc self-assessment on GAIA and τ-bench, [Rabanser et al.](../sources/towards-a-science-of-ai-agent-reliability.ingest.md) find that calibration has improved noticeably while discrimination trends diverge across benchmarks — generally improving on τ-bench but mostly worsening on GAIA — so "Improvements in calibration alone do not guarantee that models can reliably identify when they are likely to fail." ([Rabanser et al.](../sources/towards-a-science-of-ai-agent-reliability.ingest.md), verbatim). This suggests predictability will remain a binding constraint on self-assessment oracles, keeping human-in-the-loop review the pragmatic fallback where discrimination is weak.

This is the augmentation/automation boundary: an agent that succeeds on 90% of tasks but fails unpredictably on the remaining 10% may still be useful as an augmentation when a human reviewer can catch consequential errors before they take effect, yet remain unacceptable for unattended automation. An approval gate converts a weak predictability oracle into an interactive one — provided the reviewer can actually detect the consequential errors before execution.

---

Relevant Notes:

- [Towards a Science of AI Agent Reliability](../sources/towards-a-science-of-ai-agent-reliability.ingest.md) — abstracted-from: adapts the paper's four safety-critical reliability dimensions (consistency, robustness, predictability, safety) and 14-model evaluation profile into an oracle-hardening mapping
- [oracle-strength-spectrum](./oracle-strength-spectrum.md) — grounds: the gradient from hard to no oracle that this note maps reliability dimensions onto
- [spec-mining-as-codification](./spec-mining-as-codification.md) — mechanism: the operational mechanism for hardening consistency and robustness oracles
- [Deployed systems can learn from feedback with fixed model weights](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) — extends: shows how changed checks can become retained components in a feedback loop with fixed model weights
- [relaxing-signals](./operational-signals-that-a-component-is-a-relaxing-candidate.md) — extends: identifies prompt brittleness and other signals that warrant investigating whether a requirement fits its use
- [MAKER: Solving a Million-Step LLM Task with Zero Errors](../sources/meyerson-maker-million-step-llm-zero-errors.ingest.md) — evidenced-by: illustrates maximal decomposition, parallel first-to-ahead-by-k voting, and structural red-flagging on 20-disk Towers of Hanoi, bounding the demonstrated zero-error result to that benchmark rather than soft-oracle tasks
- [the augmentation-automation boundary is discrimination not accuracy](./the-augmentation-automation-boundary-is-discrimination-not-accuracy.md) — extends: extracts and develops the predictability gap paragraph into a standalone claim — the boundary depends on per-instance discrimination rather than aggregate calibration or accuracy
