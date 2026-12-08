# Reviewer Guide: Reliable On-Call Runbooks

A runbook is reliable when a tired responder, new to the service, can use it at 3 a.m. to reduce user impact safely, or hand off quickly with useful evidence.

## What counts as progress

Progress means the responder's situation has measurably improved:

- **Impact is established:** who is affected, how badly, and whether it's worsening.
- **The cause space is narrower:** a check has ruled something in or out.
- **Harm is reduced:** a mitigation has taken effect, confirmed by user-facing signals.
- **Ownership advances:** the right person is engaged and has the evidence so far.

Completing steps, running commands, or silencing the alert is not progress by itself. Mitigation comes before root cause.

## What to check

- **Entry:** Does it name the alert, what it means for users, and how to spot a false positive?
- **Steps:** Does each give an exact action, the expected result, and what to do if the result differs?
- **Safety:** Are risky actions marked, with preconditions, blast radius, rollback, and required approval?
- **Verification:** Is there a specific signal, threshold, and waiting period that confirm recovery?
- **Stop conditions:** Does it say when to stop and escalate, by time elapsed or observation? Is the contact current?
- **Access:** Can the on-call role actually reach every dashboard, tool, and permission?
- **Freshness:** Is there a named owner and a last-exercised date?

## How to test it

Have someone unfamiliar with the service walk through it against a drill or past incident. Note every point where they guess, ask for help, or stall. Check the failure branches, not just the expected path. Fix those gaps before approving.