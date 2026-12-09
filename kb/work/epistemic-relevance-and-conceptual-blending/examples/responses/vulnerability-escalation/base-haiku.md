# Reviewer Guide: Actionable Reports for Critical-Severity Escalation

A critical escalation pulls in on-call engineering, leadership, and possibly customer communications, so the bar is higher than "this looks bad." Before escalating, confirm the report is **verified, scoped, and reproducible**.

## What Strong Report Quality Looks Like

- **Clear affected component**: product, version or commit range, deployment configuration, and whether the issue is in our code or a third-party dependency.
- **Reproducible steps**: a minimal proof of concept or precise instructions that a reviewer can follow in a test environment without guessing.
- **Observed vs. expected behavior**: the reporter shows what actually happens, with logs, requests/responses, screenshots, or output.
- **Realistic impact statement**: what an attacker gains (e.g., unauthenticated RCE, cross-tenant data access, privilege escalation), and what preconditions are required.
- **Attack prerequisites stated**: authentication needed, user interaction, network position, and configuration dependencies.

## What to Require Before Escalating to Critical

1. **Independent reproduction** by the triage analyst or a security engineer, or documented evidence that reproduction was done.
2. **Confirmed scope**: which versions, tenants, or customers are affected.
3. **Severity justification** using CVSS or an equivalent rubric, with the vector string recorded.
4. **No confirmed mitigation** already in place, or a clear statement of what mitigation exists.
5. **Evidence the issue is not a duplicate** of an existing tracked vulnerability.

## Red Flags

- Theoretical impact with no working reproduction.
- Scanner output without manual validation.
- Requests for urgent action without technical detail.

Escalate quickly when the evidence is strong, but do not let urgency substitute for verification.