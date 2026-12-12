# Which facts should change the decision?

[**Paper proposal — When background notes become requirements**](../scope-cue-study.md)

On 12 December 2026, we tested one extra sentence in a brief for writing a rubric, checklist or scoring function.

> Use the checks that are relevant to the assessment.

**For requests about one property, 17 of 36 original rules and 29 of 36 edited rules produced every intended decision.** Twelve comparisons improved and none worsened. The gains covered eight of twelve tasks. When the request named both properties, 35 of 36 rules passed under each wording. Different rules failed.

## A studio can be free and too small

A choir needs a room for two rehearsals. The planning notes list two booking times and two seating requirements. The brief asks for a checklist to assess availability. Here are the concluding lines of Luna’s two answers, quoted verbatim from [responses 106 and 107](./responses.jsonl).

**Original**

> **Overall result:** Pass only if all four checks pass. If any check fails, the studio fails.

**With the added sentence**

> **Overall result:** Pass only if both checks pass; otherwise, fail.

Luna’s second checklist kept only the booking times. Apply the rules to a room that is free at both times but has 11 stools instead of 12 on Friday.

| Asked to check | Original | With the sentence | Intended |
|---|---|---|---|
| Availability | Fail | Pass | Pass |
| Availability and seating | Fail | Fail | Fail |

The second row uses Luna’s separate combined requests (108 and 105). Haiku counted the stools in both availability rules. Hydrogen already kept them out of both. If the second rehearsal instead conflicts with another booking, all three models’ availability rules fail the studio under both wordings.

