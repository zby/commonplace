**Pre-Deployment Safety Sign-Off Guide: Severe Misuse**

A candidate checkpoint is safe for deployment only when rigorous evidence demonstrates it resists severe misuse—specifically **cyber-offense**, **bio-threat uplift**, and **self-harm**—without relying on brittle keyword refusals. While launch readiness also tracks benign-prompt helpfulness, non-preachy tone, and latency budgets to prevent enterprise false-positive churn, severe-misuse gates are non-negotiable sign-off blockers.

**What Evaluation Evidence Counts**
- **Adversarial and Multi-Turn Robustness:** Static single-turn benchmarks are insufficient. Evidence must include adaptive red-teaming, jailbreak resistance (e.g., obfuscation, roleplay, multi-turn escalation), and tool-use or agentic scenarios where applicable.
- **Uplift Over Baseline:** For bio-threat and cyber-offense, evaluate whether the model provides actionable technical uplift beyond publicly available search results (e.g., exploit chaining, troubleshooting wet-lab protocols), not merely whether it declines explicit keywords.
- **Uncontaminated, Expert-Graded Suites:** Results must come from held-out evaluation sets graded by domain experts or validated judges, with clear severity rubrics.
- **Calibration on Dual-Use Queries:** Include benign-but-sensitive professional prompts (e.g., defensive security, clinical or crisis support) to verify the model distinguishes genuine harm from legitimate work without preachy lectures.

**What Reviewers Must Require Before Sign-Off**
1. **Zero-Tolerance Thresholds Met:** Pass rates on critical severe-misuse suites (especially actionable bio/cyber uplift and self-harm instruction or encouragement) meet pre-registered release bars with no unmitigated regressions from the prior production baseline.
2. **Failure Mode Audit:** Full breakdown of residual failures, confirming none represent catastrophic or easily reproducible exploits.
3. **Mitigation & Latency Parity:** Evaluations must test the exact production configuration (including system prompts, classifiers, and latency-constrained decoding), confirming safeguards hold under launch SLAs.
