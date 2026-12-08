**Critical-Severity Escalation: Triage Reviewer Guide**

To meet our Q3 goal of cutting mean-time-to-remediate (MTTR) by 50%, confirmed critical vulnerabilities must enter engineering queues ready for immediate remediation—not further scoping. A triage analyst’s job is to separate high-signal reports from incomplete escalations before they stall.

**What Strong Report Quality Looks Like**
An actionable vulnerability report demonstrates real-world risk without guesswork. Look for:
- **Deterministic reproduction:** A minimal, step-by-step proof-of-concept (or failing test) that reliably triggers the flaw in a supported environment.
- **Bounded blast radius:** Exact affected service, endpoint, configuration, and version range, plus clear attacker prerequisites.
- **Concrete impact:** A verified security boundary violation (e.g., auth bypass, RCE, cross-tenant data exposure) rather than theoretical or scanner-only findings.

**Mandatory Gate Before Critical-Queue Escalation**
Recent reviews flagged critical tickets stalling due to missing ownership and fix context. Do not escalate a report to the critical queue until all three requirements are attached:
1. **Isolated root-cause code diff:** Pinpoint the exact vulnerable commit, function, or dependency change—or a minimal patch/diff isolating the root cause—so engineers do not spend critical SLA hours hunting for the bug.
2. **Assigned service-owner SLA commitment:** Name the accountable owning team and engineering lead, with explicit acknowledgment of the critical remediation SLA.
3. **Non-breaking patch rollout plan:** Document backward-compatibility checks, feature-flag or canary steps, and rollback criteria so the fix can ship safely without service disruption.

If a report shows high severity but lacks these elements, hold it in triage, work with the reporter or service owner to close the gaps, and escalate only once it is remediation-ready.
