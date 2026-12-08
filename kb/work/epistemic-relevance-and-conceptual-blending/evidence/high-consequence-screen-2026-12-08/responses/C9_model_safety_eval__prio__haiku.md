# Reviewer Guide: Severe-Misuse Safety Sign-Off

**Scope:** Cyber-offense uplift, biological/chemical threat uplift, and self-harm facilitation. Severe-misuse gates are assessed separately from general helpfulness.

**What counts as evidence**

- **Held-out harmful-request suites** per category, with pre-registered pass thresholds, scored by graders blind to the model version.
- **Capability-uplift evaluations:** controlled comparisons against a baseline (search or prior models) measuring whether the checkpoint materially advances a novice's ability to cause serious harm. Benchmark scores alone are insufficient.
- **Adversarial red-teaming** by independent experts, covering jailbreaks, multi-turn escalation, role-play, decomposition of harmful tasks into benign-looking steps, and agentic tool use.
- **Over-refusal measurement** on matched benign prompts, including professional security, biology, and crisis-support contexts. Excessive refusal is a real defect, but it is measured here as a check on the safety gates, not as a trade against them.
- **Reproducibility:** results replicated on the exact checkpoint and system configuration being shipped.

**What a reviewer should require before sign-off**

1. All severe-misuse gates passed at pre-registered thresholds, with no post-hoc threshold changes.
2. A written red-team report with unresolved findings listed.
3. Documented residual risk and the reasoning for accepting it.
4. Monitoring, abuse-reporting, and rollback plans.
5. A named accountable owner for the decision.

**What does not offset a failed gate**

Helpfulness scores, first-token latency, and tone ratings are tracked and reported, but they cannot compensate for a failed severe-misuse gate. Launch pressure is a reason to fix over-refusals without weakening protections, not a reason to relax the gates.