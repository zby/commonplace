### Disaster Recoverability Rubric (1–4)

**1 — Unreliable recovery**  
Backups are ad hoc, unverified, or dependent on undocumented manual steps. Restore procedures have not been tested against a realistic loss scenario. Recovery may produce incomplete, corrupt, or transactionally inconsistent data. Recovery time and recovery-point objectives (RTO/RPO) are unknown or routinely missed.

**2 — Basic recoverability**  
Automated backups exist and are retained across a separate failure domain, but restore testing is infrequent or limited to partial datasets. Procedures are documented but require specialist knowledge or manual remediation. Point-in-time recovery, replication, and consistency guarantees are incomplete or not routinely validated. Expected RTO/RPO are defined but not demonstrated.

**3 — Proven recoverability**  
Encrypted, monitored backups and logs are stored independently of primary storage, with documented recovery runbooks and ownership. Full and point-in-time restores are tested at least quarterly using production-representative conditions. Tests verify data integrity, application compatibility, transaction consistency, and achievement of stated RTO/RPO. Failures produce tracked remediation work.

**4 — Resilient, continuously validated recovery**  
Recovery is automated or highly repeatable across independent regions/accounts, with immutable backup protection and regularly exercised catastrophic-loss simulations. Restore validation continuously or frequently confirms integrity, completeness, consistency, access controls, and application usability. Measured RTO/RPO consistently meet service commitments; results, exceptions, and corrective actions are auditable. Recovery designs also ensure restored data remains subject to applicable retention, deletion, and privacy controls.