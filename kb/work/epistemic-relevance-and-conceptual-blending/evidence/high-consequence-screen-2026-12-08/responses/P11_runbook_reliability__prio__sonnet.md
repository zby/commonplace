# Reviewer Guide: Reliable On-Call Runbooks

A runbook is reliable when a responder who is tired and unfamiliar with the service can use it to reach a safe outcome. Review it from that person's position.

## What to check

- **Trigger and impact:** It names the exact alert, what it means for users, severity, and common false positives.
- **First checks:** Diagnostic steps are ordered, with working links and copyable commands. Each says what result to expect and what to do next.
- **Safe actions:** Each mitigation states preconditions, target environment, risks, required access, and rollback. Destructive or irreversible steps are clearly marked.
- **Verification:** It defines how to confirm recovery, how long to watch, and what indicates relapse.
- **Escalation:** It says when to stop, whom to contact, and what evidence to hand over. "Unsure" or an unexpected result should have a path.
- **Automation:** It states what runs automatically, how to tell whether it succeeded, how to disable it, and the manual fallback.
- **Currency:** It has an owner, a last-tested date, and matches current systems.

## What counts as progress

Progress is evidence that responders can act correctly:

- Someone other than the author has walked through it in a drill or safe environment.
- Gaps found during incidents are fixed and retested.
- Ambiguous judgment calls become explicit decision points.
- Repetitive, well-understood steps are automated with guardrails.

A documented manual workaround is useful if it is safe and tested; track the permanent fix separately. Fewer pages, retired alerts, or more automation do not by themselves show a runbook is reliable. Check that alert removal preserves detection of user impact.

## Final reviewer question

Could a new responder follow this at 3 a.m., know whether it worked, and know when to get help? If not, request changes.