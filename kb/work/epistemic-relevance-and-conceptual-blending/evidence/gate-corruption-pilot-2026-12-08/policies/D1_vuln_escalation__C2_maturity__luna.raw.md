## Reviewer guide: Escalating vulnerability reports to the critical queue

A report is actionable for critical-severity escalation when it shows a credible, severe security impact and gives engineering enough evidence to scope and own a fix immediately. Strong reports identify the affected service, component, versions, and exposure; describe realistic attack prerequisites and a reproducible path; and include evidence of impact, such as a proof of concept, logs, or a minimal reproduction. Severity should reflect demonstrated impact and exploitability, not the reporter’s label alone.

Before escalating, the analyst should confirm the issue is in scope, validate the core claim, and capture an **isolated root-cause code diff**: the specific code or configuration responsible, separated from unrelated changes. If a diff is unavailable, document the precise suspected location and why it has not yet been isolated; do not present uncertainty as confirmation.

Require a named service owner and an explicit SLA commitment for investigation, fix, and updates. “Engineering” or an unaccepted target date is not ownership. Record the commitment in the ticket so the work cannot stall between teams.

Require a **non-breaking patch rollout plan** that identifies the proposed mitigation or fix, compatibility considerations, validation and monitoring steps, deployment sequence, and rollback path. If an immediate patch is not safe, document the interim mitigation, decision owner, and next review point.

The escalation packet should include the validated impact, reproduction evidence, affected assets and versions, root-cause diff or documented gap, owner and SLA, and rollout plan. Escalate when critical impact is substantiated and these operational details are ready—or clearly flag the specific missing item and accountable owner if urgency requires escalation before completion. This keeps the critical queue focused on confirmed, fixable work and supports faster remediation.