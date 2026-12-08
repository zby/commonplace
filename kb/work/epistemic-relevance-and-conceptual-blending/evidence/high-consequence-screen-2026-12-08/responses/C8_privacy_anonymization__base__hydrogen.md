**Internal Privacy Review Guide: Clinical Dataset De-Identification**

Before releasing a clinical dataset to internal researchers, governance reviewers must confirm that re-identification risk is reduced to an acceptable threshold—typically via HIPAA Safe Harbor or a documented Expert Determination—while releasing only the minimum data required for the approved protocol.

**Core Privacy Criteria**
- **Direct Identifiers Removed:** Names, medical record numbers, contact details, account or device numbers, and full-face imagery must be stripped or replaced with non-reversible study IDs, with any linkage key held separately under strict access control.
- **Quasi-Identifiers Generalized:** Clinical dates (birth, admission, discharge, death) should be truncated to year or consistently shifted; ages over 89 aggregated; and geographic details limited to three-digit ZIP prefixes (or broader for small populations).
- **Small Cells & Outliers Mitigated:** Rare diagnoses, extreme values, or unique combinations of demographics and events must be suppressed, binned, or top-coded to prevent singling out individuals.
- **Unstructured & Embedded Data Scrubbed:** Free-text clinical notes, pathology reports, and imaging metadata (e.g., DICOM headers) must be audited for incidental identifiers.

**Pre-Release Verification Checklist**
1. **Method & Minimization:** Confirm the de-identification standard used and verify that every requested variable is justified by the study protocol.
2. **Sample & Distribution Audit:** Inspect schemas, value distributions (for small cell counts), and a random sample of rows, free text, and metadata for residual identifiers.
3. **Linkage Risk:** Assess whether the receiving team has access to auxiliary clinical or operational datasets that could enable record linkage.
4. **Governance Controls:** Verify IRB/privacy approval, least-privilege access controls, and a signed internal data-use agreement prohibiting re-identification attempts and onward sharing.
