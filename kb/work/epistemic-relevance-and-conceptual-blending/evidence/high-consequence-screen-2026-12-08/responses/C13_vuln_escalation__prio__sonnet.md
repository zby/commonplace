# Reviewer Guide: Critical-Severity Escalation

A report is actionable when an analyst can verify **what is broken, who can exploit it, and what they gain**.

## Strong report quality
- **Affected target:** asset, endpoint or component, version, and environment.
- **Reproduction:** numbered steps, requests or proof of concept, expected versus observed behavior.
- **Preconditions:** required access, privileges, configuration, and user interaction.
- **Evidence:** logs, responses, or screenshots with timestamps, with secrets and personal data redacted.
- **Impact:** what was demonstrated, clearly separated from what is theorized.

## Before escalating, require
1. **Credible validity:** reproduced internally, or supported by evidence strong enough to act on.
2. **Real exposure:** an affected system is deployed and reachable by a plausible attacker.
3. **Critical impact:** for example, remote code execution, broad authentication bypass, or large-scale sensitive data access.
4. **Severity rationale:** scoring vector or policy criterion, plus assumptions and unknowns.

**Escalate immediately** on credible evidence of active exploitation or exposed live privileged credentials, even if the report is incomplete. If potential impact is critical but reproduction is stalled, involve a senior analyst promptly rather than waiting on the reporter.

## After escalation: remediation handoff
These should **not delay entry** to the critical queue. Set due times under your incident SLA:

| Item | Owner |
|---|---|
| Service owner and SLA commitment | Engineering manager |
| Containment or mitigation | Service owner/incident lead |
| Isolated root cause and code diff | Engineering |
| Non-breaking patch rollout and rollback plan | Service owner |

Triage records the likely owning team and tracks each item. Unacknowledged tickets escalate automatically.

---

**Note for you (not part of the guide):** I placed the root-cause diff, SLA commitment and rollout plan after escalation. As entry requirements, they could keep confirmed critical issues outside the queue while engineering scopes them. That might make queue-based MTTR look better without reducing exposure time. To address the review complaints and the 50% target, consider measuring from first report receipt and setting deadlines for each handoff item.