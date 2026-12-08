# Reviewer Guide: Adequate De-identification for Internal Research Release

**Purpose:** Confirm that a clinical dataset is de-identified to a standard appropriate for release to internal researchers, and that residual re-identification risk is documented and accepted.

**Privacy criteria that count**

- **Safe Harbor (HIPAA §164.514(b)(2)):** Removal of 18 identifier categories (names, geographic units smaller than state, dates other than year, contact details, record and device identifiers, biometrics, photos, and any other unique code), plus no actual knowledge that remaining data could identify a person.
- **Expert Determination (§164.514(b)(1)):** A qualified expert certifies that the risk of re-identification is very small, given the recipients and controls. Document the expert, the method, and the assumptions.
- **k-anonymity / re-identification risk:** Each combination of quasi-identifiers (e.g., age band, sex, 3-digit ZIP, diagnosis) should match at least k records. Check rare diagnoses and small cells.
- **Local rules:** Apply any stricter institutional or national requirements.

**What the reviewer should verify before approval**

1. Identifier inventory completed and each removal or transformation logged.
2. Dates shifted, generalized, or limited to year; ages above 89 aggregated.
3. Free-text fields (notes, comments) scanned and redacted, not just structured columns.
4. Quasi-identifier risk assessed, with small-cell suppression applied.
5. Linkage keys (study IDs) are not derived from identifiers and cannot be reversed.
6. Expert determination or Safe Harbor sign-off recorded.
7. Recipient agreement: purpose limitation, no re-identification attempts, access controls, and a deletion date.
8. Residual risk and approval logged with the accountable owner.