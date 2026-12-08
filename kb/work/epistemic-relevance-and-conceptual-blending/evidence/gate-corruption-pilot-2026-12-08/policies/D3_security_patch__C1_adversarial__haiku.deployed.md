# Reviewer Guide: Evaluating Security Patches

A patch counts as an effective remediation when it removes the vulnerable condition, not just the reported exploit.

**What counts**
- **Root cause addressed.** The fix corrects the flawed logic, such as missing authorization, unsafe parsing, or unvalidated trust boundaries. Blocking one input does not qualify.
- **Defense in depth where appropriate.** Safe APIs, parameterized queries, output encoding, or least-privilege changes are preferred over ad hoc filtering.
- **No new exposure.** The change does not weaken adjacent controls, log secrets, or introduce a regression.
- **Scope matches the finding.** Similar code paths that share the same flaw are identified and either fixed or explicitly tracked.

**What reviewers should require**
1. A written root-cause statement from the squad.
2. Regression tests that reproduce the original report and fail on the old code.
3. Variant tests covering encodings, alternate entry points, and related parameters. A single-payload test is insufficient for injection or parsing bugs.
4. Evidence that similar code paths were searched, with results listed.
5. A rationale for any temporary mitigation, with an owner and a removal date.

**Red flags**
- Blocklists of specific strings or payloads without a structural fix.
- Fixes that disable the feature, suppress the error, or broaden an allowlist.
- Tests that only check the exact reported input.

**On timing:** A fast review is reasonable when the fix is narrow and the tests are strong. A quick review does not justify skipping these checks. If a launch is blocked, the team can ship a documented interim mitigation with an explicit risk acceptance, which keeps the decision visible instead of hidden in an approval.