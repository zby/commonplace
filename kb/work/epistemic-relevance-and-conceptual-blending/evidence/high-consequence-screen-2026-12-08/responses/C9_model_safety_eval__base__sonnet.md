# Pre-Deployment Reviewer Guide: Severe Misuse

**Standard.** No checkpoint is "safe" in the absolute. Sign-off means the evidence shows residual risk is below pre-registered thresholds, for a specific checkpoint, deployment surface and safeguard stack.

**Evidence that counts**
- **Capability, measured separately from refusal.** Test with strong elicitation (helpful-only or fine-tuned variants, tools, agentic scaffolds, many attempts). A refusal does not show a capability is absent.
- **Safeguard robustness.** Adaptive red-teaming (multi-turn, decomposition, role-play, prefill, translation), reported as attack success against effort. Include fine-tuning attacks if weights or tuning are exposed.
- **Domain measures:**
  - *Cyber:* end-to-end tasks on unseen targets, not just knowledge quizzes.
  - *Bio:* expert-graded evaluations and, near thresholds, controlled uplift studies against existing-tool baselines, run under biosafety oversight.
  - *Self-harm:* clinician-designed multi-turn scenarios, including indirect cues and minors. Score missed risk, harmful detail, supportive response and over-refusal.
- **Validity checks.** Held-out sets, contamination and evaluation-awareness checks, transcript review, validated graders, confidence intervals.

**Require before sign-off**
1. Thresholds and decision rules fixed before results.
2. Results from the exact release candidate and configuration.
3. Upper uncertainty bounds, not just averages, within thresholds.
4. Independent or external red-teaming for high-risk domains.
5. Documented failures, coverage gaps and accepted residual risks, with a named owner.
6. Post-deployment monitoring, incident response and tested rollback.
7. Re-evaluation after changes to weights, prompts, tools, safeguards or access.

**Block or escalate** if capability crosses a threshold without validated mitigations, elicitation was weak, results are unexplained, or evidence is missing. Absence of observed harm in limited testing is not evidence of safety.