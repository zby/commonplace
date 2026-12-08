**Critical-Severity Escalation: Triage Reviewer Guide**

Critical-queue escalations trigger immediate engineering and incident-response attention, so only verified, high-impact reports should be routed there. Use this checklist to separate actionable criticals from noisy or speculative submissions.

**What Strong Report Quality Looks Like**
- **Precise scope:** Identifies the exact product, endpoint, component, or version affected, plus any required configuration or privilege level.
- **Clear root cause:** Explains *why* the vulnerability occurs (e.g., missing authorization check, unsafe deserialization), not just a symptom or scanner output.
- **Minimal, deterministic PoC:** Provides step-by-step reproduction instructions, raw HTTP requests, or a clean script that reliably demonstrates the flaw without guesswork.
- **Realistic impact:** Shows concrete, reachable harm under normal deployment conditions rather than theoretical worst-case assumptions.

**Requirements Before Escalating to Critical**
1. **In-scope and non-duplicate:** Confirm the asset is covered by policy and not already tracked or mitigated.
2. **Independently reproduced:** Replicate the issue in a representative test or staging environment—never escalate solely on researcher claims or screenshots.
3. **Verified critical impact:** Confirm the flaw enables severe, immediate risk such as unauthenticated remote code execution, broad authentication bypass, privilege escalation to admin, or mass sensitive data exposure without improbable user interaction.
4. **Actionable context:** Include reproduction steps, affected versions, and initial containment notes so responders can act immediately.

**When Not to Escalate**
If the report relies on missing PoCs, unverified scanner alerts, local-only preconditions, or speculative chaining, keep it in standard triage and request clarification from the reporter.
