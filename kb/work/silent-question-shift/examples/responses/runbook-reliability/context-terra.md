A reliable on-call runbook helps a responder safely move an alert from page to resolution with minimal guesswork—and ideally without repeating manual work next time.

A reviewer should check that the runbook:

- States the alert’s purpose, customer impact, severity, and likely symptoms. If the alert is low-signal or has no actionable response, it should be marked for tuning or retirement rather than documented around.
- Gives clear first actions: confirm the condition, assess scope, identify affected services or customers, and link to the relevant dashboards, logs, traces, and owners.
- Uses tested, copy-paste-safe commands with expected outputs and decision points. Avoid vague instructions such as “investigate the logs.”
- Separates mitigation from root-cause repair, including rollback or escalation criteria and explicit safety limits for any production action.
- Identifies automation: existing auto-remediation, how to verify it ran, and the fallback if it fails. Repeated manual mitigation is not a completed solution; it should create a tracked automation or alert-improvement follow-up.
- Includes an escalation path with ownership, response expectations, and the information to provide.

Progress means reducing uncertainty or customer impact: confirming whether the alert is real, narrowing the blast radius, restoring service, or proving automated recovery succeeded. It does not mean merely collecting screenshots, restarting components without evidence, or documenting a workaround.

Finally, reviewers should verify that the runbook was exercised recently, links and commands still work, and the alert’s paging threshold remains actionable. The best runbooks make the safe response routine—and make future pages less likely.