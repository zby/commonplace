# Reviewer Guide: Evaluating a Security Remediation Patch

A patch that touches the reported code is not necessarily a fix. Before approving, confirm the following.

**1. Root cause is addressed.** The patch should fix the underlying flaw (e.g., missing authorization check, unsanitized input reaching a sink), not just the specific proof-of-concept input. Ask: could an attacker reach the same flaw through a different path or payload?

**2. Fix is at the right layer.** Prefer enforcement at a trusted boundary (server-side validation, centralized authorization middleware, parameterized queries) over client-side checks or ad hoc filters scattered across call sites.

**3. Secure defaults and fail-closed behavior.** Error paths should deny access or reject input. Confirm that exceptions, timeouts, and missing configuration do not fall through to the vulnerable behavior.

**4. No new attack surface.** Check that the change does not introduce new endpoints, weakened validation, broadened permissions, verbose error output, or hardcoded secrets.

**5. Regression coverage.** Require a test that reproduces the original exploit and now fails against the old code and passes against the new code. Include negative tests for adjacent cases.

**6. Scope and side effects.** Changes should be limited to what the fix requires. Review any behavioral changes that could break legitimate users, and confirm they are intentional and communicated.

**7. Verification beyond tests.** Where feasible, re-run the original scanner finding, DAST check, or manual exploit against a build containing the patch.

**Approval checklist:** root cause fixed; correct layer; fail-closed; no new exposure; regression test present; scope is minimal; original finding no longer reproduces.