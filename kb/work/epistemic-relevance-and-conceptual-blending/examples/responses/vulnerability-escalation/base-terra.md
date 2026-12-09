An incoming vulnerability report is actionable for critical-severity escalation when it establishes a credible, reproducible path to severe real-world impact—not merely a theoretical weakness or suspicious behavior.

Strong reports clearly identify the affected product, component, deployment context, and version(s). They include enough detail for an analyst to reproduce the issue safely: prerequisites, exact steps or requests, expected versus observed behavior, and relevant configuration assumptions. A concise proof of concept is valuable when it demonstrates the claimed impact without unnecessarily exposing production systems or sensitive customer data.

For critical escalation, require evidence of impact such as unauthenticated remote code execution, broad authentication or authorization bypass, extraction or modification of highly sensitive data at scale, tenant-to-tenant compromise, compromise of core infrastructure, or a vulnerability that enables widespread active exploitation. The report should explain the full exploit chain, including any required privileges, user interaction, network position, race conditions, or environmental dependencies.

Triage analysts should validate:

- The issue affects a supported, in-scope asset.
- The reported behavior is reproducible or supported by convincing artifacts (logs, screenshots, request/response pairs, code references, or recordings).
- The security boundary crossed and resulting impact are explicit.
- Preconditions and mitigations are documented, so exploitability can be judged realistically.
- Duplicate reports, intended behavior, and configuration-only concerns have been ruled out.

Do not escalate to critical solely because a reporter labels it “critical,” provides a dramatic narrative, or demonstrates a scanner finding. When validation is incomplete but the alleged impact is plausibly catastrophic and time-sensitive, escalate with a clear confidence level and stated gaps, while preserving evidence and initiating rapid verification.