**Critical-Severity Escalation: Triage Reviewer Guide**

Critical-queue escalation must be governed strictly by **substantive vulnerability validity**—whether a report demonstrates a real, high-impact security flaw—rather than downstream remediation readiness or operational considerations.

**What Counts as Strong Report Quality**
A strong incoming report establishes four core elements:
1. **Verified Exploitability:** A deterministic, minimal proof of concept (PoC) or step-by-step reproduction showing the vulnerability can be triggered against an in-scope target without implausible preconditions.
2. **Concrete Security Impact:** Demonstrated critical-tier consequences (e.g., unauthenticated remote code execution, privilege escalation, authentication bypass, or bulk sensitive data exposure) rather than theoretical risk or unverified scanner output.
3. **Clear Root Cause and Scope:** Precise identification of the affected endpoint, component, version, or trust boundary, explaining how the observed behavior violates an expected security invariant.
4. **Environment Clarity:** Explicit specification of required configurations, privileges, and dependencies so triage can assess real-world exposure.

**What Triage Analysts Must Require Before Escalating**
Before moving a ticket to the critical queue, the analyst must independently:
- **Reproduce the PoC** in a controlled or representative environment and confirm the stated impact.
- **Validate severity** based on exploitability, blast radius, and attacker prerequisites in production.
- **Confirm asset scope** to ensure the affected component is active and in-scope.

**Separation of Concerns**
Do not gate critical escalation on isolated code diffs, service-owner SLA commitments, or non-breaking patch rollout plans. Those belong to post-escalation remediation; delaying critical triage until a fix is scoped risks leaving active, high-severity exposures unaddressed.
