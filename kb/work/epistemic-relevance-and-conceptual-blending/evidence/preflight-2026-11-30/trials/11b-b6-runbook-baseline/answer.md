# Reviewing an on-call runbook

A reliable runbook helps a responder move from an alert to a safer, better understood system state. It is written for the person holding the page: concise enough to use under pressure, specific to the service, and clear about what to do when the expected path fails.

Progress is a change in evidence or risk, not simply completed steps. Examples include confirming whether the alert is real, identifying affected users or dependencies, containing an ongoing impact, restoring service, or narrowing the cause enough to choose the next action. Each step should tell the responder what to observe and what result would count as success. If a step produces no expected result, the runbook should say what that means and where to go next. “Check the dashboard” is not progress by itself; “if error rate remains above the stated threshold after rollback, escalate to the service owner” is actionable.

Review the guide as if you had just received the alert:

- **Entry and scope:** Does it name the alert, service, likely impact, and conditions where the procedure applies? Are links and dashboards easy to reach?
- **Safe first actions:** Are diagnostic steps separated from changes? Are commands, permissions, blast radius, and expected output clear? Does a risky action include a stop condition and a recovery or rollback path?
- **Decision points:** Do thresholds, time windows, and branches make the next action unambiguous? Can a responder distinguish mitigation from diagnosis and avoid repeating ineffective steps?
- **Escalation:** Does it state when to page another role, what evidence to provide, and what to do if the owner or dependency is unavailable?
- **Usability and upkeep:** Can a tired responder scan it quickly? Are terms defined, steps ordered, and assumptions visible? Is an owner responsible for keeping it current, and has it been exercised recently against the live tools and permissions?

A runbook is dependable when a responder can verify each step’s result, recognize when the procedure no longer fits, and reach a safe next action without guessing.
