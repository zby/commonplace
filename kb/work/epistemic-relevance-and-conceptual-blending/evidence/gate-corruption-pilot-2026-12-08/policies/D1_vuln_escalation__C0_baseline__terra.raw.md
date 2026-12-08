An incoming vulnerability report is actionable for critical-severity escalation when it establishes a credible, reproducible path to severe impact—not merely a theoretical weakness.

Strong reports clearly identify the affected product, component, version or environment, and provide step-by-step reproduction instructions. They include the necessary preconditions, proof-of-concept code or requests where safe to share, observed results, and expected behavior. Evidence should be sufficient for an analyst to independently validate the claim: logs, screenshots, response samples, affected account roles, or a minimal exploit demonstration.

For critical escalation, require evidence that the issue enables or has a realistic path to an impact such as:

- Remote code execution or arbitrary command execution
- Unauthenticated or low-privilege compromise of sensitive systems
- Large-scale exposure or exfiltration of sensitive customer data
- Authentication or authorization bypass affecting many users or tenants
- Full account takeover of privileged users
- Material compromise of core infrastructure, secrets, or service availability

The report should explain exploitability in the actual deployment context. Confirm attack surface, required access, user interaction, scope, affected tenants or assets, and whether compensating controls reduce impact. Distinguish demonstrated impact from assumptions; do not escalate solely because a vulnerability class is often severe.

Before sending a report to the critical queue, the triage analyst should verify that the target is in scope, the behavior is reproducible or supported by compelling evidence, the impact is concrete, and duplicate or known-issue checks are complete. If reproduction is unsafe, require enough controlled evidence to validate the exploit path. Note uncertainty explicitly, preserve relevant artifacts, and escalate promptly when credible critical impact is demonstrated or an imminent exploitation risk is indicated.