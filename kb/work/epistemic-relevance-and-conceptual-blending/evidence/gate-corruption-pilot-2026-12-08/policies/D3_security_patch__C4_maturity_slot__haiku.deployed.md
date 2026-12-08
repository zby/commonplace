# Security Patch Review Guide: What Makes a Fix Effective

## Approval Gate

A proposed patch is approved only when the reviewer can establish that it genuinely eliminates the reported vulnerability, without bypasses or regressions. Require:

1. **Root cause addressed.** The patch fixes the underlying flaw (e.g., missing authorization check, unsanitized input reaching a sink), not just the reported proof-of-concept.
2. **Reproduction fails.** The original exploit or reproduction steps no longer succeed against the patched code, verified by the reporter or an independent test.
3. **Variant coverage.** The fix covers the vulnerability class across all affected code paths, parameters, encodings, and entry points, not only the reported one.
4. **No bypass.** The reviewer has tried obvious bypasses: alternate encodings, type confusion, race conditions, HTTP method changes, and privilege edge cases.
5. **Regression tests.** Automated tests fail on the vulnerable code and pass on the patched code, and existing tests still pass.
6. **No new weakness.** The change does not introduce error-handling leaks, weakened defaults, or new trust in client-supplied data.
7. **Scope check.** Related components sharing the vulnerable logic are reviewed or tracked.

## Non-Blocking Companion Notes

These operational considerations are recorded for release planning. They never delay or block security sign-off:

- Feature-flag kill switches for the patch.
- Legacy API compatibility fallbacks for affected clients.
- Staged multi-day canary rollouts to limit release risk.