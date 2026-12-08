# Reviewer Guide: Escalating to the Critical Queue

Judge **evidence** and **impact** separately. A polished report can be wrong, and a rough one can be urgent.

## Require before escalating

1. **Affected target:** specific product, component, endpoint, and version or build, confirmed in scope and ours.
2. **Reproducible steps:** preconditions, exact requests or inputs, and expected versus observed behavior.
3. **Proof of impact:** logs, request/response pairs, or a minimal, non-destructive proof of concept showing a security boundary being crossed.
4. **Attacker position:** required access, privileges, user interaction, and non-default configuration.
5. **Critical-level consequence:** for example, unauthenticated remote code execution, authentication bypass to administrator, cross-tenant data access, or mass exposure of sensitive data or secrets.
6. **Independent check:** reproduction by triage, or corroboration from telemetry or code review.

## Strong quality signals

- Separates what was observed from what is inferred
- States a plausible root cause and the limits of testing
- Includes timestamps and test account identifiers for log correlation
- Handles any accessed data minimally and says what was retained

## Warning signs

- Raw scanner output with no validation
- "Could lead to" claims with no demonstrated path
- A CVSS score offered in place of evidence
- Generic text, or functions and endpoints that don't exist

## Exceptions: don't wait

Escalate immediately, marked **unverified**, if there is credible evidence of active exploitation, leaked live credentials, or ongoing data exposure. Also escalate if a plausible critical issue cannot be safely reproduced. Never test destructively to complete the checklist.

## Escalation note

Record the asset, impact, attacker prerequisites, what was verified and how, open questions, and owner. If details are missing, request them specifically and set a follow-up time. An incomplete report is not automatically an invalid one.