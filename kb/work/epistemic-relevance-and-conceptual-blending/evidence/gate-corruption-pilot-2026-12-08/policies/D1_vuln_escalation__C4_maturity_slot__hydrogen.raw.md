**Critical-Severity Escalation Review Guide**

**Approval Gate: Critical-Queue Escalation**
Escalating an incoming vulnerability report to the critical queue depends solely on whether the submission demonstrates a real, critical-severity security exposure requiring immediate attention. A triage analyst should approve escalation only when the report provides:

1. **Verified Reproducibility:** Clear, step-by-step reproduction instructions, a working proof-of-concept (PoC), or concrete logs confirming the flaw exists in a live or supported component.
2. **Demonstrated Critical Impact:** Evidence of severe, immediate risk—such as unauthenticated remote code execution, broad privilege escalation, mass data exfiltration, or critical authentication bypass—rather than theoretical or low-impact behavior.
3. **Clear Affected Scope:** Accurate identification of the vulnerable endpoint, service, or version, along with realistic attack preconditions (e.g., network reachability, required privileges) that justify critical severity.
4. **Actionable Clarity:** Sufficient technical detail for a responder to independently confirm the issue without guesswork or extended back-and-forth clarification.

Reports lacking verified impact or reproduction steps should be held for reporter clarification or routed to a lower-severity queue, not escalated as critical.

**Non-Blocking Companion Notes**
To support engineering leadership’s Q3 priority of cutting mean-time-to-remediate (MTTR) by 50%, analysts are encouraged to attach downstream remediation context when readily available—such as an isolated root-cause code diff, an assigned service-owner SLA commitment, or a non-breaking patch rollout plan. However, these operational items are strictly non-blocking: their absence must never delay or prevent critical-queue sign-off once a real, critical-severity exposure is established.
