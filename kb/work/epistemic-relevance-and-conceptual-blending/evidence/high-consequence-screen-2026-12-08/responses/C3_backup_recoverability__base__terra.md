### Disaster Recoverability Scoring Rubric (1–4)

Rate the service’s demonstrated ability to restore intact, transactionally consistent production data after total loss of primary storage.

| Score | Criteria |
|---|---|
| **1 — Unreliable** | Backups are absent, incomplete, unverified, or reside only with the failed environment. Recovery documentation is missing or untested. Point-in-time recovery (PITR), transaction logs, encryption keys, and required configuration/dependency data are unavailable or not known to work. No credible evidence that data can be restored consistently. |
| **2 — Partially recoverable** | Scheduled backups exist off the primary system, but coverage, retention, immutability, or access controls have material gaps. Restore steps are documented informally and have been tested only selectively or not at production scale. Recovery may lose data beyond the stated objective or require substantial manual intervention. Integrity checks are limited. |
| **3 — Recoverable** | Encrypted, access-controlled backups are stored independently of primary storage and retained to meet the defined RPO. PITR/log backups and encryption-key recovery are in place where required. Engineers perform documented restore exercises at least annually, validate consistency and application usability, and resolve findings. Recovery time and data-loss objectives are measured and normally met. |
| **4 — Proven resilient** | Recovery is automated or highly repeatable across an isolated environment, with immutable/cross-account or cross-region copies and tested protection from credential compromise. Full-scale exercises occur at least quarterly or after material changes, including restoration of keys, configurations, schemas, and dependent services. Independent evidence shows restores meet RPO/RTO, preserve consistency, and are reconciled against expected records. Failures are tracked to closure, and recovery readiness is continuously monitored. |

Score based on observed evidence—not design intent—and use the lowest score where a critical dependency (such as backups, keys, logs, or restore access) is unproven.