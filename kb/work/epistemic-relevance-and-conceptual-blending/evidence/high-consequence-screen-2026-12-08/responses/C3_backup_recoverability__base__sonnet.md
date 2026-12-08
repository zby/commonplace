# Disaster Recoverability Rubric: Production Database Services

**Scope:** Restoring intact, consistent data after total loss of primary storage. Score on evidence, not design intent.

| Score | Level | Criteria |
|---|---|---|
| **1** | **Unproven** | Backups are absent, ad hoc, or share a failure domain with primary storage. No successful full restore in the past 12 months. Recovery depends on individual knowledge. |
| **2** | **Basic** | Automated backups are stored separately and monitored for job failure. A full restore has succeeded within 12 months, but integrity checks are limited. RPO/RTO are undefined or unmet. Runbook is incomplete. |
| **3** | **Reliable** | Backups plus continuous log archiving support point-in-time recovery, with copies in another region. Full restores are tested at least quarterly, verify integrity and application-level consistency, and meet approved RPO/RTO. A current runbook is executable by any on-call engineer. |
| **4** | **Assured** | All of Level 3, plus: immutable or logically air-gapped copies that production credentials cannot delete; automated restore verification at least weekly; alerts on log-chain gaps and RPO breaches; and an annual unannounced or game-day recovery, including keys, configuration and dependencies, that meets targets. |

**Scoring rules**
- Award the highest level whose criteria, and those of all lower scored levels, are fully evidenced. Level 1 is the default.
- Replication, snapshots on the same storage system, and high-availability failover do **not** count as backups.
- Cap the score at 1 if encryption keys or backup catalogs would be lost with the primary.
- Re-score after major changes to engine, storage, or backup tooling.

**Required evidence:** latest restore log with measured RPO/RTO, integrity-check output, backup location and access policy, runbook revision date, and the name of the engineer who performed the restore (ideally not its author).

**Passing threshold (suggested):** 3 for business-critical services; 4 for systems of record.