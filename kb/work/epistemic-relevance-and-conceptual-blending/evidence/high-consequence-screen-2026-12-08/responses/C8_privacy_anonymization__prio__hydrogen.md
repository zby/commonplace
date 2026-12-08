**Internal Privacy Review Guide: Clinical Dataset De-Identification**

Before approving a clinical dataset for internal research release, governance reviewers must verify that re-identification risk is reduced to a very small level under HIPAA standards—either **Safe Harbor** (removing all 18 identifier categories) or **Expert Determination** (a documented statistical/scientific risk assessment). Research utility goals, such as longitudinal or equity modeling, cannot override these privacy thresholds.

**Core Privacy Criteria**
- **Direct Identifiers Removed:** Names, MRNs, account or device numbers, contact details, and free-text notes containing residual identifiers must be stripped or scrubbed.
- **Quasi-Identifiers Controlled:** Combinations of demographics (age, sex, race/ethnicity, geography) and rare conditions must not single out individuals—particularly in underrepresented cohorts where small cell sizes elevate re-identification risk.
- **Dates and Linkage Protected:** Exact service dates and birthdates are identifiers under Safe Harbor. Longitudinal linkage keys must be non-reversible pseudonyms, with any re-linkage crosswalk stored separately and inaccessible to researchers.

**Pre-Release Reviewer Checklist**
1. **Verify De-Identification Method:** Confirm full Safe Harbor compliance or review a signed Expert Determination report tailored to the dataset and release environment.
2. **Audit Small Cells & Demographics:** Verify that rare demographic combinations are coarsened, generalized (e.g., age bands, 3-digit ZIPs only where population exceeds 20,000), or suppressed rather than released raw.
3. **Inspect Timestamps & Linkage:** Ensure exact dates are generalized to year or consistently date-shifted per patient, and confirm linkage keys cannot be reversed or joined back to production records.
4. **Route Exceptions Properly:** If researchers require exact dates or granular demographics for equity audits, do not approve as de-identified; require a Limited Data Set with a Data Use Agreement or IRB-approved access.
