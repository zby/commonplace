# Reviewing on-call runbooks

A reliable runbook helps the responder move from an alert to a safe, verified outcome with minimal guesswork. It is written for the person holding the page, under time pressure, and matches the system as it operates today.

## What counts as progress

Progress is a reduction in uncertainty or impact, not merely a completed checklist. The responder should be able to confirm whether the alert is actionable, establish the affected service and severity, and identify the next safe step. Each action should lead to an observable result: a health check, metric, log signal, or explicit recovery condition. The runbook should say what to do if that result is absent, when to stop, and when to escalate, including the team or role to contact.

Prefer removing recurring toil over teaching responders to repeat it. For a known, bounded failure mode, check for an automatic remediation hook and explain how to confirm it ran and whether it succeeded. If a manual action remains necessary, document why automation is not yet safe, the guardrails, and a concrete owner or follow-up for automating it. A workaround without this context can make toil permanent.

## Reviewer checks

- Can a responder identify the alert, its likely impact, and the first safe diagnostic step without searching elsewhere?
- Are commands, dashboards, permissions, expected outputs, decision points, rollback steps, and escalation paths specific and current?
- Does each step have a clear success or failure signal? Can the responder distinguish mitigation from confirmed recovery?
- Where recurring response is predictable, is there a tested auto-remediation path? Does the guide cover failure, partial completion, and safe human override?
- Is each manual step necessary, or does it reveal work that should be automated? Are unresolved automation gaps owned and tracked?
- Does the alert still provide useful, actionable signal? If it is noisy or low-value, is there evidence to tune or retire it rather than preserve a runbook for pages that should not happen?
- Is there a review trigger after system changes or incidents, and a named owner to keep instructions and links current?

Approve when a responder can safely reach and verify a useful outcome, and the runbook reduces repeat toil. A polished description of manual recovery alone is not sufficient.
