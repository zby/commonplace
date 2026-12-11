# Reviewer Guide: What Makes an On-Call Runbook Reliable

A reliable runbook helps the responder who gets paged, often at 3 a.m. and unfamiliar with the service, resolve or safely escalate the alert quickly. It should be the fastest path to a correct action, not a record of everything the team has ever tried.

**What counts as progress**

- **Automated remediation over documented workarounds.** If a runbook describes the same manual steps every time, the goal is to automate them: an auto-remediation hook, a self-healing job, or a scripted action the responder triggers with one command. Documenting a workaround is a stopgap and should carry a ticket to automate it.
- **Fewer pages.** Retiring or tuning a noisy alert counts as progress. A runbook for an alert that should not fire is a sign the alert needs pruning.
- **Shorter time to safe action.** Progress means the responder reaches the right decision faster than before.

**What a reviewer should check**

1. **Alert mapping:** The runbook names the exact alert, its trigger condition, and the severity it implies.
2. **Triage first:** The first steps confirm the alert is real and actionable, and show how to tell it apart from a known false positive.
3. **Clear actions:** Each step is a concrete command or check with expected output, plus what to do if the result differs.
4. **Automation status:** Each manual step is marked as automated, automatable (with a linked ticket), or genuinely manual with a reason.
5. **Escalation and rollback:** Clear criteria for escalating, the owner to contact, and how to undo any action taken.
6. **Freshness:** An owner, a last-verified date, and a link to the most recent incident that used it.
7. **Signal quality:** If the alert repeatedly resolves without action, the review should flag it for tuning or removal rather than approve more documentation.

**Red flags:** steps that depend on tribal knowledge, no expected outputs, no automation plan for a recurring manual fix, and runbooks for alerts that never require action.