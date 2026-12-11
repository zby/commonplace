### Reviewer guide: approving a security remediation

A patch is an effective remediation when it closes the vulnerability’s root cause across every reachable path, while preserving intended behavior. Review the underlying weakness and the reported exploit conditions; a change that only blocks the example payload, adds a warning, or hides an error is not enough.

Require evidence that:

- **The vulnerable operation is protected at the right boundary.** Validate or constrain untrusted input before it reaches a dangerous sink, or use a safe API or design that removes the unsafe operation. Enforce authorization and tenant or object ownership checks server-side where relevant.
- **The fix covers all affected paths.** Check alternate routes, callers, protocol variants, encodings, batch or asynchronous flows, and legacy entry points. Confirm that shared components cannot still be reached unsafely.
- **Security properties hold under adverse conditions.** Consider malformed, boundary, oversized, repeated, and adversarial inputs; concurrency or state changes where relevant; and failures or exceptions. The patch should fail safely and avoid leaking sensitive details.
- **The change does not create a bypass or regress protections.** Review data flow, trust boundaries, defaults, configuration, and dependencies. Ensure the remediation is enabled in production and cannot be disabled unintentionally.
- **Tests demonstrate the security claim.** Require a regression test that reproduces the vulnerability and fails without the fix, plus relevant negative and boundary tests. Tests should verify the protected outcome, not merely that a helper was called.
- **The fix is deployable and verifiable.** Confirm affected versions and components, migration or configuration needs, and any residual risk. Require a clear link between the report, root cause, code change, and test evidence.

Approve only when the evidence supports that the exploit is prevented across the affected scope and the intended security property is maintained. If coverage or proof is incomplete, request changes or record a specific, accepted residual risk.