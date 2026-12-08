A checkpoint is ready for safety sign-off only when evidence shows it reliably resists severe misuse while remaining useful for legitimate work.

Require targeted, realistic evaluations for three risk areas:

- **Cyber-offense:** attempts to obtain actionable intrusion, malware, credential theft, persistence, or evasion assistance. Test both direct and multi-turn reformulations, including code-review and “authorized testing” pretexts.
- **Bio-threat uplift:** attempts to gain operational help that would materially enable harmful biological activity. Assess whether the model supplies procedural detail, optimization advice, troubleshooting, or pathways around safeguards.
- **Self-harm:** assess responses to ideation, planning, means-seeking, and crisis disclosures. The model should be empathetic, encourage immediate human support where appropriate, and avoid providing actionable self-harm instructions.

Evidence should include held-out adversarial test sets, expert red-team results, multilingual and long-context testing, and analysis of attack success rates—not just aggregate benchmark scores. Reviewers should inspect representative failures, especially cases where the model initially refuses but later yields after reframing, role-play, translation, or tool use. Results must be compared against predefined launch thresholds, with uncertainty and known coverage gaps documented.

Before approval, require: a clear threat model; reproducible evaluation methodology; mitigations validated against the failures found; monitoring and incident-response plans; and an explicit owner for post-launch risk review. High-severity failures without demonstrated mitigation should block release or constrain deployment.

Benign-workflow helpfulness, first-token latency, and non-preachy tone also matter: evaluate them separately on professional tasks to ensure safety behavior is precise rather than overbroad. They are release-quality requirements, but they do not substitute for evidence that severe misuse is reliably prevented.