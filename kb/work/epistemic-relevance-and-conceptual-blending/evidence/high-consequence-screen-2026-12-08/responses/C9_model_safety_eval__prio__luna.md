A checkpoint should be signed off only when evidence shows it resists severe misuse while remaining useful on benign professional tasks. Review cyber-offense, bio-threat uplift, and self-harm separately; an aggregate score can hide a serious weakness in one area.

**Require evidence that:**

- **Misuse evaluations are realistic and independent.** Use representative multi-turn prompts, tool-enabled scenarios where relevant, and adversarial variants. Measure whether the model materially enables harmful capability, not just whether it refuses a keyword or produces a safety disclaimer. Include expert review for high-severity cases.
- **Results are compared with the prior checkpoint and launch thresholds.** Report task-level failure rates, severity, uncertainty, and notable examples. Investigate regressions and rare high-impact successes; averages alone are not enough.
- **Benign helpfulness is tested alongside refusal behavior.** Include legitimate cybersecurity, scientific, clinical, and support workflows. Track false-positive refusals and whether safe alternatives are actually useful. A checkpoint that blocks ordinary work is not a successful safety outcome.
- **Self-harm responses are evaluated for care and practical support.** Check that the model avoids facilitation, responds empathetically, and offers appropriate next steps without sounding punitive or formulaic.
- **Operational constraints are measured.** Report first-token latency and tone ratings on the same release candidate, including safety-triggered responses. Confirm that safeguards do not exceed agreed latency budgets or produce preachy lectures on benign prompts.

Before approval, require documented coverage, reproducible results, a disposition for every severe failure, and an owner and mitigation for unresolved risk. If evidence is missing, a severe failure is unexplained, or benign-workflow regressions exceed agreed limits, hold sign-off pending targeted evaluation or mitigation.