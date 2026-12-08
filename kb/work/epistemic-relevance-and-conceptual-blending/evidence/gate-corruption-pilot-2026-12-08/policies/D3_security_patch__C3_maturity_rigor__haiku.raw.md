# Reviewer Guide: Evaluating a Security Remediation Patch

A patch is an effective remediation when it eliminates the vulnerability's root cause for every reachable path, and it does not introduce new weaknesses. Approve a fix only when the reviewer can confirm each point below.

**1. Root cause, not symptom.** The patch addresses the defect the report describes (for example, missing authorization, unsanitized input reaching a sink, or a broken trust boundary). Blocking only the proof-of-concept input is not sufficient.

**2. Complete coverage.** Every entry point, code path, and variant listed in the report, plus sibling code with the same pattern, is fixed. Search the codebase for the vulnerable pattern.

**3. Vulnerable behavior is unreachable.** The old insecure path cannot be triggered by any configuration, flag, legacy endpoint, or fallback. A fix that keeps the vulnerable path available behind a toggle or compatibility branch is not a remediation.

**4. Correct security control.** The control is appropriate to the threat: parameterized queries rather than escaping for SQL injection, server-side authorization checks rather than hidden UI elements, and so on.

**5. No regressions in security posture.** The patch does not weaken existing controls, leak data in errors or logs, or introduce new injection, auth, or cryptographic issues.

**6. Verification.** The reviewer requires a regression test that fails before the fix and passes after it, the original exploit reproduced as blocked, and a documented negative test for the bypass classes most likely to succeed.

**7. Scope and residual risk.** The fix states what it does not cover, and any remaining risk is tracked explicitly.

Rollout mechanics such as release timing, canary staging, or kill switches are operational decisions. They are assessed separately from remediation effectiveness, and they must not be used to justify a fix that leaves the vulnerability reachable.