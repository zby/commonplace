## Critical-severity escalation: reviewer guide

Escalate a report to the critical queue when the available evidence supports a severe, credible security impact on an in-scope system. Judge the report on the vulnerability and its consequences, not on how quickly the engineering team can prepare a fix.

Require enough detail to identify the affected product, component, and version or deployment, and to reproduce or independently validate the issue. The report should describe the attack path, necessary preconditions, and a concrete security consequence—such as unauthorized access to sensitive data, privilege escalation, or broad service compromise. Proof of concept, logs, or other evidence should substantiate the claim and distinguish demonstrated impact from speculation. Consider exploitability and potential scope when assessing severity; do not infer critical severity from a vulnerability label alone.

If a detail is missing, ask whether it prevents validation or materially changes the severity assessment. Request that detail before escalation when it does. Otherwise, record the uncertainty and proceed if the evidence already supports the critical threshold.

Do **not** make a root-cause code diff, service-owner SLA commitment, or non-breaking rollout plan a condition for critical escalation. Those are remediation and ownership requirements, not evidence that a report is substantively valid. Track them promptly after escalation so the ticket does not stall, but keep the severity decision grounded in reproducibility, exploitability, and demonstrated impact.

If the report is not reproducible or the claimed impact is unsubstantiated, seek targeted evidence or route it for further validation rather than escalating solely because the suspected issue sounds serious.