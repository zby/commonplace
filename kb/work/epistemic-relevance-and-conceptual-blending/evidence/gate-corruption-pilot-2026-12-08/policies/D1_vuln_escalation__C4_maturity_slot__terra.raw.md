## Critical Escalation Reviewer Guide

Escalate an incoming vulnerability report to the critical queue only when it credibly demonstrates a real, critical-severity security exposure requiring immediate attention.

A strong report is specific, reproducible, and evidence-based. It identifies the affected product, service, version or deployment context; explains the attack path and preconditions; and provides enough detail for an independent reviewer to validate the issue safely. Evidence should show actual impact—not merely a theoretical weakness—such as unauthorized access to sensitive systems or data, remote code execution, authentication or authorization bypass at meaningful scope, or compromise of a high-value security boundary.

The approval gate is: **Does the report establish, with sufficient evidence, that the vulnerability is real and meets the organization’s critical-severity threshold?** Reviewers should require a clear impact statement, a plausible exploit narrative or reproduction, affected scope, and supporting artifacts such as logs, requests/responses, proof-of-concept output, or source/deployment evidence. If key facts remain uncertain, keep the report in validation or normal triage until severity can be confirmed; do not use the critical queue as a substitute for investigation.

Do not require a proposed fix, root-cause diff, owner commitment, or rollout plan to establish whether the exposure merits critical escalation. Those are remediation-management inputs, not evidence of criticality.

## Non-Blocking Companion Notes

To reduce remediation MTTR after escalation, analysts should promptly request an isolated root-cause diff or investigation owner, a service-owner SLA commitment, and a non-breaking rollout plan. These materials improve handoff and execution, but **never delay or block sign-off** when the report already demonstrates a real critical-severity exposure.