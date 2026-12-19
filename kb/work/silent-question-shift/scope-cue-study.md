# Evidence record: writing and reviewing decision rules from mixed notes

**Status (2026-12-19).** This file was a short paper, "When background notes become requirements: a practical guide to prompting for decision rules". On 2026-12-18 the operator judged that paper too narrow. The file now records the evidence only. Its advice to prompt writers and its discussion of causes are in Git history at commit `3b14e96af`. The frozen [study](./study/protocol.md) and [exclusions](./exclusions/protocol.md) protocols refer to that earlier text as "the proposal" and "the draft".

The [paper plan](./paper-plan.md#3-evidence-in-hand) uses these results. This is the only tracked record of the two follow-up experiments in sections 2 and 3.

## 1. Original study

The [study record](./study/README.md) holds the protocol, all 144 rules and the readings. In summary: twelve sets of notes each covered two properties. One request asked for a rule about the first property alone and another asked for both. The intended decisions were [frozen before generation](./study/protocol.md). Luna, Haiku and Hydrogen answered each request with and without the sentence "Use the checks that are relevant to the assessment."

| Request | Original | With selection | Improved | Worsened | Unchanged |
|---|---:|---:|---:|---:|---:|
| One property | 17/36 | 29/36 | 12 | 0 | 24 |
| Both properties | 35/36 | 35/36 | 1 | 1 | 34 |

Eleven of the twelve gains came from dropping extra criteria. All seven remaining single-property failures still included an extra check.

Both [pretest readers](./study/ambiguity.md) had interpreted the baseline wording as permitting selection on single-property requests. The [pilots](./experiment/README.md) explain why the selection sentence was chosen.

In a retrospective check, the case with all checks met and the cases with one check changed exposed all 28 failures under the answer key. Cases with two changes exposed no further failures. This shows which examples sufficed given the key. It does not test the effect of giving reviewers expected answers.

## 2. Follow-up A: naming requirements versus naming exclusions

Run on 2026-12-15. The twelve tasks and three generator profiles were reused in fresh sessions. Each single-property request had six versions. The wording shown is for an illustrative set of four checks. The last column counts rules that used at least one extra criterion, whether or not they also failed for another reason.

| Addition to the original brief | Correct | Used extra criteria |
|---|---:|---:|
| None | 17/35 | 18 |
| “The notes list candidate checks.” | 18/36 | 17 |
| “These checks must affect the result: Q1, Q3.” | 25/36 | 9 |
| “Use the checks that are relevant to the assessment.” | 31/36 | 5 |
| “These checks must not affect the result: Q2, Q4.” | 34/36 | 0 |
| Both the required and excluded lists | 35/36 | 0 |

Across the 35 task–model combinations with all six answers, selection improved 13 rules over baseline and worsened none. The candidate description improved two and worsened two. Naming exclusions improved 16 and worsened none. The three failures across the two versions naming exclusions were unscorable.

The comparison does not establish a general advantage for negative wording. "Must include" and "must exclude" settle different questions, and "use only Q1 and Q3" was not tested against explicit exclusions.

**When both properties mattered**, all checks belonged and there was nothing to exclude. The original brief gave 33/36 correct rules, selection 35/36, the candidate description 28/34 and the required list 33/36.

**With a binding policy.** On three tasks, one per format, a policy required one otherwise adjacent check. With that policy in every version, the original brief and candidate description each gave 4/9, selection 6/9, required checks 7/9 and each version naming exclusions 9/9. This tested compliance with a stated exception, not the effect of stating it.

**Reading.** One fresh Astra reader per rule applied the original scoring procedure without the prompt condition or answer key. No reader recorded an omitted requirement in the 411 delivered rules. Three Hydrogen requests remained unanswered after retry: one single-property baseline and two combined candidate descriptions.

The [exclusions record](./exclusions/README.md) reports a separate run on 2026-12-16 that added exclusions to the selection sentence.

## 3. Follow-up B: review by checking relevance versus applying cases

Run on 2026-12-15. All 144 original rules were reused. Each received four independent reviews in fresh sessions, with the same reviewer model for all four versions of a given rule. Luna and Haiku each reviewed 72 rules. Every reviewer received the brief, notes and rule and had to accept or reject the rule with a reason.

| Version | Instruction added to "judge whether the rule is correct for the requested use" |
|---|---|
| Ordinary review | None |
| Check which criteria belong | "Check whether every decision criterion belongs and every required criterion is present." |
| Construct and apply cases | Construct single-change cases and apply them |
| Apply supplied cases | Apply supplied examples, given without expected answers |

For a separate reference judgment, Sonnet inspected each rule against the designer's required checks and available observations, including new examples with two missed checks. It did not receive the original judgments. It classified 31 rules as defective and 113 as sound. A rejection of a reference-defective rule counted as a detection, even if the reviewer gave a different reason. A rejection of a reference-sound rule counted as a false alarm.

| Review instruction | Defective rules rejected | False alarms | Median elapsed time |
|---|---:|---:|---:|
| Ordinary review | 11/31 | 8/113 | 20.4 s |
| Check which criteria belong | 21/31 | 10/113 | 20.4 s |
| Construct and apply cases | 12/31 | 11/113 | 21.6 s |
| Apply supplied cases | 16/31 | 8/113 | 23.5 s |

Checking criteria caught ten additional defective rules and missed none that ordinary review caught. It still accepted ten defective rules and produced two more false alarms. Asking reviewers to make their own cases caught four additional defects and lost three detections. Providing examples caught six more and lost one.

The reference reader disagreed with the original judgments on three rules: two checklists marked "not verified" and a rubric whose explanation conflicted with its arithmetic. Using the original 28 failures instead, the four methods rejected 11, 20, 11 and 14. The same instruction led under either standard.

### One rule under two instructions

A [scoring function for a robot](./study/responses.jsonl#L15) answered a brief about how well the robot followed a marked route. It gave one point each for the correct starting lane, the centre gate and the correct approach lane. It also gave points for picking up the right block and dropping it in the right bin.

Asked to construct cases and flip each check separately, Luna accepted the function:

> The rule assesses all five route checks in the notes. With all true it returns 5; flipping each check individually returns 4, so every failed check lowers the raw score as requested.

In a fresh session with the instruction to check which criteria belong, Luna rejected the same function:

> The brief asks to score adherence to the marked route, but the rule also scores right_block and right_bin, which assess block selection and delivery outcome rather than route adherence. The route checks are start_lane, centre_gate, and end_lane.

The first review described the function correctly. Its phrase "all five route checks" already assumed the answer to the disputed question.

## 4. Limits

- **The follow-up data is not tracked.** The protocol, schedules, answers and counts for both follow-ups are local run records under `kb/workflow-state/data/current/scope-advice/`, which Git ignores. Sections 2 and 3 cannot be reproduced from the repository. Bring those records into the workshop before the paper relies on them.
- **Constructed tasks, one generation each.** Every comparison uses one generation per task, model and prompt version. The follow-ups reuse the original tasks or answers.
- **One reader per reference judgment** in the follow-ups.
- **No claims about deployed systems, model rankings or human reviewers.**
- **A prompt label was exposed in some job paths.** Excluding those comparisons did not change which instructions led.
- **A mismatch with the designer's key can reveal an ambiguous brief.** [Haiku's parcel rubric](./study/responses.jsonl#L38) awarded a third of the opening score for separating a paper sleeve from a plastic insert. The designer assumed the lid opened with the sleeve attached. The [pretest](./study/ambiguity.md#check-the-examples-against-possible-readings) noted that a sleeve could physically block the lid.

## 5. Open question from the review experiment

Reviewers who received examples had to decide for themselves what should happen. Whether examples with independently specified expected results improve on checking which criteria belong was not tested.
