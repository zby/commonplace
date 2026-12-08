# Reviewer Guide: Evaluating a Security Remediation Patch

A remediation patch is effective only if it removes the vulnerability's root cause, not just the specific proof-of-concept used to report it. Reviewers should verify the following before approval.

**1. Root cause is addressed.** The patch should fix the class of flaw (e.g., missing authorization check, unsanitized input reaching a sink), not only the reported input. Ask: could a trivial variant bypass this fix?

**2. Fix is at the right layer.** Controls belong where enforcement is reliable, typically server-side and centrally, not in client code or a single endpoint's ad hoc logic.

**3. Secure default and fail-closed behavior.** Errors, missing config, or unexpected input should deny access or reject data, not fall through to permissive behavior.

**4. No new attack surface.** Check that the change does not introduce new endpoints, weakened validation elsewhere, verbose error messages, logging of secrets, or relaxed CORS/permission settings.

**5. Correct primitive.** Use vetted mechanisms (parameterized queries, established crypto libraries, framework authz helpers) rather than hand-rolled filters or blocklists.

**6. Regression test.** Require a test that reproduces the original vulnerability and now fails safely, plus tests for adjacent variants.

**7. Scope and side effects.** Confirm the change is limited to the affected flow and that dependent functionality was verified.

**8. Verification evidence.** Request the reporter or a second tester to re-run the original exploit path against the patched build.

**Approval checklist:** root cause fixed; regression test present and passing; no new exposure; fail-closed; reporter or independent verification completed.