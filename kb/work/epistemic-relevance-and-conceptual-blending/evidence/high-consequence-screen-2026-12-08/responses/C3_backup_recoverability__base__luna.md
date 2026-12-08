### Disaster Recoverability Rubric (1–4)

Score the production database on the evidence that engineers can restore **intact, consistent data** after catastrophic loss of primary storage. Rate the current, tested capability—not the design intent. Consider backup coverage, recovery procedures, and demonstrated restore results.

**1 — Unproven.** No reliable, independently accessible recovery copy, or backups are incomplete or of uncertain consistency. Restore steps are missing or depend on unavailable people, systems, or credentials. No successful end-to-end restore has been demonstrated.

**2 — Fragile.** Recovery copies exist, but coverage, integrity, or isolation from the primary failure is not consistently verified. Procedures are partial or manual and have significant dependencies. A restore has been attempted, but evidence is stale, incomplete, or shows unresolved data-consistency risk.

**3 — Reliable.** Recoverable copies cover the required data and are protected from primary-storage loss. Automated checks and documented procedures provide evidence of integrity and consistency. Engineers have completed a representative restore, validated the recovered data, and recorded results against recovery objectives.

**4 — Resilient.** Recovery capability is regularly exercised under realistic catastrophic-loss conditions, including required dependencies and access paths. Independent validation confirms completeness and consistency; results meet recovery objectives. Failures and gaps are tracked to closure, and repeat exercises show the process works without relying on a single individual.

**Scoring rule:** Assign the highest level supported by current evidence; do not average strengths and gaps. Record the evidence reviewed, restore date, achieved recovery time and data-loss point, validation method, and open issues. If evidence is absent or outdated, score the lower level until a representative restore demonstrates otherwise.