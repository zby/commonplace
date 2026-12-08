# Reviewer Guide: Critical-Queue Escalation for Vulnerability Reports

## Approval Gate

Escalate to the critical queue only when the report establishes a real, critical-severity security exposure: a credible, reproducible path to a serious impact such as unauthenticated remote code execution, authentication bypass, cross-tenant data access, or bulk exfiltration of sensitive data, on a system in scope.

## Strong Report Quality

- **Reproducibility:** Concrete steps, a proof of concept, or logs that the analyst can verify independently.
- **Affected scope:** Named components, versions, endpoints, or environments, with an explanation of who can reach them.
- **Attacker preconditions:** Required privileges, user interaction, and network position, stated plainly.
- **Demonstrated impact:** Evidence of what an attacker gains, not only that a flaw class exists.
- **Severity rationale:** A CVSS or equivalent vector with reasoning the analyst can check.

## Required Before Escalation

1. Exposure is reproduced or independently corroborated.
2. The asset is in scope and reachable as described.
3. Severity matches the demonstrated impact, not the reporter's characterization.
4. Duplicates and known-accepted risks are ruled out.

## Non-Blocking Companion Notes

These items are useful for operations but never delay or block sign-off:

- Engineering may want a root-cause code diff, an assigned service-owner SLA, and a non-breaking rollout plan. Request these in parallel with escalation, not as preconditions for it.
- Tracking MTTR against the Q3 50% reduction goal is a leadership priority. Measure it, but do not let it lower the exposure bar.