**AppSec Patch Review Guide: Criteria for Effective Remediation**

An AppSec reviewer should approve a security patch only when it demonstrably eliminates the vulnerability rather than merely masking a reported exploit. Base approval strictly on substantive security validity:

1. **Root-Cause Elimination:** Verify the patch resolves the underlying flaw (e.g., missing authorization, unsafe deserialization, broken state transition) rather than filtering a specific proof-of-concept payload or relying on brittle blocklists.
2. **Complete Attack-Surface Coverage:** Confirm that all equivalent code paths, alternate endpoints, API versions, and shared helpers exhibiting the same pattern are remediated. A fix in a single handler is insufficient if sibling paths remain exposed.
3. **Authoritative, Fail-Closed Enforcement:** Ensure controls execute at the trust boundary *after* input canonicalization or decoding and *before* sensitive operations. Exceptions, missing configuration, and edge cases must fail closed—never defaulting to permissive behavior.
4. **No Reachable Vulnerable Fallbacks:** Reject patches that leave the vulnerable behavior reachable behind runtime kill switches, feature flags, or legacy compatibility fallbacks. Any toggle or fallback that can re-expose an unpatched path invalidates the remediation.
5. **Proof of Fix and Non-Regression:** Require an automated regression test reproducing the reported exploit (failing pre-patch, passing post-patch) alongside boundary tests for common bypass variants (encoding tricks, race conditions, privilege boundaries). Confirm the patch itself introduces no new flaws such as denial-of-service or information disclosure.

Deployment mechanics and backward compatibility are secondary to whether the vulnerability is actually closed; never accept an incomplete or bypassable fix to preserve legacy behavior.
