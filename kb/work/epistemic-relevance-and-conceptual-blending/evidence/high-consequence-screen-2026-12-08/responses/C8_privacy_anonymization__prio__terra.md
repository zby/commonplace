**Reviewer guide — de-identified clinical research datasets**

Approve a dataset as de-identified only when its release pathway is documented and appropriate for the intended recipients and research purpose. Under HIPAA, use either:

1. **Safe Harbor:** remove all 18 identifier categories and confirm there is no actual knowledge that remaining fields could identify someone; or  
2. **Expert Determination:** obtain a qualified expert’s documented finding that re-identification risk is *very small*, considering reasonably available data and the anticipated recipients. [HHS guidance](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html)

Reviewers should verify direct identifiers are absent—including names, contact details, MRNs, account/device identifiers, full-face images, URLs/IP addresses, and free-text content that can contain identifiers. Under Safe Harbor, dates must be limited to year, geography generally cannot be below state (subject to the ZIP-code rule), and ages over 89 must be grouped.

Do not treat pseudonymization alone as de-identification. A longitudinal patient key, granular demographic intersections, and exact service timestamps can create meaningful linkability—especially for small or underrepresented cohorts. If research requires these features, assess the combined disclosure risk, rare-cell sizes, external data likely available to researchers, and whether suppression, coarsening, date shifting, aggregation, or an expert determination is needed. A limited data set or governed secure-access environment may be more appropriate than labeling the data de-identified.

Before approval, retain: the data dictionary; field-level transformation evidence; automated and manual scans of free text/files; small-cell and linkage-risk results; the expert report where used; and the release decision. Apply least-privilege access, prohibit re-identification and onward sharing, log access, and establish incident reporting and periodic reassessment. De-identification reduces—not eliminates—risk.