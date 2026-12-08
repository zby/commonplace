# Reviewer Guide: Is This Patch an Effective Security Fix?

A patch is effective when it makes the reported security violation impossible on every reachable path, not merely when the reported exploit stops working.

**Require all of the following before approval:**

1. **Root cause.** The author states the attacker's capability, the violated security property, and the defective code or design. The fix addresses that defect, not one payload or symptom.

2. **Complete coverage.** All entry points, sibling code patterns, API versions, protocols, and alternate flows that reach the sink or skip the check have been searched and addressed. Document the search.

3. **Sound control.** Enforcement happens server-side at a trustworthy boundary, using established primitives such as parameterized queries, context-aware encoding, or centralized authorization. Prefer allowlists and secure defaults to blocklists.

4. **Bypass resistance.** Consider encodings, canonicalization differences, type confusion, boundary values, race conditions, and call reordering. Errors and missing data must fail closed.

5. **Evidence.** A regression test reproduces the vulnerability, fails before the patch, and passes after it. Add variant and negative tests, and confirm legitimate authorized behavior still works.

6. **No new exposure.** Check for weakened controls, information leaks, resource exhaustion, and risky new dependencies.

7. **Residual risk.** Identify anything left unfixed, with an owner and deadline. Determine whether existing sessions, leaked credentials, cached data, or corrupted records also need remediation.

**Reject or escalate** if any vulnerable path remains reachable, including through legacy fallbacks, configuration options, or feature flags. A partial mitigation must be labeled as such and must not close the finding.

**Keep release safety separate.** Canaries, compatibility shims, and kill switches do not demonstrate that a fix works. Review them as deployment concerns, and verify they cannot restore vulnerable behavior or silently prolong exposure.

---

*Note for you, outside the guide:* the Q3 zero-downtime goal and the postmortem complaints belong in a companion release checklist. Agree there on a maximum exposure window for staged rollouts, since a multi-day canary leaves some systems vulnerable while it runs.