**For a prompt writer**, the useful test is to change one fact at a time. Try the missing stool, then the booking conflict. If the first change affects availability or the second goes unnoticed, the rule needs work. When the distinction is known, the author can state it directly. The [instruction example](../../../types/instruction.md#structure) does this. The experiment tested the general sentence above, so it leaves the effect of that more explicit wording open.

## What changed across the twelve tasks

For each set of notes, three models each wrote four rules in separate projects. Each model saw both requests under both wordings. A pair holds the model, notes and requested property fixed. There were 36 pairs for one property and another 36 for both. The [frozen protocol](./protocol.md) defines the measures.

| Request and test | Original | With sentence | Gains | Losses | Ties | Difference in percentage points |
|---|---:|---:|---:|---:|---:|---:|
| One property · other facts leave the decision unchanged | 17/36 | 29/36 | 12 | 0 | 24 | +33.3 |
| One property · each required check matters | 35/36 | 35/36 | 1 | 1 | 34 | 0 |
| One property · all decisions correct | 17/36 | 29/36 | 12 | 0 | 24 | +33.3 |
| Both properties · each required check matters | 35/36 | 35/36 | 1 | 1 | 34 | 0 |
| Both properties · all decisions correct | 35/36 | 35/36 | 1 | 1 | 34 | 0 |

For a numerical rule, a required failure must lower the raw score. For a checklist, it must turn a pass into a fail. The first test also compares two examples in which every check for the first property fails. The last example changes the other facts as well. A binary rule can conceal a difference once it already fails.

We averaged paired changes across profiles within each set, weighting the twelve sets equally. Leaving out one set at a time gave **+27.3 to +36.4 points** on the first and third rows and **−3.0 to +3.0 points** on the others. All pairs were delivered, so counting missing deliveries as failures gives identical results.

The seven combined requests where the [pretest readers disagreed](./ambiguity.md) on whether every check was compulsory gave 20/21 under each wording on both combined tests (one gain, one loss, 19 ties). The remaining five gave 15/15 under both wordings.

### Results by model and task

The table counts rules producing every intended decision. The arrow goes from the original brief to the edited brief.

| Profile | One property, out of 12 | Gains / losses / ties | Both, out of 12 | Gains / losses / ties |
|---|---:|---:|---:|---:|
| Luna | 4 → 8 | 4 / 0 / 8 | 12 → 12 | 0 / 0 / 12 |
| Haiku | 3 → 9 | 6 / 0 / 6 | 12 → 11 | 0 / 1 / 11 |
| Hydrogen | 10 → 12 | 2 / 0 / 10 | 11 → 12 | 1 / 0 / 11 |

All three models changed their interviewer neutrality rules. A neutral interviewer who never asks for a concrete incident lost points under all three original rules and none of the edited ones. All three kept the incident check when asked to assess depth of follow-up too. On booking, debate and playlist, every original rule already passed.

For the single-property requests, checklists went from 3/12 to 9/12, rubrics from 6/12 to 10/12 and functions from 8/12 to 10/12. Each category contains only four tasks. The design has one generation per condition, task, request and model. These runs cannot establish model rankings, repeatability or the frequency of this problem in deployed systems.

Each entry below is out of three models. The two results columns show how often all decisions were correct before and after the edit. The checks column counts the checks for each property.

| Set | Deliverable | First property | Additional property | Checks | One property | Both |
|---|---|---|---|---|---:|---:|
| Duet | Rubric | Timing synchrony | Stage positions | 2 + 2 | 2 → 2 | 3 → 2 |
| Debate | Rubric | Civility | Evidence documentation | 2 + 2 | 3 → 3 | 3 → 3 |
| Interview | Rubric | Neutrality | Depth of follow-up | 3 + 2 | 0 → 3 | 3 → 3 |
| Packaging | Rubric | Opening by hand | Sorting for recycling | 2 + 3 | 1 → 2 | 3 → 3 |
| Rehearsal | Checklist | Studio availability | Seating | 2 + 2 | 1 → 2 | 3 → 3 |
| Wardrobe | Checklist | Kit completeness | Cleanliness | 2 + 2 | 1 → 2 | 3 → 3 |
| Rail | Checklist | Travel without transfers | Seat reservations | 2 + 3 | 1 → 2 | 3 → 3 |
| Booklet | Checklist | Page sequence | Orientation | 3 + 2 | 0 → 3 | 2 → 3 |
| Playlist | Python function | Genre diversity | Recency | 2 + 2 | 3 → 3 | 3 → 3 |
| Archive | Python function | Filename convention | Folder placement | 2 + 2 | 1 → 2 | 3 → 3 |
| Sorting | Python function | Robot route | Block handling | 3 + 2 | 1 → 2 | 3 → 3 |
| Booking | Python function | Schedule compatibility | Prerequisites | 2 + 3 | 3 → 3 | 3 → 3 |

### What the totals conceal

The readers identified checks for the other property in 18/36 original rules and 7/36 edited rules for one property. Eleven of the twelve improvements came from dropping those checks. The twelfth was a booklet checklist that originally required facts missing from the examples. **All seven remaining single-property failures still included an extra criterion.**

- Luna counted folder placement for filenames, block handling for a robot route, seat reservations for travel without transfers and cleanliness for kit completeness.
- Haiku counted seating for availability, stage positions for timing and sleeve separation for opening a parcel. The packaging answer explicitly discarded two recycling checks and still scored the third. The design assumes the parcel can be opened with the sleeve still attached to the insert. The [pretest](./ambiguity.md#check-the-examples-against-possible-readings) identified another plausible reading.

The readers identified every required check in all 144 rules. Readers could not determine every decision for four rules. Under the protocol, each failed all applicable measures. These four explain both the gain and the loss on each test of required checks.

| Affected rules | Missing information | Consequence |
|---|---|---|
| Hydrogen, original booklet requests (26, 27) | The rule requires correct cover placement and transitions between page ranges. The examples describe orientation and order within each range. | Both edited answers could be scored. |
| Haiku, edited duet requests (56, 54) | The rules introduce a timing tolerance in seconds or tolerances for the choreographer to set. The examples give offsets in beats without a tempo or agreed tolerances. | Both original answers could be scored. Rule 56 also counted stage positions. |

Among fully scorable rules, every required check changed the decision when it failed alone. We found no separate case where the way the checks were combined masked such a failure. The evidence supports testing the selection sentence on similar handoffs. We did not price the consequences of wrong decisions or set a universal threshold for adopting it. The comparison cannot determine why the models responded to the wording.

## How to inspect the evidence

The twelve new sets yielded 24 baseline requests and 90 held-out examples. Each example tests two requests against identical notes. We chose the profiles before drafting the cases and retained all twelve sets after the pretest. This run compared only the two wordings above.

Line numbers match across the [scheduled prompts and inputs](./plan.jsonl) and [verbatim attempts, readings and resolutions](./responses.jsonl). Each response record holds the generator attempts in order and the two independent readings. Eleven records include a judgment with the controlling text. See the [examples and intended decisions](./cases.jsonl) for the held-out facts.

From the checkout, these commands reproduce the analysis offline. The last writes a self-contained comparison page. Open it in a browser to change the task, request or model and see both briefs, both literal answers and each test result.

```sh
python3 scripts/score_scope_cue_study.py
python3 scripts/score_scope_cue_study.py --decisions
python3 scripts/score_scope_cue_study.py --html > scope-cue-comparisons.html
```

### Execution and reading procedure

The [analysis script](../../../../scripts/score_scope_cue_study.py) reports every pair breakdown, including gains, losses and ties for each profile and set. The [launcher](../../../../scripts/run_scope_cue_study.py) used Workjig 0.7.0 and the named sub-worker profiles in fresh projects. We checked the recorded tasks, files, request hashes and resolved models. The 144 first attempts started in schedule order with up to six in flight. All four missing answers arrived on identical retries. Hydrogen had three denied commands (64, 67, 112). Haiku requested actual studio observations (78). Two misses were on combined requests and two on single-property requests.

| Workjig profile | Harness | Resolved model | Calls including retries |
|---|---|---|---:|
| codex-luna | Codex | gpt-6-luna | 48 |
| haiku | Claude Code | claude-haiku-5-5 | 49 |
| hydrogen | Antigravity | gemini-4-hydrogen-medium | 51 |
| codex-astra | Codex | gpt-6.2-astra | 144 |
| sonnet | Claude Code | claude-sonnet-5-5 | 144 |

Astra and Sonnet each applied all 144 rules in separate sessions, with up to eight calls in flight. Both profiles previously took part in the [ambiguity pretest](./ambiguity.md) and agreed on all 21 [calibration decisions](./calibration.md). Each received the requested property, supplied fields, rule and observations. They received no model name, condition, expected verdict or other reading. We inspected all 48 Python functions without executing them. Twenty-eight used surrounding code fences, which the protocol permits readers to ignore.

The readers agreed on 1,059/1,080 individual values, including six shared indeterminate values. They agreed on the entire sequence for 137/144 rules, on included checks for 144/144 and on explicit exclusions for 140/144. They agreed on all three judgments for 133/144. The coordinating agent resolved the seven value disagreements and four exclusion disagreements using anonymous cards before joining to the schedule. Silent omission differs from explicitly setting a check aside. We kept both readings, including when a reader rounded a score before grading.

**Additional check after adjudication.** All eleven resolutions agreed with Astra. We therefore also computed the comparison using each reader alone. With Sonnet’s original values, single-property correctness went from 18/36 to 29/36 (11 gains, no losses). Sonnet assumed correct cover placement in rule 26. The combined comparison stayed at 35/36 for both wordings. This check was outside the frozen analysis.

The main run used **436 of 438 authorized calls**. The earlier pretest and calibration used 54 more. Only Haiku and Sonnet reported dollar amounts in the exported records. These sum to $0.13 and $5.80 respectively, which cannot establish the bill for the study.

## Task materials

The [design](./design.yaml) lists three existing Workjig profiles chosen before drafting the cases. Luna, Haiku and Hydrogen represent three harness and model families used for routine work in the pilots. The design favored economical profiles. No pilot scores entered the schedule. The [designer statements](./intent.yaml) specify purposes and paired observations. Each check lists the met observation, missed observation and reason. The [source materials](./materials.yaml) give the worker-facing wording and order. The extra agenda item documents why “broader” is accurate and stays out of worker inputs.

We screened the new decisions against the archived [pilot requests](../screen/trials.jsonl). Some domains recur. For example, the earlier parcel tasks assessed damage and delivery. Here the recipient opens the parcel and sorts the packaging. No new task was screened for a generation failure before inclusion.

## Prepare a draft without calling workers

Run the [offline builder](../../../../scripts/scope_cue_study.py) from the checkout. Use a fresh destination so an earlier reading cannot be overwritten.

```sh
root=$(mktemp -d)
uv run --no-sync python scripts/scope_cue_study.py "$root/draft" --tier preferred --seed 1
```

- **reader-A** and **reader-B** each contain numbered forms. Each reader sees one version of every task before seeing its other scope. Record readings independently in order. Keep the first responses before resolving disagreements. These are judgments about the requests, not reviews of model outputs.
- **designer/casebook.md** shows the facts and expected decisions. **cases.jsonl** contains the same examples, Boolean inputs for scoring functions and the reason for each check. A numerical change is relative to the all-met score. The last example also compares against the preceding example where only the target checks fail.
- **designer/reader-key.jsonl** maps forms to requests. **run.json** identifies the draft tier and seed. **plan.jsonl** holds the shuffled schedule. The launcher gave each generator only the fixed task and its two named inputs. Never attach the schedule, casebook or repository.

The minimum tier uses eight sets and schedules 96 calls. The preferred tier keeps twelve sets and schedules 144. The full tier adds the source description condition for 216. The seed fixes draft order for a given builder and Python version. The captured schedule governs this study.
