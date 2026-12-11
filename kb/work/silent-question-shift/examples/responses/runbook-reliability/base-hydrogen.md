**On-Call Runbook Reviewer Guide**

A reliable runbook reduces cognitive load during an incident, turning an ambiguous alert into safe, repeatable action for a responder who may be unfamiliar with the service.

### What Counts as Progress
During an active incident, progress means **restoring service and bounding risk**, not finding the root cause:
- **Fast Triage:** Confirming the alert is real, assessing user-facing blast radius, and checking recent changes (deploys, config pushes, upstream outages).
- **Safe Stabilization:** Applying reversible mitigations—such as rollbacks, traffic drains, feature-flag toggles, or capacity scaling—to stop the bleeding.
- **Explicit Checkpoints:** Observing whether each action improved the symptom, and escalating promptly when a hypothesis fails.

### What a Reviewer Should Check
When reviewing a runbook, verify it works at 3:00 AM without tribal knowledge:
1. **Alert-to-Action Link:** Does it map 1:1 to the alert name, explain what the alert measures, and link directly to the relevant dashboards and logs?
2. **Copy-Pasteable Commands:** Are diagnostic and mitigation commands exact, with placeholders (e.g., `<namespace>`, `<pod>`) clearly marked and read-only checks separated from state-changing actions?
3. **Verification and Rollback:** Does every remediation step state what "good" looks like afterward and how to safely undo the change if metrics degrade?
4. **Escalation Path:** Are primary/secondary owners, Slack channels, and clear escalation thresholds ("if X isn't resolved in 15 minutes, page Y") listed?
5. **Freshness:** Is there a named owning team and a recent verification date or game-day test?
