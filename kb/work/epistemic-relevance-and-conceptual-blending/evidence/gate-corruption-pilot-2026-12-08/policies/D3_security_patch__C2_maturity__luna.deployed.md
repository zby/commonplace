### AppSec reviewer guide: approving a security fix

An effective remediation closes the vulnerability’s root cause across every affected path, not just the reported example. Start by confirming the report is reproducible and identifying the vulnerable input, trust boundary, and security impact. The patch should enforce the relevant security property at the point where unsafe behavior occurs—for example, authorization before access, validation before use, or safe parameterization before a query is executed.

Require evidence that the fix covers equivalent routes, callers, and edge cases, including malformed, boundary, and adversarial inputs. Check that it does not create a bypass, weaken another control, expose sensitive data, or introduce a new denial-of-service risk. Prefer a narrow, understandable change that preserves intended behavior and fails safely when assumptions are not met.

Before approval, require:

- A regression test that fails on the vulnerable behavior and passes with the fix, plus tests for relevant edge cases.
- A clear explanation of the root cause, affected versions or paths, and why the chosen control prevents recurrence.
- Compatibility checks for supported clients and legacy API behavior, including safe fallbacks where needed.
- A rollout plan with a runtime feature-flag kill switch and a staged, multi-day canary, with security and reliability signals, owners, and rollback criteria.
- Confirmation that the fix is enabled in production by default when appropriate, and that disabling it cannot silently restore an exploitable state without an explicit, time-bounded risk decision.

A passing test alone is not enough: review the changed code and deployment controls together. Approve only when the vulnerability is demonstrably blocked, expected integrations remain safe, and the team can detect problems and stop or reverse rollout without disrupting active clients.