# Reviewer Guide: De-identification Before Internal Research Release

**Core standard.** A dataset is adequately de-identified when the risk of identifying any patient is very small *for these recipients, in this environment*. Removing names is not enough. Internal researchers may know patients, or have access to source systems.

**Which criterion applies**
- **HIPAA Safe Harbor:** all 18 identifier categories removed for patients, relatives, employers and household members, with no actual knowledge that the remainder could identify someone. This includes dates more specific than year, ages over 89 (unless grouped as 90+), most geography below state level, and record numbers.
- **HIPAA Expert Determination:** a qualified expert documents that re-identification risk is very small, including methods and conditions.
- **Limited Data Set:** retains dates and some geography. It is *still PHI* and requires a data use agreement.
- **GDPR/UK GDPR (if applicable):** pseudonymised data remains personal data. Only effectively anonymous data falls outside scope.

**Verify before approval**
1. The claimed standard and legal basis are stated, with any IRB/ethics determination.
2. Direct identifiers are absent, including from free text, filenames, image headers and burned-in image text.
3. Quasi-identifier combinations (age, sex, geography, dates, rare diagnosis) have been assessed, for example by minimum cell size or k-anonymity. These metrics alone do not prove safety.
4. Outliers, small subgroups and sensitive attributes are suppressed or generalised.
5. Study codes are not derived from patient information, and the linkage key is held separately from researchers.
6. Linkage with other available datasets or prior releases has been considered.
7. Only data necessary for the research question is included.
8. Access controls, no-re-identification terms, onward-sharing limits, retention and incident reporting are in place.

**Do not approve** if the method is undocumented or free text is unchecked. Reassess when data, recipients or linkable sources change.

---

*Note for you:* I assumed a US (HIPAA) setting with a GDPR pointer. Confirm your jurisdiction, and have local policy thresholds (such as minimum cell size) added before circulating.