# Reviewer Guide: Actionable Vulnerability Reports for Critical Escalation

A report is actionable when an engineer can reproduce the issue, understand its cause, and start a fix without re-triaging it. Escalate to the critical queue only when the report meets the requirements below.

**Strong report quality includes:**
- **Reproducible evidence:** exact steps, environment, affected version or commit, and a proof of concept or failing test.
- **Verified impact:** what an attacker gains, under what preconditions, and whether it is reachable in production.
- **Root cause:** the specific component and code location, ideally with an isolated diff or code pointer showing the defect.
- **Severity rationale:** a scoring justification that matches the demonstrated impact, not the reporter's assumption.

**Before escalating to critical, the analyst should require:**
1. **Confirmed reproduction** by triage or the owning team, or a clear note on what could not be reproduced.
2. **Root-cause pointer** to file and line, or the component if the cause is still open.
3. **Named service owner** who accepts the ticket and commits to an SLA date.
4. **Patch plan** that is non-breaking, with a rollout approach (feature flag, staged deploy, or compatibility shim) and a rollback step.
5. **Verification criteria:** a regression test or re-test procedure that proves the fix.
6. **Interim mitigation** if the fix will take longer than the critical SLA.

**Guardrail:** Do not raise severity to meet MTTR targets. A ticket that lacks verified impact belongs in a lower queue with a stated gap list, so it does not stall the critical queue. Triage should document what is missing and request it from the reporter, not assume it.