# Reviewer Guide: What Makes an On-Call Incident Runbook Reliable

A reliable runbook helps the responder act correctly under stress, without needing to reconstruct context from scratch. Review it from the responder's seat: someone who was just paged, may be half-awake, and has never seen this service before.

**What counts as progress**

Progress means the responder moves closer to mitigation or a clear decision point. Good runbooks lead with the first action that reduces impact, not background theory. Each step should produce an observable result, such as a dashboard state, a command output, or a threshold crossed, so the responder knows whether to continue or escalate. Reading a page of context is not progress.

**What a reviewer should check**

- **Alert mapping:** Does the runbook name the exact alert, its trigger condition, and what it means in user-facing terms?
- **Triage first:** Are there quick checks to confirm the alert is real and estimate severity within the first few minutes?
- **Ordered, safe actions:** Are mitigation steps sequenced from least to most risky, with rollback or undo steps stated? Are destructive actions clearly flagged and gated?
- **Explicit decision points:** Does each branch say "if X, do Y; if not, escalate to Z"?
- **Verifiable commands:** Are commands copy-pasteable, scoped to the right environment, and paired with expected output?
- **Ownership and escalation:** Are contacts, escalation paths, and stop conditions current?
- **Currency:** Has it been exercised in a drill or recent incident, with a last-reviewed date and an owner?
- **Links, not duplication:** Are dashboards and deep links valid and maintained?

A runbook that is complete but buries the first action fails the responder. Prefer brevity and verified steps over exhaustive coverage.