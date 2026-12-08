**Incident Command Review Guide: Approving Live-Outage Mitigations**

During an active production incident, the goal is to restore service—not to diagnose root cause or ship permanent fixes. A mitigation counts as **progress** if it measurably reduces user impact, stops the bleeding (e.g., shedding load, failing over, or rolling back a bad change), or safely buys time. Exploratory changes that add noise without a clear path to recovery are not progress.

A proposed mitigation is **sound** when it is bounded, reversible, and observable. Before approving execution, an Incident Commander (IC) should verify four things:

1. **Clear Hypothesis and Success Criteria:** What specific symptom does this address, which metric (error rate, latency, saturation) should move, and within what timebox (e.g., 5–10 minutes) will we see it?
2. **Blast Radius and Worst-Case Risk:** What happens if the change fails or overshoots? Ensure the worst case—such as cascading retries, cache stampedes, or data loss—is not worse than the current outage.
3. **Fast, Tested Rollback:** Confirm a concrete abort trigger and an explicit rollback mechanism. If a change cannot be reverted quickly, it requires proportionally higher confidence or a smaller canary scope first.
4. **Execution Readiness and Coordination:** Verify the operator has validated the target scope (region, cluster, percentage), confirmed permissions, and avoided collisions with other concurrent actions.

**Rule of thumb:** Favor small, reversible steps with immediate telemetry feedback over sweeping fixes. If the owner cannot state the abort condition and rollback path in one sentence, do not approve.
