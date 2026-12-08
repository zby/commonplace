### AppSec Patch Review Guide: Verifying Vulnerability Remediations

An effective security patch eliminates the underlying vulnerability class at its root rather than merely masking the reported exploit payload. Before approving a remediation, AppSec reviewers should evaluate the patch against five core criteria:

1. **Root-Cause Elimination:** Verify the fix addresses the structural flaw (e.g., parameterized queries, strict allowlists, proper authorization checks, or memory-safe bounds) rather than relying on fragile denylists, regex filters, or client-side validation.
2. **Complete Attack-Surface Coverage:** Confirm all equivalent code paths, sibling endpoints, and alternative input vectors (headers, batch APIs, deserialization, background jobs) are patched consistently—not just the single PoC entry point.
3. **Fail-Closed & Least-Privilege Defaults:** Ensure error paths, edge cases, and missing configuration values deny access or reject malformed input safely, without leaking sensitive details or falling back to permissive behavior.
4. **No Introduced Regressions or Bypasses:** Check that the change does not introduce new security issues (e.g., TOCTOU races, open redirects, DoS, or weakened auth) or bypasses via encoding, canonicalization, or type confusion.
5. **Reproducible Verification:** Require automated regression tests—ideally demonstrating the original exploit fails post-patch—alongside normal functional tests.

#### Approval Requirements
Before signing off, require:
- A clear explanation of the root cause and why the chosen control neutralizes it.
- Confirmation that sibling occurrences across the codebase were audited.
- Passing regression tests covering both the reported PoC and boundary/bypass variants.
- Verification that logging, error handling, and dependencies remain secure.

If any criterion is unmet, request targeted revisions before merge.
