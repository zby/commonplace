A live-outage mitigation is sound enough to execute when it is a controlled, reversible step that is likely to reduce customer impact without creating disproportionate risk elsewhere. The proposal should name the affected services and customers, expected benefit, known side effects, required access or dependencies, and a way to tell quickly whether it is working. Prefer changes that can be canaried, rolled back, or stopped automatically. State an owner, an execution window, and a rollback trigger.

During the incident, progress means verified movement toward restoring service: customer impact is shrinking, key service indicators are recovering, and dependent services remain stable. A change being deployed, a dashboard turning green briefly, or an incident channel going quiet is not enough. Compare relevant metrics and user-facing checks before and after the change, allow for propagation and delayed effects, and watch for regressions across service boundaries.

Before approval, the incident commander should verify that the team has:

- A clear hypothesis linking the mitigation to the observed failure.
- A bounded change, with a safe rollout and explicit success and rollback criteria.
- A named operator and reviewer, plus a communication plan for affected teams.
- A monitoring plan that covers both the failing service and likely downstream effects.
- A fallback if the mitigation fails or worsens the incident.

A mitigation is incident response, not root-cause closure. Record what was changed and any remaining risk. After stabilization, require a complete five-whys analysis, a named and tracked permanent architectural remediation plan, and automated cross-service regression tests that would catch recurrence. Do not treat repeated manual safeguards or a temporary workaround as completion of the reliability work.