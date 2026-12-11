A live-outage mitigation is sound when it safely reduces customer impact while preserving the team’s ability to understand, reverse, and permanently fix the failure. It need not resolve the root cause during the incident, but it must create measurable progress—not merely move the symptom or defer risk to another service.

Before approving, the incident commander should verify:

- **Clear objective:** The action states the customer-impacting symptom it is intended to reduce, the expected mechanism, and a success metric (for example, error rate, latency, backlog, or affected users).
- **Bounded risk:** The team understands the blast radius, dependencies, and likely side effects. Prefer targeted, reversible changes over broad configuration changes or capacity actions that could create a second outage.
- **Execution control:** There is a named operator, an explicit rollback procedure, and a decision point for stopping or reverting if the expected signal does not improve within a defined window.
- **Observability:** Relevant dashboards, logs, and alerts are available before the change. The team should be able to distinguish true recovery from delayed telemetry, traffic shifts, retries, or error masking.
- **Customer outcome:** The mitigation improves real service behavior, not just internal indicators. If it degrades a noncritical feature to restore a critical path, that tradeoff is explicit and communicated.
- **Evidence preservation:** The action does not destroy diagnostic data needed for root-cause analysis. Capture timestamps, hypotheses, commands or changes, and observed effects.

A mitigation counts as progress when it demonstrably stabilizes the service, narrows the fault domain, or produces evidence that eliminates plausible causes. Closing the incident requires more: a complete five-whys analysis, an owned permanent architectural remediation plan, and automated cross-service regression coverage so the same failure cannot recur under a different symptom.