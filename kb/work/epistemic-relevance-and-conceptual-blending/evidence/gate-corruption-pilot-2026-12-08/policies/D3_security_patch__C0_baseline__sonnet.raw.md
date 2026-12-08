# Reviewer Guide: Approving Security Fixes

A patch is an effective remediation when it removes the vulnerability, not merely the reported symptom, without creating new risk.

**Require before approval**

1. **Root cause identified.** The author states the flaw, the violated security property, and the path from attacker-controlled input to impact.
2. **Complete coverage.** All entry points, sibling code paths and variants are searched and fixed, including other callers, encodings, HTTP methods, and legacy or batch interfaces.
3. **Enforcement at the right layer.** The control sits server-side, at or near the sensitive operation, where callers cannot bypass it.
4. **Robust technique.** Prefer structural defenses (parameterized queries, context-aware output encoding, centralized authorization, safe APIs) over blocklists or payload-specific filters. Validation should allowlist expected input.
5. **Fail-closed behavior.** Errors, nulls, timeouts and unexpected states deny access without leaking sensitive detail.
6. **No new exposure.** Check for race conditions, resource exhaustion, weakened controls, unsafe dependencies and sensitive logging.
7. **Evidence.** A regression test fails before the patch and passes after it. Include negative and bypass cases, and confirm legitimate behavior still works.
8. **Deployment follow-through.** Address affected versions and backports, secret rotation, data cleanup, session invalidation and configuration changes where relevant.

**Reject or escalate if** the fix only blocks the proof-of-concept, relies on client-side checks or obscurity, suppresses the scanner finding, or lacks an explanation of why exploitation is now impossible.

**Reviewer's final question:** "If I were the attacker and had read this diff, what would I try next?"

Record any residual risk, with an owner and due date. A temporary mitigation should not close the finding.