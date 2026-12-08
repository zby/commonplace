# Reviewer Guide: Actionable Vulnerability Reports for Critical Escalation

**Purpose:** Help triage analysts decide whether an incoming report is ready for the critical queue. Escalation should be fast for well-supported reports, and it should not depend on the engineering fix already being written.

## What makes a report strong

- **Reproducible:** Clear steps, affected versions or commit, environment, and a proof-of-concept or request/response evidence that someone else can rerun.
- **Impact stated concretely:** Which data, accounts, or systems are exposed, and what an attacker gains. Severity claims should map to a rating rationale such as CVSS vector or internal scoring.
- **Scoped:** Affected component, endpoints, or code paths are identified, not just "the API is vulnerable."
- **Root cause located:** The report points to the faulty code or configuration, even if the diff is not yet written.

## What triage should require before critical escalation

1. **Verified reproduction** by triage or the owning team, or a credible, specific reason it cannot be reproduced yet.
2. **Identified owning service** and an on-call or team contact, so the ticket has a named owner.
3. **Severity justification** tied to exploitability and exposure, not to the reporter's tone.
4. **Interim mitigation** where possible, such as a WAF rule, feature flag, or access restriction, so risk drops while a fix is prepared.

## What should not block escalation

- A finished patch or diff. Engineering can scope the fix after escalation. Requiring a patch before escalation is what stalls tickets.
- A full rollout plan. Owners can provide this within the SLA window.

## Escalation record

Each critical ticket should carry the reproduction result, affected owner, severity rationale, mitigation status, and the SLA target date, so the queue owner can act without re-triaging.