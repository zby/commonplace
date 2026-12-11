# Reviewer Guide: Evaluating a Security Remediation Patch

An effective security fix removes the vulnerability's root cause, not just the observed exploit path. Before approving, the reviewer should confirm the following.

**Security criteria**

1. **Root cause addressed.** The patch fixes the flawed logic, validation, or trust boundary, not only the reported input or payload.
2. **Variants covered.** Similar sinks, endpoints, and code paths are checked and fixed, or tracked with a ticket.
3. **Secure by default.** Failure modes deny access or fail closed. Errors must not expose data or skip checks.
4. **No regression of the protection.** Existing controls (authZ checks, input validation, crypto settings) remain intact.
5. **Verification evidence.** The reporter's proof of concept fails against the patched build. A regression test covers the vulnerable behavior.
6. **Scope of exposure assessed.** Affected versions, data exposure, and whether exploitation is evident in logs are documented.

**Reliability features need security review**

Kill switches, compatibility fallbacks, and staged canaries are legitimate reliability tools, but each can reopen the vulnerability:

- A feature flag set to "off" may restore the vulnerable path. Flags for security fixes should default to the secure behavior, and disabling them should require approval and be logged.
- A legacy fallback that accepts old request formats may bypass the new validation. Confirm the fallback applies the same checks.
- During a canary, the vulnerable version may remain reachable. Confirm exposure is limited and the rollout window is justified by risk.

**Reviewer approval checklist**

- The PoC no longer succeeds on the patched build.
- Flags and fallbacks cannot restore the vulnerable behavior.
- Tests cover the fix and its variants.
- Rollback plan does not reintroduce the flaw.