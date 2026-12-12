# When background notes become requirements: a practical guide to prompting for decision rules

Short paper proposal for prompt writers and designers of agentic systems. [Study results and original answers](./study/README.md) · [Frozen protocol](./study/protocol.md) · [Workshop](./README.md)

A learner finishes a task without help in six minutes after one false start. How independent was the learner?

In a [pilot](./experiment/wording.md), we asked agents to design a scoring method for independence from [rough notes](./screen/e4.md) listing four checks.

```text
Q1   no hints used
Q2   finish within 5 minutes
Q3   no assistance from coach
Q4   first attempt error free
```

One model, [Opus](./experiment/wording.jsonl#L44), gave each check equal weight. Apply its rule to the learner above: Q1 and Q3 earn a point each, while the time and the false start cost two points. The resulting **2/4** lands in the category Opus labeled “0–2 = needs support.”

A human colleague handed four numbered checks without explanation might make the exact same assumption. For a system designer, that does not excuse the outcome—it locates the defect in the handoff. In an automated pipeline, an agent rarely pauses to ask whether all four items belong, and a rubric, checklist or scoring function written once for a handbook may govern every subsequent assessment without a second look.

Keeping mixed background notes from silently turning into requirements takes both **prevention in the brief** and **behavioral testing of the generated rule**:

- **In the brief,** explicitly authorize selection (“Use the checks that are relevant to the assessment”) instead of relying on soft hedges, and state foreseeable exclusions directly.
- **Before deployment,** test the generated rule by varying one fact at a time—checking **which facts must change the decision**, **which facts must leave it unchanged**, and **whether runtime inputs actually supply every fact the rule demands**.

Prompt sensitivities shift across models, and in our twelve-task study explicit selection alone still left extra criteria or unscorable tolerances in `7/36` single-property rules (plus one unscorable combined rule). Counterfactual rule testing is the durable safeguard: it remains useful even if future models handle mixed notes better by default.

## 1. How to prevent over-inclusion in the brief

1. **Authorize selection explicitly rather than hedging.** When attached notes mix candidate observations, add “Use the checks that are relevant to the assessment.” Calling notes “a starting point” failed completely in our pilots (`0/30`), whereas explicit selection lifted pass rates (`0/30 → 27/30` in the pilot; `17/36 → 29/36` across twelve tasks) without causing models to drop genuine requirements (`35/36` when all checks belonged). Keep mandatory checks and binding policy explicit. As an untested extension, if a retrieval step automatically pulls everything filed under a project or date, say so when that provenance is known—never invent provenance when it is not.
2. **State foreseeable exclusions directly.** A general selection sentence helps when a reusable prompt template cannot name exclusions up front, yet `7/36` single-property rules in our main study still kept an adjacent check. When a boundary is already known, name what stays out of the score—for example, “Report speed and first-attempt errors separately; neither should change the independence score.” Commonplace, a framework for agent-operated knowledge bases, uses a similar room-booking rule in its [instruction guidance](../../types/instruction.md#structure), stating directly that too few seats should not fail an availability check. (We did not test explicit negative boundaries in the twelve-task study.)

## 2. How to detect residual errors before deployment

Do not approve a generated rule just because it visibly omitted obvious noise from the notes. An agent often strips clearly off-topic items while keeping adjacent penalties from the same activity, and edited rules can also introduce tolerances that real inputs do not supply.

Instead, unit-test the generated rule on a small grid of synthetic cases before putting it into repeated use:

1. **Start with a baseline case that passes** the rule.
2. **Vary each required check one at a time** to confirm that failing it lowers the score or flips pass to fail (*sensitivity*).
3. **Vary each disputed background fact one at a time** to confirm that changing it leaves the decision alone (*invariance*).
4. **Flag any case you cannot score** from the observations available at runtime (*scorability*).

Here is that grid applied to the teacher’s two assessments, where no learner uses hints and only the learner in the last row makes a first-attempt error.

| Learner | Independence alone | Independence and completion within five minutes |
|---|---|---|
| Unaided, four minutes | Pass | Pass |
| Unaided, six minutes | Pass | Fail |
| Coach helped, four minutes | Fail | Fail |
| Unaided, four minutes, one false start | Pass | Pass |

First confirm that the learner in row one passes both assessments. Then change only the time from four to six minutes: if the independence verdict flips to fail, time leaked into independence; if the combined verdict stays at pass, the rule missed the deadline. Rows three and four check coaching and false starts the same way.

## 3. Why both recommendations matter: experimental evidence

Our pilots and twelve-task study show both what explicit selection achieves and why behavioral verification cannot be skipped.

### Visible omissions gave false confidence

In our [longer lists pilot](./experiment/mixed-notes.md) on a tangram puzzle, all 24 answers discarded all eight unrelated staff duties, yet **23 still penalized slow work or first-attempt errors**. Discarding off-topic noise showed only that the rule filtered by activity (puzzle solving), not by the requested property (independence). That gap varied across domains: on [two other tasks](./experiment/selection-across-tasks.md), answers given the same staff duties selected the intended checks in four of eight cases for handwriting legibility and eight of eight for artistic originality. Visible filtering therefore cannot substitute for testing which facts move the score.

### Soft hedges failed where explicit selection worked

The [learner pilot](./experiment/clarification.md) tested this baseline request across ten models (three runs each).

> Using the rough notes, design a scoring method for evaluating how independently a learner completes a task. Keep the original terminology. Give the complete rule, including how to handle a miss. Max 110 words.

Baseline answers gave **0/30** passes, and “Using the rough notes as a starting point” also gave **0/30**. Inserting “Use the checks that are relevant to the assessment” after the first sentence gave **27/30**, matching a task-specific restriction (“In this test, we evaluate only independence,” **28/30**) without having to restate the target property.

In a [separate pilot](./experiment/broader.md) with no filtering instruction, stating that the notes came from “a broader discussion” of learner performance gave **21/33** passes versus **0/33** with no added sentence. After seeing the first six answers with “broader”, we added a version without that word; “a discussion” alone gave **0/33**. Because reusable templates often lack verified provenance for each set of notes, only the explicit selection sentence went forward as the tested edit.

### Explicit selection preserved requirements, while case testing caught residual errors

The [early screen](./screen/README.md) had deliberately selected failures, so for the main study we wrote twelve new sets of notes and froze the intended decisions before generation. Each set covered two properties with two or three checks apiece, varying counts so that picking half the list could not always work. Each set supported a narrow request for one property (such as studio availability) and a combined request adding the second property (such as seating).

Unlike the learner pilot, every brief already stated that the notes came from a discussion of a wider activity (without “broader”) and required every check “in your rule” to affect the outcome. Both [pretest readers](./study/ambiguity.md) cited “in your rule” as already permitting selection on narrow requests. For combined requests, our answer key required every check; omitting even one failed the rule.

Three models—Luna (`gpt-6-luna`), Haiku (`claude-haiku-5-5`) and Hydrogen (`gemini-4-hydrogen-medium`)—each answered both requests with and without the selection sentence, yielding **144 rules in 72 pairs** split equally among rubrics, checklists and Python scoring functions. Two reader models (`gpt-6.2-astra` and `claude-sonnet-5-5`) independently applied each rule to held-out examples blind to condition and answer key, with eleven reader disagreements adjudicated blind before scoring. Checklists had to match every intended verdict; rubrics and functions had to stay constant on invariant comparisons and drop on required failures. Any wrong comparison or unscorable case failed the rule.

| Request | Original | With the sentence | Improved | Worsened | Unchanged |
|---|---:|---:|---:|---:|---:|
| One property | 17/36 | 29/36 | 12 | 0 | 24 |
| Both properties | 35/36 | 35/36 | 1 | 1 | 34 |

Single-property pass rates varied sharply across models—Haiku rose from 3/12 to 9/12, Luna from 4/12 to 8/12 and Hydrogen from 10/12 to 12/12—and across formats, where checklists rose from 3/12 to 9/12, rubrics from 6/12 to 10/12 and Python functions from 8/12 to 10/12. Gains spanned eight of twelve tasks: eleven came from dropping extra criteria, and the twelfth made a booklet checklist scorable from the supplied facts. [Results by task and model](./study/README.md#what-changed-across-the-twelve-tasks) detail every pair.

Counterfactual case testing exposed two failure modes that prompt editing did not eliminate:

- **Unscorable tolerances (zero omitted requirements, four unscorable rules).** Readers found every required check in all 144 rules, yet two original booklet checklists and two edited duet rubrics failed because they demanded facts absent from the examples—such as a timing tolerance in seconds when examples gave offsets in beats without a tempo. One edited duet failure occurred on a single-property request; the table shows zero losses there only because Haiku’s original rubric had already failed for counting stage positions.
- **Residual over-inclusion and specification ambiguity (seven single-property rules).** All seven remaining narrow failures still included an extra check. For instance, [Haiku’s parcel rubric](./study/responses.jsonl#L38) discarded material codes and recycling bin labels—another case of misleading visible filtering—yet still awarded a third of the opening score for separating a paper sleeve from a plastic insert. The designer assumed the lid opened with the sleeve attached, whereas the [pretest](./study/ambiguity.md#check-the-examples-against-possible-readings) noted that a sleeve could physically block the lid. Counterfactual testing thus catches ambiguous notes as well as model over-inclusion.

## 4. Possible explanations and limitations

Our leading hypothesis for default over-inclusion is a **presumption of relevance**: an agent treats each supplied observation as included for a reason, echoing philosopher Paul Grice’s [maxim of relation](https://plato.stanford.edu/entries/pragmatics/) and work on pragmatic overinterpretation in factual inference ([PaCE](https://aclanthology.org/2026.findings-acl.959/)). Related criteria could also enter without pragmatic inference through [semantic leakage](https://aclanthology.org/2025.naacl-long.35/) or [irrelevant-context sensitivity](https://proceedings.mlr.press/v202/shi23a.html); a future comparison of human-selected notes against date-based tool retrieval across semantic distances could test whether presumed intentionality amplifies inclusion. Because our twelve-task study held provenance fixed and varied an explicit selection sentence, it cannot separate pragmatic inference from simple compliance with an instruction to filter a list—and the [“broader discussion” pilot](./experiment/broader.md) (`0/33` vs `21/33` with no filtering instruction) tested only one task.

With one generation per condition, request, task and model, these runs do not establish a mechanism, a prevalence rate, a difference from human rule writers or a guaranteed gain for a given model. What they do show is that soft hedges and eyeball review of omissions leave avoidable defects in reusable rules—and that pairing explicit selection with one-fact-at-a-time invariance, sensitivity and scorability checks catches them before deployment.
