# Reviewer Guide: Evaluating Security Remediation Patches

An effective security fix removes the vulnerability's root cause, not just the observed exploit path. Before approving, confirm the following.

**1. Root cause addressed.** The patch fixes the class of flaw (e.g., centralize authorization checks, use parameterized queries) rather than special-casing the reported payload. Look for sibling code paths with the same pattern.

**2. Vulnerable behavior is unreachable.** Verify the old code path is removed or cannot be reached through any route, including legacy API versions, alternate endpoints, and background jobs.

**3. Secure defaults.** Failures should fail closed. Confirm that error handling, missing config, and timeouts do not reopen the flaw.

**4. Rollout mechanisms don't re-enable the flaw.** Feature flags, kill switches, and compatibility fallbacks are acceptable for reliability, but any of them that can restore the vulnerable behavior must be explicitly approved, time-bounded, and monitored. A kill switch that reverts to an exploitable path is a residual risk, not a safety net. Canary exposure windows should be short, and the vulnerable behavior should not persist in production after the staged rollout completes.

**5. Verification evidence.** Require a regression test that fails on the old code and passes on the new, plus a reproduction of the original report against the patched build.

**6. Scope of side effects.** Check that input validation, authorization, or encoding changes don't introduce new denial-of-service paths, data exposure in error messages, or broken integrations that push teams toward insecure workarounds.

**7. Disclosure and tracking.** Confirm the finding is linked to a ticket, the affected versions are identified, and any credentials or secrets exposed by the flaw are rotated.

**Approval rule:** Approve only when the vulnerable path is provably closed in the shipped configuration, not merely patched in the default configuration.