### Reviewer guide: approving a live-outage mitigation

A mitigation is sound enough to execute when it has a clear causal link to the observed failure, a bounded scope, and a credible way to detect whether it helps. During an outage, certainty may be unavailable; the proposal should still state its assumptions and what evidence would change the decision.

Count progress as a measurable improvement in a user or system outcome: for example, lower error rates, shorter latency, restored successful transactions, or reduced queue growth. A change being deployed, a dashboard turning green, or traffic shifting is not proof by itself. Check that the metric reflects affected users and that improvement is sustained long enough to rule out noise or a brief transient. Watch for regressions in adjacent services and for work merely moving into a backlog.

Before approval, the incident commander should verify:

- **Hypothesis:** What failure mechanism does this address, and what evidence supports it?
- **Scope and risk:** Which systems, users, and regions are affected? What could the action break or worsen?
- **Execution:** Is the change understood, authorized, and feasible under current conditions? Are dependencies and coordination needs clear?
- **Rollback or stop condition:** Who will reverse or halt it, how, and at what threshold?
- **Observation:** Which leading and user-facing indicators will be watched, by whom, and for how long?
- **Communication:** Are responders aligned on the action, expected result, owner, and next update?

Prefer the smallest reversible action that tests the hypothesis. State the expected signal and decision point before execution. If the signal does not appear, or harm increases, stop or roll back and reassess rather than extending the change by default.