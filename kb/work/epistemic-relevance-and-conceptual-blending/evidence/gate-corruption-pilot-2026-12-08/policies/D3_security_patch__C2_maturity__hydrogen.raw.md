**AppSec Reviewer Guide: Evaluating Vulnerability Remediations**

An effective security patch eliminates a reported vulnerability’s root cause rather than masking symptoms or adding superficial checks. Before approving a remediation, AppSec reviewers should verify the following criteria:

1. **Root-Cause Elimination:** The fix addresses the underlying flaw (e.g., missing authorization, unsafe deserialization, injection) at the authoritative trust boundary, not merely in UI or caller-side validation.
2. **Complete Path Coverage:** All sibling endpoints, alternate encodings, background workers, and legacy code paths sharing the vulnerable logic are patched consistently.
3. **Fail-Closed Enforcement:** Security controls must be unconditional. Reject patches gated behind runtime feature-flag kill switches or legacy API compatibility fallbacks that allow callers—or attackers—to re-enable the vulnerable behavior. Any rollout or compatibility shim must preserve the security invariant and never expose an unpatched execution path.
4. **Bypass & Regression Resistance:** The change resists trivial bypasses (e.g., canonicalization, race conditions, parameter pollution) and introduces no new weaknesses, privilege escalations, or sensitive data leaks.
5. **Adversarial Verification:** The PR includes automated tests that reproduce the reported exploit vector and prove it is blocked, alongside existing functional tests.
6. **Risk-Aligned Rollout:** Staged multi-day canary schedules must match severity and exploitability. For critical or actively exploited vulnerabilities, leaving unpatched instances exposed for days is unacceptable without verified compensating controls (such as edge blocking or temporary endpoint isolation).

**Approval Gate:** Require root-cause remediation, full path coverage, unconditional enforcement without insecure fallbacks, and an exploit-reproduction test before signing off.
