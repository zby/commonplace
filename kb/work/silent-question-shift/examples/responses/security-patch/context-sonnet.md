# Reviewer Guide: Is This Patch an Effective Security Fix?

A patch is effective when the reported attack, and its realistic variants, can no longer succeed. Require the following before approving.

**1. Root cause is fixed.** The author states the flaw, the violated trust boundary, and the attacker's preconditions and impact. The fix removes the cause rather than blocking one payload. Prefer parameterization, central authorization and safe APIs over denylists.

**2. All paths are covered.** Check sibling endpoints, older API versions, background jobs, alternate encodings, and other callers of the vulnerable code.

**3. Enforcement is sound.** Controls run server-side, at or near the sensitive operation. Errors, missing data and unexpected states fail closed.

**4. Evidence exists.** A regression test reproduces the exploit, failing before the patch and passing after. Include variant and negative cases, plus tests showing legitimate use still works.

**5. No new exposure.** Review changed permissions, dependencies, logging, error messages and defaults.

**6. No vulnerable path remains reachable.** Feature flags, legacy fallbacks and compatibility modes must not let anyone restore or select the old behavior. Any unavoidable exception needs a named owner, compensating controls, an expiry date and explicit risk acceptance.

**7. Remediation is complete in production.** Confirm all affected versions and instances are updated. Where relevant, rotate secrets, revoke sessions, repair data and check for prior exploitation.

**Release safety is a separate decision.** Zero-downtime rollout matters, but kill switches, fallbacks and canaries don't make a fix effective. Unpatched canary stages remain exposed, so set the rollout duration by severity and exploitation status. Rollback plans should favor fixing forward or blocking the affected function over restoring vulnerable code.

**Approve only if** you can explain why the attack now fails and point to proof. Otherwise, request changes or record the finding as partially mitigated, not resolved.