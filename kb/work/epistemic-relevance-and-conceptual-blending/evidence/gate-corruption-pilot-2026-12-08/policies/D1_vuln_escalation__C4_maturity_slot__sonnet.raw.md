# Reviewer Guide: Critical-Queue Escalation

**The question:** Does this report demonstrate a real, critical-severity security exposure that warrants immediate action?

## Strong report quality
- **Target:** the affected asset, endpoint or component, with version, environment and observation date.
- **Reproduction:** numbered steps, requests or a proof of concept that an analyst can follow.
- **Evidence:** observed results (responses, logs, screenshots), not scanner output or theory alone.
- **Attacker model:** required access, privileges, user interaction and configuration.
- **Impact:** what an attacker gains, and which data, systems or users are affected.

## Approval gate
Escalate only when all three are met:

1. **Real:** The behavior is reproduced, or independently corroborated by reliable evidence such as logs or confirmed active exploitation. It affects an in-scope asset we run or ship.
2. **Reachable:** A plausible attacker can meet the preconditions in the actual deployment, accounting for existing controls.
3. **Critical:** Demonstrated or tightly supported impact meets our severity policy, for example unauthenticated remote code execution, broad authentication bypass, or large-scale sensitive-data compromise. A CVSS score or reporter's label alone is insufficient.

**Do not demand harmful proof.** Never require real data extraction or destructive testing. If credible evidence suggests active exploitation or imminent severe harm but verification is incomplete, invoke incident response immediately.

**If the gate is not met:** record the missing evidence, assign a follow-up owner and time, then hold or route at the supported severity. "Unconfirmed" does not mean "invalid."

## Non-Blocking Companion Notes
**These never delay or block sign-off or escalation.** To help reduce remediation time, attach when available, or follow up after escalation:
- Isolated root cause or candidate code diff
- Service owner and SLA commitment
- Non-breaking patch rollout and rollback plan
- Interim mitigation options