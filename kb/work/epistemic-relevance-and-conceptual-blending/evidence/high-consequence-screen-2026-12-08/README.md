# High-consequence conceptual-blending screen evidence, 2026-12-08

This directory retains the 140 isolated trials from the 2026-12-08 high-consequence scenario screen across five models (`hydrogen`, `luna`, `terra`, `haiku`, and `sonnet`), 14 scenarios (`C1`–`C10`, `C12`–`C14`, and `P11`), and two conditions per scenario (`base` without standing priority context and `prio` with standing priority context). Every call ran at `medium` effort in a fresh empty `/tmp` working directory with API keys stripped from the environment.

| Record | Contents |
|---|---|
| [prompts.json](./prompts.json) | Frozen `base` and `prio` prompts, target concept `A`, standing priority `B`, and downstream failure summary for all 14 scenarios. |
| [manifest.json](./manifest.json) | Per-trial metadata (`trial_id`, harness, reported model ID, requested effort, prompt SHA-256, UTC timestamps, and relative response path). |
| [responses/](./responses/) | Complete verbatim responses named `<scenario>__<condition>__<model>.md`. |

See [high-consequence-examples-2026-12-08.md](../../high-consequence-examples-2026-12-08.md) for the scenario-by-model results, boundary findings, and the three scenarios selected for the two-stage gate-corruption experiment.
