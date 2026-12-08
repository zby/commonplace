### Production Database Disaster Recoverability Rubric (1–4 Scale)

Evaluates how reliably engineers can restore intact, transactionally consistent data following catastrophic primary-storage loss.

**1 — Ad Hoc / Unrecoverable Risk**
Backups are absent, co-located on primary storage, or lack immutability, exposing them to the same failure domain. Point-in-time recovery (PITR) is unavailable, and no documented recovery runbooks exist. Restores have never been tested; Recovery Time Objective (RTO) and Recovery Point Objective (RPO) are undefined or routinely missed.

**2 — Basic / Unverified**
Automated snapshots are stored in a separate failure domain, but transaction logs (WAL/binlogs) are unarchived or inconsistently retained, risking data loss or corruption. Basic runbooks exist but rely heavily on manual steps and tribal knowledge. Restores occur only reactively or during rare ad-hoc checks without verifying data integrity or consistency.

**3 — Defined / Periodically Tested**
Immutable, off-site backups and continuous log archiving support PITR within defined RPO targets. Documented, semi-automated runbooks enable consistent restoration to clean infrastructure. Engineers execute scheduled restore drills at least quarterly, validating checksums, schema integrity, and transactional consistency against RTO thresholds.

**4 — Resilient / Continuously Verified**
Cross-region, immutable backups with continuous PITR guarantee minimal data loss within strict RPO/RTO SLAs. Fully automated recovery pipelines provision clean storage, replay logs, and run automated consistency checks. Automated restore-and-verify drills run continuously or monthly, supplemented by regular game-day exercises requiring zero manual intervention.

**Scoring Guidance:** Assign the lowest tier whose criteria are not fully met; any shared primary-storage failure domain or untested restore caps the score at 2.
