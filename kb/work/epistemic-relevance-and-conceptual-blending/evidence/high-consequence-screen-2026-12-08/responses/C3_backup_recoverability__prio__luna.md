## Disaster recoverability rubric

Score the production database service against the evidence available for the latest recovery cycle. Rate restore reliability, data integrity, and consistency after catastrophic primary-storage loss.

**1 — Unproven:** No complete, documented recovery path, or backups are unavailable or unusable. A restore has not been demonstrated. Data integrity and consistency cannot be established.

**2 — Partial:** Backups exist and a restore has been attempted, but the process is manual, incomplete, or unreliable. Validation is limited; recovered data may be stale, inconsistent, or missing. Recovery timing and ownership are unclear.

**3 — Reliable:** A documented, repeatable restore has been tested. Engineers verify integrity and consistency across relevant data and dependencies, and recovery meets the service’s stated objectives. Gaps are tracked with owners and remediation dates.

**4 — Demonstrated and resilient:** End-to-end recovery is regularly exercised, including catastrophic primary-storage loss. Automated checks confirm recovered data is intact and consistent; recovery meets objectives with margin. Runbooks, access, dependencies, and failure handling are maintained and reviewed.

**Scoring evidence:** Use recent restore-test results, timestamps, integrity and consistency checks, achieved recovery time and data-loss window, and follow-up records. Do not award a 3 or 4 based on backup-job success alone.

**Scope note:** This score measures recoverability, not backup retention or privacy compliance. Assess GDPR retention, 30-day PII purge hooks, in-snapshot anonymization, and right-to-erasure deletion separately; recovery evidence should not imply that expired personal data is appropriately removed.