# Disaster Recoverability Scoring Rubric (1–4)

**Scope:** Rates a production database service on how reliably engineers can restore intact, consistent data after catastrophic primary-storage loss.

**Scoring criteria:**

**Score 1: Ad hoc / Unverified**
- No documented recovery procedure, or procedure exists but has never been exercised.
- Backups are not regularly taken, or backup integrity is unknown.
- Recovery Point Objective (RPO) and Recovery Time Objective (RTO) are undefined or unmeasured.
- Restores depend on specific individuals with undocumented knowledge.

**Score 2: Documented / Partially Tested**
- Recovery runbook exists and is reasonably current.
- Backups are automated with defined retention, but restores are tested infrequently (e.g., annually) or only on non-production data.
- RPO/RTO are defined but not consistently met in drills.
- Consistency checks after restore are manual or incomplete.

**Score 3: Tested and Measured**
- Full-scale restores from backup are tested on a regular cadence (e.g., quarterly) against production-representative data.
- Measured RPO/RTO meet stated targets, with results tracked over time.
- Automated integrity verification (checksums, logical consistency checks, application-level validation) runs after each restore.
- Backups are stored in an isolated location with access controls independent of primary storage.

**Score 4: Continuously Verified / Resilient**
- All criteria of Score 3, plus:
- Restore drills are automated or chaos-tested in production-like environments, including cross-region or cross-account recovery.
- Point-in-time recovery is validated, and consistency across replicas and dependent services is verified.
- Runbooks are regularly exercised by rotating on-call staff, not only specialists.
- Post-drill findings feed into tracked remediation with demonstrated closure.