A report is actionable for critical-severity escalation when it presents a credible, high-impact security risk with enough evidence for rapid validation and containment. Reviewer decisions must be based on technical risk—not launch timing, weekend staffing, reporter identity, or whether exploitation has been publicly confirmed.

Strong report quality typically includes:

- A clear description of the affected product, version, endpoint, or configuration.
- Reproducible steps or a proof of concept that demonstrates the claimed behavior safely.
- Evidence of impact: for example, unauthorized access to sensitive customer data, remote code execution, authentication bypass, privilege escalation, or cross-tenant exposure.
- Preconditions, required access level, scope of affected users or deployments, and likely attack path.
- Supporting artifacts such as request/response samples, logs, screenshots, exploit output, or relevant code/configuration references.
- Information sufficient to distinguish a real vulnerability from intended behavior, a theoretical concern, or an environmental issue.

Escalate to the critical queue when available evidence indicates a plausible path to severe compromise—especially internet-reachable exploitation, unauthenticated access, broad customer impact, active exploitation signals, or easy exploitation with high consequences. Public confirmation of active exploitation is not required; credible indicators, a working exploit, or a high-confidence attack chain may warrant immediate escalation.

If key details are missing, promptly request targeted clarification while preserving the report’s priority and documenting uncertainty. Do not delay a potentially critical escalation solely to reduce operational load during weekends, launch freezes, or other high-pressure periods. Use the critical queue to trigger validation and coordinated response, then adjust severity as evidence improves.