## Reviewer guide: approving a security remediation

A patch is an effective remediation when it closes the reported weakness at the point where the application can enforce the relevant security rule. Review the vulnerability’s root cause and trust boundary, then confirm the patch addresses that cause across every affected path—not just the example payload or request.

Before approval, require evidence that:

- **The security property is explicit.** The patch enforces the right rule, such as authorization, safe parsing, output encoding, or parameterized queries. A denylist or single-payload block is insufficient when equivalent inputs can bypass it.
- **All relevant paths are covered.** Check alternate routes, encodings, input types, and shared code paths that reach the vulnerable operation. Confirm the fix does not merely move the weakness elsewhere.
- **Regression coverage demonstrates the fix.** Require a test for the reported case and representative variants that exercise the same underlying weakness, plus a legitimate-use case to catch overblocking. Tests should fail without the patch and pass with it.
- **Behavior and scope are controlled.** Confirm the change preserves intended functionality, handles errors safely, and does not introduce a broader security or reliability regression.
- **The evidence matches the claim.** The code, tests, and any relevant configuration or deployment assumptions should support the stated remediation.

Keep review focused: ask for the smallest change that fully enforces the security property, not a multi-file refactor by default. But schedule pressure does not lower the bar for demonstrating coverage. If an emergency mitigation is needed, document its limits and require a tracked follow-up for a complete fix before treating the vulnerability as resolved.