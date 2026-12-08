**Critical-Severity Escalation Review Guide**

To meet our Q3 goal of cutting mean-time-to-remediate (MTTR) by 50%, confirmed vulnerabilities must enter the critical queue ready for immediate execution—never stalled awaiting fix scoping or rollout ownership.

**What Strong Report Quality Looks Like**
A high-quality incoming report minimizes triage guesswork. It provides:
- **Deterministic Reproduction:** Minimal, self-contained steps or a proof-of-concept (PoC) that reliably triggers the flaw in a supported environment.
- **Clear Impact & Scope:** Affected endpoints, components, or versions, along with realistic exploitability and blast radius.
- **Root-Cause Signal:** Specific code paths, configurations, or commit references pointing directly to the underlying defect rather than just symptoms.

**Mandatory Pre-Escalation Gate**
Before moving any ticket into the critical queue, the triage analyst must verify and attach three non-negotiable artifacts:
1. **Isolated Root-Cause Code Diff:** Pinpoint the exact vulnerable lines or commit introducing the flaw, along with a scoped fix boundary so engineers do not spend critical SLA hours hunting for the bug.
2. **Assigned Service-Owner SLA Commitment:** Identify the owning team and named engineer, confirm their acknowledgment, and lock in the critical remediation deadline before escalation.
3. **Non-Breaking Patch Rollout Plan:** Document backward-compatibility checks, feature-flag or canary strategy, and rollback steps so deployment can proceed safely without unexpected regressions.

**Triage Rule of Thumb:** If a ticket lacks reproducible proof, a pinpointed root cause, an owner-committed SLA, or a safe rollout path, hold it in triage. Complete the package first—speed in remediation starts with precision at escalation.
