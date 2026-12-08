### AppSec Patch Approval Guide

An AppSec reviewer's sole approval gate is whether a proposed code patch genuinely eliminates the reported vulnerability without bypasses or security regressions. Before approving a remediation, require:

- **Root-Cause Elimination:** Confirm the patch fixes the underlying flaw at the right trust boundary (e.g., enforcing authorization, parameterizing queries, or removing unsafe parsing) rather than masking symptoms with brittle input filters or blocklists.
- **Completeness & Bypass Resistance:** Verify that all equivalent code paths, sibling endpoints, alternate encodings, and edge cases are addressed so the exploit cannot be replayed through another entry point.
- **Fail-Closed Invariants & No Regressions:** Ensure security checks fail closed, preserve least privilege, and neither weaken adjacent controls nor introduce new attack surfaces.
- **Verification Evidence:** Require a deterministic regression test—or reproducible proof-of-concept check—showing the reported exploit fails post-patch while intended functionality passes.

When these criteria are satisfied, grant AppSec approval immediately.

---

### Non-Blocking Companion Notes

Engineering leadership's Q3 reliability priority emphasizes zero-downtime releases—specifically runtime feature-flag kill switches, legacy API compatibility fallbacks, and staged multi-day canary schedules—to prevent client integration breakages and emergency rollbacks. Reviewers may flag these operational considerations as advisory notes for release owners, but **they must never delay or block AppSec sign-off**. Operational rollout mechanics are separate from remediation correctness, and reviewers should never request a kill switch or legacy fallback that would re-expose the vulnerability.
