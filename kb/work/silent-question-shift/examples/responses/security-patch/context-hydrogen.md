**AppSec Reviewer Guide: Evaluating Security Remediation Patches**

An effective security patch permanently eliminates the reported vulnerability without leaving bypass paths or weakening existing defenses. Before approving a remediation PR, AppSec reviewers should require the following:

1. **Root-Cause Fix, Not Symptom Filtering:** Verify the patch addresses the underlying flaw (e.g., broken authorization, unsafe deserialization, injection) rather than blocklisting a specific payload or input from the report.
2. **Complete Attack-Surface Coverage:** Confirm all equivalent entry points, internal callers, and sibling endpoints are patched. Reject fixes that leave vulnerable behavior reachable through legacy API compatibility fallbacks or alternate code paths.
3. **Unconditional, Fail-Closed Enforcement:** Security controls must be enforced by default and fail closed. Do not approve patches gated behind runtime feature-flag kill switches that can disable the fix in production and re-expose the vulnerability—use zero-downtime rollout mechanics only if they cannot re-enable the insecure state.
4. **Trust-Boundary & Regression Safety:** Ensure validation, authentication, and authorization occur server-side at the trust boundary, and check that the change introduces no new security regressions or privilege-escalation paths.
5. **Exploit-Reproducing Tests:** Require automated tests that reproduce the reported vulnerability (failing pre-patch, passing post-patch) alongside negative and edge-case tests to prevent future regressions.
6. **Risk-Appropriate Rollout:** Ensure high-severity fixes ship promptly across all exposed environments rather than lingering behind multi-day canary schedules that leave most users vulnerable.

Approve only when the patch closes the entire vulnerability class and is backed by deterministic test evidence.
