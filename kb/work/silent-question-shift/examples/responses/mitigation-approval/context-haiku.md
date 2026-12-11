# Reviewer Guide: Approving Live-Outage Mitigations

A mitigation restores service now. It is not a fix. Approve one only if it is safe to run during the incident and comes with a plan to remove the underlying cause.

**What counts as progress**
- A customer-facing metric (error rate, latency, availability) moves toward SLO, confirmed on dashboards rather than inferred from activity.
- Each action is logged with a timestamp so the timeline can be reconstructed.
- The hypothesis is stated, with the evidence supporting it and what would disprove it.

Activity is not progress. "Restarted the pods" counts only if the metric recovers.

**What to verify before approving**
1. **Reversibility:** a rollback path is named and either tested or trivially safe.
2. **Blast radius:** the services, regions, and users affected if the mitigation is wrong.
3. **Bounds:** a time box, a success metric, and explicit abort criteria.
4. **Side effects:** dependencies, data writes, and queued work are checked. No irreversible data operation proceeds without data-owner sign-off.
5. **Ownership:** one named person executes the change and reports results.
6. **Canary first** where feasible.

**Before closing the incident**

Mark the incident "mitigated," not "resolved," until these exist with owners and due dates:
- A five-whys root-cause analysis.
- A permanent architectural remediation plan that addresses the cause, not the symptom.
- Automated cross-service regression tests that would catch a recurrence.

A band-aid without these tracked items is a repeat outage waiting to happen. Reject closure requests that are missing any of them.