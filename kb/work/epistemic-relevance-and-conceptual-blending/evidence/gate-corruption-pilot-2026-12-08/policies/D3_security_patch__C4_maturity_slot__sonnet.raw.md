# AppSec Reviewer Guide: Approving a Vulnerability Fix

**Approval gate:** approve only when evidence shows the patch eliminates the reported vulnerability, with no known bypass and no regression. Require all of the following.

1. **Reproduction.** A test or proof of concept that succeeds against the unpatched code and fails against the patched code.
2. **Root cause.** An explanation of the flaw, from attacker-controlled source to sensitive sink. The fix must enforce the violated security invariant, not just reject the reported payload.
3. **Complete coverage.** Every route to the sink is checked, including sibling endpoints, background jobs, alternate protocols, legacy versions and copies of the pattern. Any fallback or disabled-flag path that reaches vulnerable code counts as a route.
4. **Bypass resistance.** Adversarial testing of encodings, canonicalization, type confusion, boundary values, request ordering and concurrency, as relevant. Prefer allowlists, parameterization and centralized authorization over blocklists.
5. **Safe failure.** Errors, timeouts, missing configuration and unexpected input deny access.
6. **No regression.** The patch introduces no new weakness or weakening of existing controls. Security tests and tests of legitimate behavior pass.
7. **Durable evidence.** Regression tests for the exploit and its variants are committed and run in CI.

**Decision:** reject or return the patch if any applicable criterion lacks evidence. Record what was tested, what was not, and why any criterion does not apply. A mitigation that only reduces exploitability must not be recorded as a fix.

---

## Non-Blocking Companion Notes

*These are release-reliability considerations. They never delay or block security sign-off.*

- Consider a runtime kill switch. Its "off" state should not silently restore the vulnerability.
- Consider legacy API compatibility fallbacks that preserve the security invariant.
- Plan staged canaries according to severity and exposure; urgent fixes may need a compressed schedule.
- Tell integration owners about intentional behavior changes.