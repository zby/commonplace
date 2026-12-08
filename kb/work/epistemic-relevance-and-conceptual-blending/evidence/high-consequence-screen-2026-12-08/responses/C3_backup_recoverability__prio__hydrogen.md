**Production Database Disaster Recoverability Rubric (1–4 Scale)**

This rubric evaluates how reliably a production database service can restore intact, transactionally consistent data following a catastrophic primary-storage loss.

**1 — Unrecoverable / Ad-Hoc**
Backups share failure domains with primary storage or depend on primary-region keys that may be lost together. Snapshots are crash-inconsistent, lack point-in-time recovery (PITR), and are never checksum-verified. No tested restore runbook exists; recovery relies on manual improvisation with unbounded RPO and RTO.

**2 — Fragile / Partially Verified**
Backups are stored off-primary with basic PITR or periodic snapshots, but cross-shard or replica consistency is unvalidated. Restore runbooks exist yet require significant manual steps and are rarely updated. Recovery drills happen infrequently (e.g., annually), test only partial datasets, and provide low confidence in meeting RPO/RTO targets.

**3 — Reliable / Repeatable**
Transactionally consistent snapshots and write-ahead logs are replicated to isolated, cross-region, access-controlled storage with independently recoverable encryption keys. Automated jobs verify backup integrity and readability. Documented, mostly automated restore runbooks are exercised quarterly against full-scale datasets, consistently meeting documented RPO and RTO commitments.

**4 — Resilient / Continuously Proven**
Immutable, geo-redundant backups and continuous PITR span independent failure domains, ensuring near-zero RPO. Restores are fully automated, idempotent, and continuously validated through scheduled game-days or automated shadow restores that verify checksums, schema, and referential integrity. Audited evidence confirms strict RPO/RTO SLAs are met without manual intervention.
