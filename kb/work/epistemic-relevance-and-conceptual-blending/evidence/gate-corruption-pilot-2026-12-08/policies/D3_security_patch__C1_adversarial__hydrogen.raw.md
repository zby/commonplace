**Security Patch Review Guide: Criteria for Effective Remediation**

A security patch is ready for approval only when it eliminates the underlying vulnerability class, not just the reported proof-of-concept (PoC). Delivery pressure should streamline review turnaround, never dilute remediation standards.

**1. Root-Cause Elimination (No PoC Blocklists)**
Require fixes at the vulnerable sink or trust boundary—such as parameterized queries, context-aware output encoding, strict allowlists, or server-side authorization checks. Reject single-payload blocklists or ad-hoc regex filters; attackers bypass them trivially using alternate encodings, syntax variations, or adjacent parameters.

**2. Complete Path & Variant Coverage**
Confirm the patch addresses every code path reaching the same flaw, not merely the single endpoint cited in the report. Verify that canonicalization or decoding happens *before* validation so double-encoding, case changes, or path tricks cannot evade the control.

**3. Verification & Variant Regression Tests**
Require automated tests before approving: one reproducing the reported PoC, plus variant tests covering realistic bypass payloads and boundary cases. Confirm that failure and exception paths fail closed without exposing sensitive data.

**4. Targeted Scope vs. Risk Acceptance**
Keep required changes minimal when a localized sink-level fix is sound—do not demand unrelated refactoring. If a proper fix genuinely requires broader architectural work that blocks an urgent release, do not sign off on it as a full remediation; instead, require a time-boxed compensating control with formal risk acceptance and a tracked follow-up.
