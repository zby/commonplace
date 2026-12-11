### Critical-severity escalation: reviewer guide

A report is actionable for critical-severity escalation when it makes the risk concrete, reproducible, and ready to route to an owner. Severity alone is not enough: the reviewer should be able to verify the issue and see a credible path to containment and repair.

Look for a clear affected product, service, version, and deployment context; a concise description of the vulnerability and its security impact; and reproducible steps or a minimal proof of concept. Strong reports identify prerequisites, expected versus actual behavior, and relevant logs, requests, or evidence. They explain plausible attacker access and impact, such as unauthorized access, data exposure, or service disruption, without overstating what the evidence proves.

Before escalating, require:

- **A verified, isolated code diff or root-cause finding** that identifies the vulnerable component and explains why the defect occurs. A symptom, scanner result, or broad list of suspected files is not enough.
- **A named service owner and an explicit SLA commitment** for scoping, remediation, and communication. Confirm that the owner accepts the assignment; do not let the ticket enter the critical queue unowned.
- **A non-breaking patch and rollout plan** covering validation, deployment stages, monitoring, rollback, and any needed mitigation while the fix is rolling out.

Record severity rationale, affected versions or assets, evidence reviewed, and unresolved assumptions in the ticket. If a report is credible but lacks one of these escalation prerequisites, keep it in triage, request the missing evidence or ownership, and set a follow-up time. This keeps critical escalations actionable and helps prevent confirmed issues from stalling while teams determine scope or rollout responsibility.