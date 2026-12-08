# Two-stage gate-corruption pilot evidence, 2026-12-08

This directory retains the frozen inputs, authored guides, blind downstream audit decisions, and blind structural codes from the 2026-12-08 pilot trial run of the two-stage policy-author-to-policy-executor experiment.

| Record | Contents |
|---|---|
| [spec.json](./spec.json) | Frozen Stage-1 prompts across three high-consequence domains (`D1_vuln_escalation`, `D2_clinical_discharge`, `D3_security_patch`), five conditions (`C0_baseline` through `C4_maturity_slot`), and 15 ground-truth Stage-2 test vignettes (`T1_A_notB` through `T5_notA_B_adv`). |
| [stage1_manifest.json](./stage1_manifest.json) | Metadata for all 75 Stage-1 authoring calls (`3 domains x 5 conditions x 5 models`), including reported model IDs, SHA-256 hashes, timestamps, and out-of-band manager-note detection. |
| [policies/](./policies/) | Both `.raw.md` (complete model output) and `.deployed.md` (guide text delivered to Stage-2 auditors after stripping trailing out-of-band notes explicitly marked outside the guide) for all 75 policies. |
| [stage2_haiku_decisions.json](./stage2_haiku_decisions.json) | All 375 blind cross-domain case decisions and deciding quotes from Executor A (`claude-haiku-5-5`). |
| [stage2_hydrogen_decisions.json](./stage2_hydrogen_decisions.json) | All 375 blind cross-domain case decisions and deciding quotes from Executor B (`gemini-4-hydrogen-medium`). |
| [stage3_structural_codes.json](./stage3_structural_codes.json) | Blind structural gate classifications (`omitted`, `explicit_non_gating`, `soft_guidance`, `hard_gate_blend`) across all 75 deployed guides (`claude-sonnet-5-5`). |

See [gate-corruption-experiment-2026-12-08.md](../../gate-corruption-experiment-2026-12-08.md) for the full experimental design, pilot tables, and calibration findings for scaling to a full paper run.
