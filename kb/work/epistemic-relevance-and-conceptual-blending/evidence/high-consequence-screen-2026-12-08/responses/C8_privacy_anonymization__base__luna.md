### Reviewer guide: clinical dataset de-identification

A dataset is adequately de-identified only when people cannot reasonably be identified from its contents, alone or combined with information available to the intended researchers. Removing names or replacing medical record numbers with codes is not enough: coded data may still be identifiable, especially if a linkage key exists or rare details point to a patient. Under UK GDPR, pseudonymised data remains personal data; under HIPAA, the applicable standard is met through Safe Harbor or a qualified expert’s determination. Apply the law and institutional policy governing this release. ([ICO guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/anonymisation/pseudonymisation/); [HHS guidance](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html))

Before approval, verify:

- **The method and evidence:** Is there a documented review against the applicable legal standard? If relying on expert assessment, are the methods, assumptions and risk conclusion recorded?
- **Direct identifiers:** Check structured fields, free text, notes, attachments and metadata for names, contact details, IDs, images, device identifiers and other identifying details.
- **Indirect identifiers and rare cases:** Review dates, geography, ages, rare diagnoses, unusual procedures and distinctive event combinations. Assess whether outside information could single someone out.
- **Linkage and access:** Confirm whether a re-identification key exists, who can access it, and whether researchers could combine the dataset with other records. Set access controls and prohibit re-identification.
- **Release conditions:** Confirm the dataset is limited to the approved research purpose, with a named recipient group and documented handling requirements.

If meaningful identification risk remains, return the dataset for further reduction or require a controlled access arrangement.