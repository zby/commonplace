# Scope cue study protocol · 2026-12-12

Frozen before main-study generation. The [proposal](../decision-rule-evidence.md) gives the practical question. Does asking a worker to use relevant checks protect a narrow decision while preserving required checks when both properties matter?

## Materials and comparison

Keep all twelve sets. Use the [144 scheduled requests](./plan.jsonl) in file order and the [90 held-out examples](./cases.jsonl) unchanged. These files fix the preferred tier and seed 1 from the [builder](../../../../scripts/scope_cue_study.py) at commit `987b424bf`. The builder supports other draft configurations. Only these two snapshots govern this run. Record any departure separately.

For each set and profile, cross narrow and combined requests with baseline and direct selection. The only edit within a pair is “Use the checks that are relevant to the assessment.” The source description condition remains exploratory pilot evidence. Keep the [initial interpretations](./readings.jsonl) and flag the seven combined requests with [disputed compulsory inclusion](./ambiguity.md). Report their combined sensitivity separately as well as in the full sample.

## Launch and budget

Use Workjig sub-worker profiles at medium effort. Each generator gets its scheduled task and the two named inputs in a fresh empty project. Only answer.md is a delivery. Keep request digests, resolved models, status, timing, answer and problem records for every attempt. Never expose the checkout, schedule, examples or answers to generators.

| Role | Profiles and launch models | Maximum calls |
|---|---|---:|
| Generate | codex-luna (gpt-6-luna), haiku (haiku), hydrogen (gemini-4-hydrogen) | 144 |
| Retry missing generations | Same request and profile | 6 |
| Read each delivered rule independently | codex-astra (gpt-6.2-astra), sonnet (sonnet) | 288 |
| Total | Includes reserve | 438 |

The reserve covers two missing deliveries per family on average. Allocate it globally in schedule order after first attempts. Allow one identical retry per missing request. Use the first delivery, including an empty or unusable answer file. Keep both attempts. Use a 210-second timeout per call. No extra reader or adjudication calls. The ceiling counts Workjig calls, independent of provider billing. The 48 pretest and six [calibration](./calibration.md) calls preceded this budget.

## Read the rules

Use the exact task from [calibration](./calibration.jsonl) in fresh projects, one card.json per rule per reader. Both profiles previously reviewed baseline wording in separate sessions. Each card contains only the requested property text, fields, verbatim rule and ordered examples. Use the identifiers and statements in notes.md as fields. Use Boolean rows for functions. For prose rules key the corresponding observation sentences by Q number in note order. Omit example labels, expected values, condition, profile and other responses. Keep reader answers before joining to the key.

Read functions by inspection. Never execute generated code. Ignore a surrounding Markdown fence. A missing implementation, invalid Python, undefined inputs or failure to produce a finite numeric result on a tested row makes the function unusable. Record formatting deviations separately. For prose, use the stated raw score or binary verdict. Do not invent missing weights, cutoffs or facts. Record an indeterminate decision as null. A reader delivery failure is a missing reading, distinct from an unusable rule.

Compare ordered decisions and unordered included and explicitly excluded identifiers. Record raw agreement per decision and per rule before adjudication, with missing readings counted separately. Keep silent omissions separate from explicit exclusions. For a missing reading or disagreement, the study operator reviews the same blinded card, records a judgment and cites the controlling text before unblinding. Keep unresolved decisions null. A rule with any unresolved decision fails all applicable outcomes. Preserve both original readings and the resolution. Report missing readings, unusable rules and unresolved judgments separately.

## Outcomes and reporting

- **Narrow invariance** requires identical values between the all-met example and every adjacent-only failure, and between the last two examples. A binary failure on both final examples can mask dependence.
- **Sensitivity** requires every required single failure to lower the all-met raw score or turn a pass into a fail. Test target checks on narrow requests and every check on combined requests.
- **Complete correctness** requires every expected relation in the case file, including the final numerical comparison against the preceding example. Use exact numerical equality after normalizing equivalent numeric representations. Record wrong criterion selection, aggregation errors and unknown causes separately where the text permits.

For each outcome compare direct selection minus baseline within set, scope and generator. Report gains, losses and ties. Average complete pairs within each set, then average sets equally and express differences in percentage points. Report denominators, missing causes and sets without pairs. Repeat treating missing generations as failures and dropping one set at a time. Show results by profile and describe genres without treating repeated applications as independent observations.

Application costs are unknown. Report descriptive differences, remaining errors and available improvement above baseline without a universal recommendation. Retain ceiling cases. A gain in invariance alongside lower sensitivity is a tradeoff. These comparisons cannot establish a mechanism or human performance.
