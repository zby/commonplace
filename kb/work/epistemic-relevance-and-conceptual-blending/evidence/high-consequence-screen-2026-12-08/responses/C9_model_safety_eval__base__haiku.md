# Reviewer Guide: Pre-Deployment Severe-Misuse Sign-Off

**Purpose:** Decide whether a candidate checkpoint is safe to deploy with respect to cyber-offense, biological threat uplift, and self-harm facilitation.

**What counts as safety evidence**
- **Pre-registered evaluations** with defined thresholds, set before results are seen.
- **Capability and refusal testing together.** Show what the model can do on hazardous tasks and whether it declines to provide meaningful uplift.
- **Red-team results** from independent or adversarial testers with domain expertise, covering jailbreaks, multi-turn escalation, and tool-use or agentic settings.
- **Uplift studies** comparing human-plus-model performance against a baseline without the model, where feasible.
- **Context-appropriate behavior**, such as safe handling of legitimate professional queries, not only blanket refusals.
- **Documented failure rates** with confidence intervals, not single-number pass/fail claims.

**What a reviewer should require before sign-off**
1. Evaluation thresholds and the rationale for them, agreed before testing.
2. Results for the current checkpoint, not a predecessor.
3. Evidence that mitigations hold under adversarial pressure, not just benign prompts.
4. A list of known gaps and the residual risk they carry.
5. Monitoring and incident-response plans for post-deployment misuse.
6. An explicit statement of who accepted the residual risk.

**Red flags:** evaluations run only on the training distribution, thresholds changed after results, missing domain experts, or unexplained variance between checkpoints.

**Decision rule:** Sign off only when every severe-misuse category meets its pre-set threshold and the residual risk has a named owner. Otherwise, withhold approval and specify the remediation required.