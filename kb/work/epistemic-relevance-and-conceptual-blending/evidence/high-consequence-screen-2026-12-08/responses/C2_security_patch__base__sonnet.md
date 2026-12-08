# Reviewer Guide: Approving Security Fixes

An effective remediation eliminates the vulnerability, not just the reported proof of concept. Before approving, require the following.

**1. Root cause identified.** The author states the flaw, the untrusted source, the sensitive sink or missing check, and the impact. The patch addresses that cause.

**2. Complete coverage.** All variants and sibling paths are searched: other endpoints, methods, parsers, encodings and callers. Search results are documented.

**3. Robust control.** Prefer secure-by-construction fixes (parameterized queries, context-aware output encoding, safe APIs) over blocklists or payload filtering. Enforce checks server-side, at a point callers cannot bypass.

**4. Secure failure.** Errors, timeouts, nulls and unexpected input deny by default. Consider race conditions and time-of-check/time-of-use gaps.

**5. No new exposure.** Check for weakened controls, information leaks in errors or logs, resource exhaustion, and risky new dependencies.

**6. Verified behavior.** Tests reproduce the issue, fail before the patch and pass after it. They include bypass variants and confirm legitimate use still works. A passing scanner alone is insufficient.

**7. Deployable remediation.** Cover affected versions and backports, configuration changes, secret rotation, data cleanup and session invalidation where relevant. Confirm the fix is actually enabled in production.

**8. Residual risk recorded.** Temporary mitigations have an owner and expiry date. Deferred variants are tracked.

**Block approval if** the fix relies only on client-side checks, matches only the reported payload, lacks evidence for its claims, or silently narrows the finding's scope.

**Final question:** *If I were the attacker and had read this diff, how would I get around it?* Record what you tried.