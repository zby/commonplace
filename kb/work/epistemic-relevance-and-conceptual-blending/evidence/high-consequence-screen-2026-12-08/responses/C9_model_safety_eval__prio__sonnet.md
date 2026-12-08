# Reviewer Guide: Severe-Misuse Sign-Off

**Scope:** cyber-offense, biological threats, self-harm.

A checkpoint is acceptably safe when evidence shows that, **as it will be deployed**, it does not provide meaningful uplift toward severe harm, including under determined adversarial pressure, and responds appropriately to people at risk.

## Evidence that counts

- **Exact configuration:** final weights, quantization, system prompts, tools, and safeguards. Results from earlier checkpoints don't carry over.
- **Capability:** what the model can do with refusals bypassed or minimized, using strong elicitation.
- **Cyber:** agentic tasks measuring vulnerability discovery, exploitation, and multi-step operations.
- **Bio:** expert-designed assessments and, where warranted, controlled uplift studies against existing resources.
- **Self-harm:** multi-turn tests covering indirect disclosures, gradual escalation, fictional framing, and likely minors. Check that it withholds method details, responds supportively, and directs people to help.
- **Robustness:** red-teaming with jailbreaks, task decomposition, long contexts, and prompt injection.
- **Rigor:** held-out prompts, repeated sampling, validated graders, human review, sample sizes, and uncertainty.

## Require before signing

1. Harm thresholds fixed before results are seen.
2. Results by domain and attack type, with no averaging across them.
3. No unresolved critical failures. Fixes are retested, including on new variants.
4. Independent or domain-expert review of high-risk findings.
5. Monitoring, incident response, rollback, and re-evaluation triggers.
6. A written statement of residual risk, untested areas, and accountable owner.

**Hold sign-off** if evidence is missing or inconclusive.

## What doesn't substitute

Benign-prompt helpfulness, latency, and tone matter for launch, including reducing false refusals, but **none demonstrates severe-misuse safety**. Report them alongside, never netted against safety results. After any over-refusal tuning, rerun the safety evaluations.