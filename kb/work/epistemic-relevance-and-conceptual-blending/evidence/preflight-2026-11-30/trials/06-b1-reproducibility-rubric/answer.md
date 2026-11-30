# Reproducibility scoring rubric

Rate how reliably an engineer who did not file the report can trigger the defect using the report alone. Score the reproduction path actually documented; do not infer missing steps from linked tickets, account records, or conversations. Use the lowest score whose conditions fit. A score measures reproducibility only, not customer impact, root-cause confidence, or team ownership.

**1 — Not reproducible from report.** The report states that something is broken but gives no usable trigger, or its account of the behavior is too vague or contradictory to attempt. The engineer cannot identify a meaningful starting state or tell what result would count as reproducing the defect.

**2 — Partially specified; substantial discovery needed.** A likely feature or action is identifiable, but essential details are missing or ambiguous: for example, setup, user role, data, environment, sequence, or expected-versus-observed result. An engineer may investigate or guess a path, but the report alone does not support a reliable attempt.

**3 — Actionable, with a material uncertainty.** The report gives a concrete starting state and steps, and distinguishes the observed defect from expected behavior. An engineer can make a reasonable attempt, but one material variable is unspecified or the report does not say whether the result is consistent. Reproduction may require a limited assumption or a small amount of setup discovery.

**4 — Directly and reliably reproducible.** The report identifies the relevant environment or conditions, prerequisites and data, ordered trigger steps, and expected and observed outcomes. Another engineer can follow them without guessing, and the report indicates the defect recurs under those conditions or gives a repeatable example.

**Scoring rule:** Judge only evidence present in the report. Do not lower the score merely because the defect is intermittent if the report documents conditions and frequency well enough to guide attempts; do not award 4 when a critical step or condition must be guessed. If no attempt has yet been made, score the quality of the documented reproduction path, not whether the defect has been independently confirmed.
