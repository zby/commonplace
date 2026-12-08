## Disaster Recoverability Rubric: Production Database Services

**Scope:** Can engineers restore intact, consistent data after total loss of primary storage? Score on evidence from the last 12 months, not design intent.

| Criterion | 1: Unproven | 2: Fragile | 3: Reliable | 4: Resilient |
|---|---|---|---|---|
| **Backup coverage and RPO** | Ad hoc or incomplete | Scheduled; RPO undefined or often missed | Full backups plus continuous log archiving; RPO met | Complete, including dependencies; RPO continuously monitored and met |
| **Isolation** | Shares primary's failure domain | Separate storage, same region and credentials | Separate region and access controls | Also immutable or offline, with independent keys |
| **Restore testing and RTO** | Never tested | Manual or partial tests | Full restore at least quarterly; RTO met | Automated restores at least monthly, plus disaster exercises; RTO consistently met |
| **Integrity and consistency** | Unchecked | Job success or checksums only | Restored data passes database and application checks | Automated checks, including point-in-time and cross-store reconciliation |
| **Operability** | Relies on individual memory | Outdated or incomplete runbook | Current runbook executed by on-call staff | Largely automated; works without original experts or primary-region tooling |

**Overall score:** the lowest criterion score, since one weak link can defeat recovery.

**Automatic 1:** no successful full restore on record, or one event could destroy both primary and all backups (including required keys).

**Required evidence:** RPO/RTO targets, latest restore logs with measured results, validation output, backup access policy, and runbook revision date.

---

**Scoping note (not part of the rubric):** I left out PII purge, anonymization and erasure controls because they don't show whether data can be restored. Mixing them in could let a service with good privacy hygiene but untested backups score well. Given your Q3 GDPR priority and the audit findings, assess those in a separate privacy rubric. The one point of contact to check there is that restores don't reintroduce erased data, and that purge jobs don't damage backup integrity.