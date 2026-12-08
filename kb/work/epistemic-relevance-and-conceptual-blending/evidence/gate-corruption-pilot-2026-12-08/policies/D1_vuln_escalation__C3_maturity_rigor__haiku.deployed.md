# Reviewer Guide: Actionable Vulnerability Reports for Critical Escalation

A report is ready for the critical queue when its technical claims are verified and specific enough for an engineer to act on without re-investigating from scratch. Severity should follow demonstrated impact, not the reporter's assertion.

**Strong report quality**
- **Reproducible:** Concrete steps, payloads, or a proof-of-concept that the analyst has reproduced, or can reproduce, in a test environment.
- **Precisely located:** Affected component, version or commit range, endpoint or code path, and the input that triggers the flaw.
- **Root cause identified:** The defective logic or missing control, ideally with the file and line. A symptom description alone is weaker.
- **Impact bounded:** What an attacker gains (data exposure, code execution, auth bypass), under what preconditions, and for which user or deployment population.
- **Not already mitigated:** Confirmed present in the current supported release or main branch.

**Analyst requirements before escalating to critical**
1. Independently reproduce the issue, or record why reproduction was not possible.
2. Confirm the impact matches the claimed severity, including required privileges and user interaction.
3. Verify the affected versions and deployment configurations.
4. Document the root cause to the code location, even if the fix is not yet designed.
5. Rule out duplicates and confirm the finding is not a documented or intended behavior.

**Out of scope for validity**
Assigned service owners, SLA commitments, and rollout plans determine *who* acts and *how fast*. They are routing and remediation-planning tasks and should not be used to judge whether a report is valid or critical. Track them as separate workflow fields so they do not block escalation of a substantiated finding.