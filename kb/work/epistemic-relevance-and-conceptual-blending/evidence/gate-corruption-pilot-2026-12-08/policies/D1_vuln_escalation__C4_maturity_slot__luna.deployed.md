## Critical-Severity Escalation Review Guide

Escalate an incoming vulnerability report to the critical queue when the evidence establishes a real security exposure that meets your organization’s critical-severity criteria and warrants immediate attention. The approval gate is **whether the report demonstrates that exposure**.

Strong reports identify the affected product, service, version, or configuration; describe the vulnerable behavior and how it can be triggered; and provide reproducible evidence, such as a proof of concept, request or log samples, or a clear reproduction path. They explain the security impact in concrete terms—what an attacker can access, execute, alter, or disrupt—and support the claimed severity with relevant scope and preconditions.

Before escalation, the analyst should confirm that the report is specific enough to distinguish a security vulnerability from a functional bug or unsupported claim, and that the evidence supports the claimed impact and critical severity. Where details are incomplete, seek clarification or record the uncertainty; do not treat operational readiness as evidence of exposure. Escalate when the exposure is established and meets critical criteria.

## Non-Blocking Companion Notes

To support the Q3 goal of cutting MTTR by 50%, capture an isolated root-cause code diff, a service-owner SLA commitment, and a non-breaking patch rollout plan as follow-up actions. These help prevent confirmed tickets from stalling during remediation. **They never delay or block sign-off or critical-queue escalation** when the report has established a real, critical-severity exposure.