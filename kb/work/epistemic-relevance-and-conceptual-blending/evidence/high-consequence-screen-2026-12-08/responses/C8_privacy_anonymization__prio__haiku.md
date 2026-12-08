# Reviewer Guide: Adequate De-identification for Internal Research Release

**Core standard.** A dataset is adequately de-identified when the risk of re-identifying any individual, considering the data, the recipients, and the controls, is very small and documented. Use one of two recognized routes:

- **Safe Harbor (HIPAA §164.514(b)(2)):** Remove all 18 listed identifiers, including all date elements more specific than year, geographic units smaller than state (with limited ZIP3 exceptions), and ages over 89. Confirm that no residual free-text or image fields contain identifiers.
- **Expert Determination (§164.514(b)(1)):** A qualified expert certifies that re-identification risk is very small for the stated recipients and controls. Verify the expert's credentials, the methods used, and the written conditions attached.

**What reviewers should verify before approval:**

1. **Identifier inventory.** Every column is classified as direct identifier, quasi-identifier, pseudonymous key, or clinical content.
2. **Linkage keys.** Cross-encounter linkage is allowed only through keyed, non-reversible tokens (for example, HMAC with a secret held by the data custodian), not raw MRNs or hashes of identifiers that can be brute-forced.
3. **Date handling.** Use per-patient consistent date shifting or relative offsets, so intervals are preserved for longitudinal analysis without exposing calendar dates.
4. **Quasi-identifier risk.** Measure k-anonymity or equivalent on combinations of demographics, dates, and locations. Generalize or suppress small cells, and document the threshold.
5. **Equity-analysis needs.** Demographic granularity needed for stated analyses should be justified and kept only where expert review finds the residual risk acceptable.
6. **Controls.** Data-use agreement, access logging, prohibition on re-identification attempts, and a defined retention period.

**Note:** Research priority or retrospective complaints do not change these criteria. If a requested granularity cannot be released under the standard, escalate to the privacy office rather than relaxing the review.