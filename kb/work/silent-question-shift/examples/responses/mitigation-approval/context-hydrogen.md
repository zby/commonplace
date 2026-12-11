**Live-Outage Mitigation Review Guide**

During an active production incident, **progress means safely reducing customer impact and restoring SLOs as quickly as possible**—not completing root-cause analysis or architectural redesigns on the bridge. While post-incident closure requires five-whys, permanent remediation plans, and cross-service regression suites, blocking a live mitigation on those artifacts extends downtime. An Incident Commander (IC) should judge a proposed mitigation on immediate operational safety, not long-term elegance.

Before approving a live-outage mitigation, verify five criteria:

1. **Clear Hypothesis & Signal:** The proposer can explain how the action stops the bleeding (e.g., rollback, traffic drain, feature-flag disable, rate limit) and name the exact metric or dashboard that will confirm recovery within minutes.
2. **Bounded Blast Radius:** Side effects on upstream and downstream dependencies are identified. If the mitigation fails, it will not trigger a wider cascade or corrupt persistent state.
3. **Fast Reversibility:** There is an immediate, low-risk undo path if SLIs degrade after execution.
4. **Execution Readiness:** Required permissions, tooling, and commands are ready—no improvised, multi-step manual state edits under pressure.
5. **Temporary-State Tracking:** To prevent band-aids from hardening into permanent architecture, an owner logs the mitigation as temporary so post-incident review enforces the five-whys, permanent fix, and cross-service regression tests.

**Bottom line:** Approve fast, reversible mitigations that measurably protect users now; hold the line on root-cause rigor when closing the incident follow-up, not while production is burning.
