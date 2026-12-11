A live-outage mitigation is sound when it is likely to reduce customer impact quickly, has a clearly bounded blast radius, and can be observed and reversed. It does not need to be the permanent fix; during an incident, the priority is safely restoring or protecting service.

Progress means a measurable movement toward stabilization, not merely activity. Useful indicators include declining error rate, recovered request success, lower queue depth or latency, restored capacity, reduced paging volume, and confirmation from affected users or synthetic checks. “We deployed a change” is not progress unless the relevant service signals improve.

Before approving a mitigation, the incident commander should verify:

- **Hypothesis:** What specific failure mode is being addressed, and what evidence supports it?
- **Expected effect:** Which metric or user journey should improve, by how much, and within what time window?
- **Scope and risk:** Which systems, regions, tenants, or dependencies could be affected? Could the change worsen data integrity, security, or availability elsewhere?
- **Execution plan:** Who will make the change, what exact action will they take, and are required access, approvals, and safeguards ready?
- **Observability:** Which dashboards, logs, traces, or probes will confirm success or detect harm? Assign someone to watch them.
- **Rollback or stop condition:** How can the change be reversed or disabled, and what signals require stopping immediately?
- **Communication:** Is the action recorded in the incident timeline, and are stakeholders aware of expected customer impact or risk?

Prefer small, reversible, well-instrumented steps over broad, speculative changes. If uncertainty is high, time-box the experiment and define its success and abort criteria before execution.