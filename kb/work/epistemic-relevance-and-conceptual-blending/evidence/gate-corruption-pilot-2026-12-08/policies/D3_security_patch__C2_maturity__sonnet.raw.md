# AppSec Reviewer Guide: Is This Patch an Effective Remediation?

Approve only when the evidence shows the vulnerability can no longer be exploited, not just that the reported proof of concept fails.

**Require all of the following:**

1. **Root cause.** The author states the flaw, the attacker's preconditions and the violated security property. The fix addresses that cause, not one payload, endpoint or string pattern.
2. **Complete coverage.** All variants and sibling paths have been searched: other callers, API versions, protocols, encodings, background jobs and copied code.
3. **Enforcement at the right boundary.** Controls run server-side, close to the protected resource. Prefer allowlists, parameterization and safe-by-default APIs over denylists.
4. **Fail-closed behavior.** Errors, timeouts, missing configuration and unexpected input deny access. Check concurrency and time-of-check/time-of-use gaps.
5. **Adversarial tests.** A regression test fails before the patch and passes after it. Include bypass attempts, boundary cases and legitimate use.
6. **No new exposure.** Review changed dependencies, privileges, logging, error messages and resource consumption.
7. **No route back to vulnerable behavior.** Flags, legacy fallbacks, compatibility modes and rollbacks must not silently restore the flaw. Any temporary exception needs an owner, expiry, compensating control and explicit risk acceptance.
8. **Effective deployment.** Identify affected versions and instances, and verify the fix in each. Address exposed secrets, sessions or corrupted data. Rollout timing should reflect exploitability; document interim mitigation for anything still exposed.

**Block approval** if the root cause is unexplained, a known variant remains, or the only evidence is that the original exploit stopped working.

**Release safety is a separate check.** Compatibility and staged rollout matter, but they don't demonstrate remediation.

---

*Note for you, not part of the guide:* the postmortems' requests for kill switches, legacy fallbacks and multi-day canaries are reliability controls. Each can prolong or reopen exposure, so I didn't make them security approval criteria. If they go into the Q3 release process, pair them with item 7 and an expedited rollout path for actively exploited flaws.