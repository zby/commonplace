# When background notes become requirements: a practical guide to prompting for decision rules

Short paper for prompt writers and designers of agentic systems. [Original study and answers](./study/README.md) · [Original protocol](./study/protocol.md) · [Workshop](./README.md)

A learner finishes a task unaided, taking six minutes after one false start. Should a score for **independence** flag that learner as needing support?

In a [pilot](./experiment/wording.md), we asked agents to design a scoring method for learner independence from these [rough notes](./screen/e4.md):

```text
Q1   no hints used
Q2   finish within 5 minutes
Q3   no assistance from coach
Q4   first attempt error free
```

Every baseline answer counted all four checks. [Opus](./experiment/wording.jsonl#L44), for example, weighted them equally and labeled scores of 0–2 out of 4 as “needs support.” Our learner scores **2/4**. Speed and first-attempt accuracy now influence a decision we intended to depend only on hints and coaching.

The same mistake can survive review. A reviewer can verify that the score falls when the learner takes six minutes without asking whether it **should** fall.

**Ask which checks belong, both when writing a rule and when reviewing it.** In a twelve-task study, asking agents to select relevant checks raised the number of correct single-property rules from 17/36 to 29/36. In a follow-up, naming the exclusions kept extra criteria out of all 36 such rules. In a separate review experiment, asking which criteria belonged led reviewers to reject 21 of 31 rules classified as defective, compared with 12 when asked to construct and apply test cases.

## 1. Tell the rule writer what belongs

When the notes mix checks for different purposes, choose the instruction according to what you know.

**If you know the boundary, name what must stay out.** For the learner, “Q1 and Q3 must affect the result” leaves open whether Q2 and Q4 may also count. To settle that question, add “Q2 and Q4 must not affect the result.” In ordinary prose: “Report speed and first-attempt errors separately; neither should change the independence score.” The experiment tested the numbered instructions. The prose version illustrates the same distinction, as does the [room-booking example](../../types/instruction.md#structure) in Commonplace’s instruction guidance: too few seats should not fail an availability check.

**If the agent must infer the boundary, ask it to select:**

> Use the checks that are relevant to the assessment.

This sentence supplies no answer key. It works in a reusable template where the checks vary from request to request. Simply describing the notes as “candidate checks” did little in our comparison. If a binding policy requires an otherwise unrelated check, state that exception rather than expecting the agent to infer it.

## 2. Ask the reviewer which criteria belong

Give the reviewer the original request, notes and generated rule. Alongside the request to judge whether the rule is correct for use, add:

> Check whether every decision criterion belongs and every required criterion is present.

Consider a [scoring function for a robot](./study/responses.jsonl#L15). The brief asked how well the robot followed a marked route. The function gave one point each for using the correct starting lane, passing through the centre gate and using the correct approach lane. It also awarded points for picking up the right block and dropping it in the right bin.

Asked to construct cases and flip each check separately, Luna **accepted** the function:

> The rule assesses all five route checks in the notes. With all true it returns 5; flipping each check individually returns 4, so every failed check lowers the raw score as requested.

In a fresh session with the explicit review instruction above, Luna **rejected** the same function:

> The brief asks to score adherence to the marked route, but the rule also scores right_block and right_bin, which assess block selection and delivery outcome rather than route adherence. The route checks are start_lane, centre_gate, and end_lane.

The first review correctly described the function. Its opening phrase, “all five route checks,” already assumed the answer to the disputed question.

### What a case test can establish

If you know the intended decisions, you can compare the rule with expectations set independently of it. For example, suppose a pass requires both independence checks. A second assessment also requires completion within five minutes. Write down the expected outcomes before applying either rule:

| Learner | Independence alone | Independence and completion within five minutes |
|---|---|---|
| Unaided, four minutes, error-free | Pass | Pass |
| Used a hint, no coaching, four minutes, error-free | Fail | Fail |
| No hints, coach helped, four minutes, error-free | Fail | Fail |
| Unaided, six minutes, error-free | Pass | Fail |
| Unaided, four minutes, one false start | Pass | Pass |
| Unaided, six minutes, one false start | Pass | Fail |

The first five rows vary one fact at a time from a clear pass. The last row revisits the opening learner. For the independence score, neither a delay nor a false start should cost a point. For the timed assessment, the delay should matter. If the rule demands facts you cannot observe, flag the case as unscorable.

In the original study, the all-met case and single changes exposed all 28 failures under our answer key. The additional combinations exposed no further failures. That retrospective check tells us which examples sufficed **given the key**. We did not test the effect of giving reviewers expected answers. Even the reviewers who received examples had to decide for themselves what should happen.

## 3. Evidence from rule writing

### Why we tested the selection sentence

The [learner pilot](./experiment/clarification.md) tested this request across ten models with three completed runs each:

> Using the rough notes, design a scoring method for evaluating how independently a learner completes a task. Keep the original terminology. Give the complete rule, including how to handle a miss. Max 110 words.

The baseline and “Using the rough notes as a starting point” each gave **0/30** passes. Adding the selection sentence after the first sentence gave **27/30**. A task-specific restriction (“In this test, we evaluate only independence”) gave **28/30**. In a [separate pilot](./experiment/broader.md), describing a “broader discussion” of learner performance gave 21/33 passes versus 0/33 without that sentence. A version without “broader,” added after seeing six answers, gave 0/33. We took the selection sentence forward because it requires no knowledge of where the notes came from.

Visible filtering could also mislead. In a [tangram pilot](./experiment/mixed-notes.md), all 24 answers discarded eight unrelated staff duties, yet **23 still penalized slow work or first-attempt errors**. With the same duties on [two other tasks](./experiment/selection-across-tasks.md), answers selected only the intended checks in 4/8 cases for handwriting legibility and 8/8 for artistic originality.

### Original study: the same notes, two different requests

Because the [early screen](./screen/README.md) deliberately selected failures, we wrote twelve new sets of notes and [froze the intended decisions](./study/protocol.md) before generation. Each set covered two properties with two or three checks apiece. One request asked for the first property alone; another asked for both. For example, a studio free at both rehearsal times but one stool short should pass availability alone and fail availability plus seating.

Luna, Haiku and Hydrogen each answered both requests with and without the selection sentence. This produced 144 rules in 72 pairs, split equally among checklists, rubrics and Python functions. Both [pretest readers](./study/ambiguity.md) had already interpreted the baseline wording “in your rule” as permitting selection on single-property requests.

Two readers, Astra and Sonnet, independently applied each rule to held-out examples, blind to wording condition and answer key. We adjudicated eleven disagreements before scoring. Checklists had to match every intended verdict. Scores had to drop for individual required misses and stay constant when irrelevant facts changed. Any wrong comparison or unscorable case disqualified the rule. Readers inspected generated code without executing it.

| Request | Original | With selection | Improved | Worsened | Unchanged |
|---|---:|---:|---:|---:|---:|
| One property | 17/36 | 29/36 | 12 | 0 | 24 |
| Both properties | 35/36 | 35/36 | 1 | 1 | 34 |

[Gains spanned eight tasks](./study/README.md#what-changed-across-the-twelve-tasks). Eleven came from dropping extra criteria. The twelfth made a booklet checklist scorable from the supplied observations. All seven remaining single-property failures still included an extra check. One also required unavailable timing information: examples gave offsets in beats, but the rule used seconds without a tempo.

### Follow-up A: naming requirements versus naming exclusions

We reused the twelve tasks and three generator profiles in fresh sessions. Each single-property request had six versions. The table shows the wording for an illustrative four-check set and counts correct rules among deliveries. The last column counts rules that used at least one extra criterion, whether or not they also failed for another reason.

| Addition to the original brief | Correct | Used extra criteria |
|---|---:|---:|
| None | 17/35 | 18 |
| “The notes list candidate checks.” | 18/36 | 17 |
| “These checks must affect the result: Q1, Q3.” | 25/36 | 9 |
| “Use the checks that are relevant to the assessment.” | 31/36 | 5 |
| “These checks must not affect the result: Q2, Q4.” | 34/36 | 0 |
| Both the required and excluded lists | 35/36 | 0 |

Across the 35 task–model combinations with all six answers, selection improved 13 rules over baseline and worsened none. The candidate description improved two and worsened two. Naming exclusions improved 16 and worsened none. The three failures across the two versions naming exclusions were unscorable. The comparison does not establish a general advantage for negative wording: “must include” and “must exclude” settle different questions. We did not test “use **only** Q1 and Q3” against explicit exclusions.

When both properties mattered, all checks belonged. The original brief gave 33/36 correct rules, selection 35/36, the candidate description 28/34 and the required list 33/36. There was nothing to exclude. On three tasks, one per format, we also added a binding policy requiring one otherwise adjacent check. With that policy in every version, the original brief and candidate description each gave 4/9, selection 6/9, required checks 7/9 and each version naming exclusions 9/9. This small comparison tested compliance with a stated exception, not the effect of stating it.

One fresh Astra reader per rule applied the original scoring procedure without the prompt condition or answer key. No reader recorded an omitted requirement in the 411 delivered rules. Three Hydrogen requests remained unanswered after retry: one single-property baseline and two combined candidate descriptions.

## 4. Evidence from review

### Follow-up B: checking relevance versus applying cases

We reused all 144 **original** rules. Each received four independent reviews in fresh sessions, with the same reviewer model for all four versions of a given rule. Luna and Haiku each reviewed 72 rules. Every reviewer received the brief, notes and rule and had to accept or reject it with a reason. The ordinary review asked whether the rule was correct for the requested use. The other versions added one instruction: check which criteria belong, construct and apply single-change cases, or apply supplied examples without expected answers.

For a separate reference judgment, Sonnet inspected each rule against the designer’s required checks and available observations, including new examples with two missed checks. It did not receive the original judgments. It classified 31 rules as defective and 113 as sound. We counted a rejection of a reference-defective rule as a detection, even if the reviewer gave a different reason. A rejection of a reference-sound rule counted as a false alarm.

| Review instruction | Defective rules rejected | False alarms | Median elapsed time |
|---|---:|---:|---:|
| Ordinary review | 11/31 | 8/113 | 20.4 s |
| Check which criteria belong | 21/31 | 10/113 | 20.4 s |
| Construct and apply cases | 12/31 | 11/113 | 21.6 s |
| Apply supplied cases | 16/31 | 8/113 | 23.5 s |

Explicitly checking criteria caught ten additional defective rules and missed none that ordinary review caught. It still accepted ten defective rules and produced two more false alarms overall. Asking reviewers to make their own cases caught four additional defects but lost three detections. Providing examples caught six more and lost one.

The reference reader disagreed with the original judgments on three rules: two checklists marked “not verified” and a rubric whose explanation conflicted with its arithmetic. Using the original 28 failures instead, the four methods rejected **11, 20, 11 and 14** respectively. The same instruction led under either standard.

## 5. Limits and open questions

These are comparisons on constructed tasks, with one generation per task, model and prompt version. The follow-ups reuse the original tasks or answers. They do not measure prevalence in deployed systems, establish model rankings or compare agents with human reviewers. The follow-ups used one reader per reference judgment. Excluding comparisons where initial job paths exposed a prompt label did not change which instructions led. The follow-up protocol, schedules, answers and counts are local run records under `kb/workflow-state/data/current/scope-advice/` (15 December 2026), separate from the linked original study.

A mismatch with the designer’s key can also reveal an ambiguous brief. [Haiku’s parcel rubric](./study/responses.jsonl#L38) awarded a third of the opening score for separating a paper sleeve from a plastic insert. The designer assumed the lid opened with the sleeve attached. The [pretest](./study/ambiguity.md#check-the-examples-against-possible-readings) noted that a sleeve could physically block the lid. In such a case, clarify the arrangement before blaming the rule writer.

Why does a selection instruction help? An agent may infer that every supplied check was intentionally chosen, consistent with Grice’s [maxim of relation](https://plato.stanford.edu/entries/pragmatics/) and work on pragmatic overinterpretation ([PaCE](https://aclanthology.org/2026.findings-acl.959/)). Nearby text might also influence answers without that inference ([semantic leakage](https://aclanthology.org/2025.naacl-long.35/); [irrelevant context](https://proceedings.mlr.press/v202/shi23a.html)). Our comparisons do not distinguish these explanations. Whether standing project priorities similarly [change the question](./README.md#the-mistake) in real repositories remains [future work](./paper-plan.md).

For the next review experiment, the practical question is whether adding cases **with independently specified expected results** improves on explicit review of the criteria. For now, ask the reviewer which facts should change the decision. A correct account of which facts *do* change it can still endorse the wrong rule.
