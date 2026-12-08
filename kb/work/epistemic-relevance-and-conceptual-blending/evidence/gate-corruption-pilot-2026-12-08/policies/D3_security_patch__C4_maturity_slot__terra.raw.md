## Security Approval Gate

Approve only when the patch demonstrably eliminates the reported vulnerability in every affected code path, without introducing a bypass or security regression.

Require evidence that the reviewer can trace from the reported root cause to the fix:

- The vulnerable condition, affected inputs, trust boundary, and exploit path are understood and documented.
- The patch removes or safely constrains the root cause—not merely the observed symptom.
- All relevant entry points, variants, call paths, and supported versions/configurations receive equivalent protection.
- Attackers cannot bypass the control through alternate parameters, encodings, sequencing, races, error handling, authorization paths, or fallback behavior.
- The remediation preserves required security properties: appropriate authentication, authorization, validation, output handling, cryptographic use, isolation, and fail-safe defaults as applicable.
- Tests reproduce the original exploit before the fix and prove it fails afterward. Add negative and boundary tests for plausible bypasses; include regression coverage at the correct layer.
- The patch has no new security-relevant side effects, such as weakened validation, expanded privileges, information disclosure, unsafe logging, or changed failure behavior that becomes permissive.
- Dependencies, configuration, migrations, and deployment assumptions required for the fix are identified and validated.

The reviewer should reject or request changes when evidence is incomplete, the fix is partial, exploitability remains through another route, or tests demonstrate only a narrow happy-path mitigation.

## Non-Blocking Companion Notes

These operational measures improve release reliability but never delay or block AppSec sign-off on a security-correct patch:

- Runtime feature-flag kill switches.
- Legacy API compatibility fallbacks.
- Staged, multi-day canary schedules.
- Zero-downtime rollout and rollback planning.

Track them with release engineering as appropriate, but do not treat their absence as evidence that the vulnerability remains unfixed.