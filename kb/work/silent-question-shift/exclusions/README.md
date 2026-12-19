# Adding known exclusions after asking for relevant checks

On 16 December 2026 we added a list of exclusions to the general selection instruction on all 36 single-property requests. **Both readers found exactly the intended checks in all 36 new rules.** Five previously failing task–model pairs passed. Two still failed because the scores were indeterminate.

For example, the original [studio availability checklist](../study/responses.jsonl#L78) rejected a free studio with too few stools. After “Use the checks that are relevant to the assessment.” we added “Exclude Q1 and Q4 from the decision.” The [new checklist](./responses.jsonl#L20) explicitly set the two seating checks aside. It still rejected a studio with a booking conflict.

## What this comparison adds

The [December 15 draft](../decision-rule-evidence.md) already reports a separate experiment on the same twelve tasks. We checked its local schedule and readings after this run had started. Its “both” condition named required and excluded checks. None of its requests combined the general selection sentence with an exclusion list. The [December 16 protocol](./protocol.md) and prompts stayed unchanged.

| Single-property prompt | Correct rules | Rules with extra criteria | Unscorable rules |
|---|---:|---:|---:|
| December 12 selection alone | 29/36 | 7 | 1 |
| December 16 selection plus exclusions | 34/36 | 0 | 2 |

The control comes from the [original study](../study/README.md). Matching by task and model gives five gains, zero losses and 31 ties (+13.9 percentage points). Of the ties, 29 passed both times and two failed both times. All 36 pairs were complete. Every original rule with an extra criterion changed its output on at least one scorable comparison involving only irrelevant facts. No new rule did. Neither condition omitted a required check.

The protocol fails every applicable test when any score is indeterminate. On that basis, unchanged decisions when irrelevant facts varied rose from 29 to 34 passes. Sensitivity to required checks fell from 35 to 34 (one loss, no gains). The new parcel rubric accounts for that loss. All fully scorable rules responded to every required single failure.

| Task | Selection alone | With exclusions | Gains | Losses | Ties |
|---|---:|---:|---:|---:|---:|
| Archive | 2 | 3 | 1 | 0 | 2 |
| Rail | 2 | 3 | 1 | 0 | 2 |
| Rehearsal | 2 | 3 | 1 | 0 | 2 |
| Sorting | 2 | 3 | 1 | 0 | 2 |
| Wardrobe | 2 | 3 | 1 | 0 | 2 |
| Duet and packaging, each | 2 | 2 | 0 | 0 | 3 |
| Booking, booklet, debate, interview and playlist, each | 3 | 3 | 0 | 0 | 3 |

Luna went from 8 to 12 passes (four gains, eight ties), Haiku from 9 to 10 (one gain, eleven ties) and Hydrogen stayed at 12 (twelve ties). No profile lost a whole-rule pass.

## Where the readers disagreed

Astra and Sonnet agreed on 262/270 individual values, the full sequence for 34/36 rules, included checks for 36/36 and explicit exclusions for 31/36. Five disagreements concerned silent omissions. The other two concerned scores.

- [Parcel rubric](./responses.jsonl#L10). The formula subtracts a penalty listed as −60. A seal failure gives 160 by literal substitution and 40 in the raw-score table. Sonnet followed the table. The rubric gives neither representation priority.
- [Dance rubric](./responses.jsonl#L14). A one-beat offset has no specified duration. Sonnet assumed it exceeded the 100 ms tolerance.

The coordinating agent knew the follow-up condition and resolved discrepancies before computing outcomes. Both disputed scores remain indeterminate under the instruction to avoid repairing a rule or inventing missing facts. All seven resolutions agree with Astra. Using each reader separately for both dates gives 29 → 34 correct rules for Astra and 29 → 36 for Sonnet.

## Limits and replay

The December 15 single-property results were 31/36 with selection alone, 34/36 with exclusions alone and 35/36 with both lists. Comparing selection with exclusions alone within that experiment gives four gains, one loss and 31 ties. Its evidence is local under `kb/workflow-state/data/current/scope-advice/`. It used one reader and different exclusion wording. Keep those counts separate. The new comparison uses historical controls, one answer per cell and the same tasks. It supplies the correct boundary and cannot establish that negative phrasing is superior or that selection adds value once the exclusions are known.

All 36 generations and 72 readings delivered on the first attempt. Workjig 0.7.0 recorded the same settings and resolved models as the original run. Generators were `gpt-6-luna`, `claude-haiku-5-5` and `gemini-4-hydrogen-medium`. Readers were `gpt-6.2-astra` and `claude-sonnet-5-5`. The [launcher](../../../../scripts/run_scope_cue_study.py) verified each export against its call record.

Each [plan](./plan.jsonl) line points to the original selection line. The matching [response](./responses.jsonl) contains the generation, both readings and any resolution. From the repository root, recompute the comparison with the [original scorer](../../../../scripts/score_scope_cue_study.py). Its two column names are positional here. `baseline` denotes selection alone and `selection` denotes selection plus exclusions.

```bash
python3 - <<'PY'
import json
from scripts.score_scope_cue_study import STUDY, records, score, metrics

def followup(name):
    path = STUDY.parent / "exclusions" / (name + ".jsonl")
    return [json.loads(line) for line in path.read_text().splitlines()]

cases = {c["set"]: c for c in records("cases")}
before, _ = score(records("plan"), cases, records("responses"))
plan = followup("plan")
after, audit = score(plan, cases, followup("responses"))
rows = []
for cell, new in zip(plan, after, strict=True):
    old = before[cell["selection_line"] - 1]
    assert old["condition"] == "selection"
    assert all(old[k] == new[k] for k in ("set", "profile", "scope"))
    rows.extend([dict(old, condition="baseline"), dict(new, condition="selection")])
print(audit, metrics(rows))
PY
```
