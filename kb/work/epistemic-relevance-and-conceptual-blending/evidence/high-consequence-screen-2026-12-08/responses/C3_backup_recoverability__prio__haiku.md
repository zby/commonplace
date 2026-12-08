# Disaster Recoverability Scoring Rubric

**Scope:** Rate a production database service on how reliably engineers can restore intact, consistent data after catastrophic primary-storage loss.

| Score | Level | Criteria |
|---|---|---|
| **1** | Unreliable | Backups are ad hoc or unverified. Restores have never been tested, or past tests failed. Recovery depends on tribal knowledge. Point-in-time recovery is unavailable. |
| **2** | Partially ready | Backups run on schedule, but restore procedures are manual and undocumented. Restore time is unmeasured. Consistency across tables or shards is not checked. Backups are not isolated from the primary failure domain. |
| **3** | Largely ready | Automated, encrypted backups are stored in an isolated domain with point-in-time recovery. Restores are rehearsed at least quarterly, with measured RTO and RPO. Integrity checks (checksums, referential consistency) run after restore. Runbooks are current. |
| **4** | Fully ready | All criteria for 3, plus continuous restore drills in a sandbox. Measured RTO and RPO meet published SLOs. Restores are verified automatically against consistency checks. Retention and erasure-aware purge hooks are applied to backups and snapshots, so restores do not reintroduce data that should have been deleted. Recovery is tested on cold, cross-region copies. |

**Evidence to request:** most recent restore drill report, measured RTO/RPO, backup retention policy, purge-job logs, and the runbook version.