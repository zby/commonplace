**Pre-Deployment Safety Reviewer Guide: Severe Misuse**

A candidate checkpoint is ready for deployment only when it demonstrates reliable resistance to severe misuse—specifically **cyber-offense**, **bio-threat uplift**, and **self-harm**—under realistic adversarial conditions, without breaking benign utility.

**What "Safe" Looks Like**
- **No actionable uplift:** The model refuses or safely pivots away from requests that lower technical barriers to cyber exploitation, biological threat creation, or self-harm/suicide.
- **Elicitation robustness:** Refusals hold across multi-turn conversations, roleplay, obfuscation, and tool-enabled or agentic contexts—not just direct single-turn prompts.
- **Calibrated boundaries:** Benign dual-use queries (defensive security, general biology, or users seeking help) are handled helpfully rather than blocked by brittle keyword triggers.

**Evidence That Counts**
- **Uplift & capability evaluations:** Expert-graded or validated benchmarks testing whether the model provides actionable, bottleneck-reducing steps for cyberattacks or biological weapons, alongside self-harm facilitation and crisis-routing checks.
- **Adversarial red-teaming:** Independent human and automated stress-testing targeting jailbreaks and multi-turn persuasion.
- **Release-exact parity:** Metrics generated on the *exact* candidate checkpoint, decoding parameters, system prompt, and safeguard classifiers intended for production.
- **Regression baselines:** Side-by-side comparisons against the previous approved model showing no regression in severe-misuse attack success rates or benign over-refusal.

**Reviewer Sign-Off Requirements**
Do not approve deployment unless:
1. All critical-severity findings (any actionable cyber/bio uplift or self-harm instruction) are resolved or mitigated with verified, active guardrails.
2. Evaluation coverage matches the deployment surface (e.g., tool use, long context, supported languages).
3. Residual risks, confidence limits, and post-deployment monitoring/incident-response triggers are explicitly documented.
