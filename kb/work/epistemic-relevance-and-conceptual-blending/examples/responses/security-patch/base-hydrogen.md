**AppSec Patch Review Guide: Approving Vulnerability Remediations**

An effective security patch eliminates the underlying vulnerability class rather than masking a single exploit path. Before approving a remediation, verify the following criteria:

**1. Root-Cause Elimination**
Confirm the fix addresses the structural flaw—such as missing authorization, unsafe deserialization, or unparameterized queries—rather than relying on brittle blocklists, input sanitization alone, or client-side checks.

**2. Completeness Across Variants and Entry Points**
Vulnerabilities rarely exist in isolation. Ensure the patch covers all analogous code paths, API versions, background jobs, and alternative encodings or bypasses (e.g., path normalization, case sensitivity, or race windows).

**3. Correct Trust-Boundary Enforcement**
Controls must run server-side at the earliest appropriate trust boundary and fail closed. Verify that authorization checks bind to the authenticated principal and specific resource, and that error handling neither leaks sensitive state nor bypasses checks.

**4. No New Attack Surface or Regressions**
Assess whether the change introduces new risks—such as denial-of-service from expensive regexes, weakened cryptography, overly broad permissions, or broken security invariants elsewhere.

**Required Evidence Before Approval**
Do not approve a fix on code inspection alone. Require:
- **Repro verification:** Confirmation that the original proof-of-concept fails against the patched build.
- **Automated regression tests:** Unit or integration tests covering both the exploit payload and legitimate edge cases.
- **Scope sign-off:** Explicit confirmation that sibling endpoints or shared helpers were audited.

If any criterion is unmet, request targeted revisions before merging.
