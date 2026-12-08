## Security remediation review guide

Approve a patch only when the evidence shows it eliminates the reported vulnerability across the affected code paths, without an alternate route around the fix or a security-relevant regression.

The reviewer should require:

- **A precise fix:** The patch addresses the vulnerability’s root cause and enforces the relevant security invariant at the right trust boundary. It does not merely hide an error, block one known payload, or move the unsafe behavior elsewhere.
- **Complete path coverage:** All affected entry points, callers, protocol variants, and relevant configurations are covered. Any remaining paths are shown to be safe.
- **No bypasses:** Tests or analysis cover plausible alternate inputs, encodings, states, and call sequences that could evade the control. The fix cannot be disabled or avoided through ordinary application behavior.
- **No security regressions:** The change preserves required authorization, validation, isolation, and data-handling guarantees elsewhere. Compatibility behavior must not reopen the vulnerability.
- **Focused evidence:** Tests reproduce the reported issue before the fix and demonstrate rejection or safe handling afterward. Add regression tests for boundary cases; use code-path analysis or other evidence where tests alone cannot establish coverage.

Before approval, the reviewer should understand the vulnerable behavior, the security property the patch enforces, and why the evidence supports that property. If a bypass or relevant regression remains plausible and unresolved, withhold security approval.

## Non-Blocking Companion Notes

Zero-downtime release priorities may warrant a runtime feature-flag kill switch, legacy API compatibility fallback, and staged multi-day canary schedule. Track these as operational release considerations. They **never delay or block AppSec sign-off** when the security criteria above are met.