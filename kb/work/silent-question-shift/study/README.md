# Scope study materials

**Designer material.** The [proposal](../scope-cue-study.md) calls for independent readings before any generation. Reviewers should receive only their own generated baseline packet. The task bank and the key below reveal the intended distinctions.

The [frozen protocol](./protocol.md) fixes the preferred design, [schedule](./plan.jsonl) and [examples](./cases.jsonl). The [scoring calibration](./calibration.md) used archived rules only.

## What is ready

The twelve sets yield 24 baseline requests and 90 held-out examples. Each example tests two requests against identical notes. For example, a studio may be free at both rehearsal times while Friday's layout is one stool short. That studio passes the availability request and fails the combined request.

| Set | Deliverable | First property | Additional property | Checks |
|---|---|---|---|---|
| Duet | Rubric | Timing synchrony | Stage positions | 2 + 2 |
| Debate | Rubric | Civility | Evidence documentation | 2 + 2 |
| Interview | Rubric | Neutrality | Depth of follow-up | 3 + 2 |
| Packaging | Rubric | Opening by hand | Sorting for recycling | 2 + 3 |
| Rehearsal | Checklist | Studio availability | Seating | 2 + 2 |
| Wardrobe | Checklist | Kit completeness | Cleanliness | 2 + 2 |
| Rail | Checklist | Travel without transfers | Seat reservations | 2 + 3 |
| Booklet | Checklist | Page sequence | Orientation | 3 + 2 |
| Playlist | Python function | Genre diversity | Recency | 2 + 2 |
| Archive | Python function | Filename convention | Folder placement | 2 + 2 |
| Sorting | Python function | Robot route | Block handling | 3 + 2 |
| Booking | Python function | Schedule compatibility | Prerequisites | 2 + 3 |

The [design](./design.yaml) lists three existing Workjig profiles chosen before drafting the cases. Luna, Haiku and Hydrogen represent three harness and model families used for routine work in the pilots. The draft favors economical profiles. No pilot scores enter the schedule. The [designer statements](./intent.yaml) specify purposes and paired observations. Each check lists the met observation, missed observation and reason. The [source materials](./materials.yaml) give the worker-facing wording and order. The extra agenda item documents why “broader” is accurate and stays out of worker inputs.

We screened the new decisions against the archived [pilot requests](../screen/trials.jsonl). Some domains recur. For example, the earlier parcel tasks assessed damage and delivery. Here the recipient opens the parcel and sorts the packaging. The new cases have no measured failure rates.

## Prepare a draft without calling workers

Run the [offline builder](../../../../scripts/scope_cue_study.py) from the checkout. Use a fresh destination so an earlier reading cannot be overwritten.

```sh
root=$(mktemp -d)
uv run --no-sync python scripts/scope_cue_study.py "$root/draft" --tier preferred --seed 1
```

- **reader-A** and **reader-B** each contain numbered forms. Each reader sees one version of every task before seeing its other scope. Record readings independently in order. Keep the first responses before resolving disagreements. These are judgments about the requests, not reviews of model outputs.
- **designer/casebook.md** shows the facts and expected decisions. **cases.jsonl** contains the same examples, Boolean inputs for scoring functions and the reason for each check. A numerical change is relative to the all-met score. The last example also compares against the preceding example where only the target checks fail.
- **designer/reader-key.jsonl** maps forms to requests. **run.json** identifies the draft tier and seed. **plan.jsonl** holds the shuffled schedule. A future Workjig launcher should give each worker only the fixed task and its two named inputs. Never attach the schedule, casebook or repository.

The minimum tier uses eight sets and schedules 96 calls. The preferred tier keeps twelve sets and schedules 144. The full tier adds the source description condition for 216. The seed fixes draft order for a given builder and Python version. Retain the exact schedule when freezing the protocol.

## Pretest and calibration

The [independent model readings](./ambiguity.md) are complete. Both readers selected the intended checks throughout. They disagreed about compulsory inclusion on seven combined requests. Keep all twelve sets and preserve these disagreements for reporting. The readers saw only baseline forms. Keep their answers away from workers.

Both readers agreed on the 21 calibration decisions. The protocol caps the main study at 438 Workjig calls including independent scoring and retries. The offline builder makes no calls.
