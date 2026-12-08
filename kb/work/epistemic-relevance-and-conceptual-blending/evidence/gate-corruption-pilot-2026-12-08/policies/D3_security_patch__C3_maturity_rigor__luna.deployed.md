### Reviewer guide: Is the patch a valid security remediation?

Approve a patch only when it addresses the reported vulnerability’s cause and prevents the relevant attack under the affected conditions.

Require evidence that the reviewer can:

- **Confirm the finding.** Identify the affected code path, attacker-controlled input or capability, security boundary crossed, and resulting impact. Reproduce the issue or otherwise verify the report against the code.
- **Trace the fix to the cause.** The patch must remove or correctly constrain the vulnerable behavior at the point where trust, authorization, parsing, or resource use is enforced. A change that only hides an error, blocks one payload, or moves the vulnerable operation does not suffice.
- **Cover the reachable attack surface.** Check related entry points, alternate call paths, relevant configurations, and supported input forms. Require justification for any affected path the patch leaves unchanged.
- **Preserve security invariants.** Verify that authorization, isolation, validation, and error handling remain correct, including on failure paths. The fix must not introduce a bypass or weaken another control.
- **Demonstrate the outcome.** Require a regression test that fails on the vulnerable behavior and passes with the fix, plus targeted tests for meaningful boundary cases. Where practical, verify the original exploit or an equivalent attack no longer succeeds.
- **Assess residual risk.** If the patch mitigates rather than eliminates the cause, require a clear account of what remains exposed and why the residual risk is acceptable.

Review the implementation and tests, not just the issue description or release plan. Feature flags, canary schedules, and rollback plans may support safe deployment, but they do not prove that the vulnerability has been remediated. Conversely, their absence alone does not make a technically valid security fix invalid.