# Reviewer Guide: Actionable Reports for Critical-Severity Escalation

A report earns escalation to the critical queue when a reviewer can confirm the issue, understand its impact, and act on it without re-doing the researcher's work. Use the checklist below before escalating.

## What Strong Report Quality Looks Like

- **Clear affected scope:** the exact product, version range, component, endpoint, or deployment type.
- **Reproducible steps:** numbered steps, required preconditions, accounts or roles used, and expected versus actual behavior.
- **Working proof of concept:** a minimal PoC or request/response transcript that demonstrates the flaw without unnecessary damage.
- **Demonstrated impact:** evidence of the actual consequence, such as unauthorized data access, privilege escalation, or code execution, not only a theoretical category.
- **Root-cause pointer:** the vulnerable code path, parameter, or logic error, when the reporter can identify it.
- **Severity rationale:** a CVSS vector or equivalent reasoning the reviewer can check.

## What to Require Before Escalating

1. **Reproduction confirmed** by the triage analyst on a test instance, or by an equivalent verifiable artifact.
2. **Exploitability conditions** stated: whether authentication is needed, user interaction is required, or the attack is network-reachable.
3. **Impact bounded and verified,** with no unsupported claims about data scope.
4. **No active exploitation caveats unaddressed:** note any evidence of in-the-wild abuse or public disclosure.
5. **Safe handling confirmed:** the reporter has not published details or tested against production systems they do not own.

## Red Flags

Vague descriptions, scanner output without validation, severity inflated beyond demonstrated impact, or requests for payment or disclosure timelines that are not tied to evidence should trigger a slower review, not automatic escalation.