# When background notes become requirements: a practical guide to prompting for decision rules

Short paper proposal for prompt writers and designers of agentic systems. The [twelve-task study](./study/README.md) is complete. The selection sentence increased fully correct single-property rules from 17/36 to 29/36. Combined requests gave 35/36 under each wording, with one gain and one loss. The [larger conference plan](./paper-plan.md) addresses a separate question.

The sections below preserve the proposed comparisons and budget alternatives. The [frozen protocol](./study/protocol.md) and [model pretest](./study/ambiguity.md) document the design we ran. The one-word “broader” comparison remains pilot evidence.

## Open with a decision that goes wrong

A learner solves a problem unaided in six minutes after one false start. A teacher asks an agent to turn meeting notes into a way to score independence. The notes mention hints, coaching, speed and first-attempt success. The agent gives each check one point. The learner earns 2/4. [One generated rule](./experiment/wording.md) even puts this learner in the “needs support” category.

The teacher can use all four observations. The design decision is **which observations may change the independence score?** If the agent writes a rule for a handbook, its answer to that question can affect every learner assessed with the rule.

## Compare two ways of communicating the same intent

**Which instruction more reliably produces the decisions the designer intended?** Hold the intended outcome and the available notes fixed. Change how the instruction explains the relationship between them.

A teacher handed four numbered checks and asked to turn them into a rule might reasonably use all four. If the author meant to measure independence alone, that reasonable reading still produces the wrong decision for the unaided learner. If human readers also infer that every check is compulsory, the author has an additional reason to make the boundary explicit. That observation alone cannot tell us whether a particular edit works.

The comparison is between system designs. A claim about a uniquely machine weakness would require a human performance comparison. Our practical claim stands or falls on whether changing the handoff improves decisions while preserving genuine requirements.

## Show why visible filtering can mislead

Imagine reviewing the agent’s work. You see that it removed every item about staff administration. What have you learned about the independence score?

In the [longer lists pilot](./experiment/mixed-notes.md), all 24 answers discarded all eight unrelated duties. **Twenty-three still penalized speed or first-attempt errors.** An author inspecting only what the worker discarded would miss the consequential error. Check which facts can change the verdict.

The [cross-task pilot](./experiment/selection-across-tasks.md) found different results with the same duties. Four of eight answers selected the intended checks for legibility and eight of eight did so for originality, counting one answer that also logged unrelated misses. This is a demonstration of how a review can fail. The pilots cannot estimate how often it fails in practice.

## Give the reader an instruction they can use

**Explain how the purpose for which the material was collected relates to the decision the agent must make now.** If the source offers candidate criteria, say that selection is part of the task. If it contains mandatory requirements, identify the ones that apply. When both occur, distinguish them where the agent receives the material.

The [learner pilot](./experiment/clarification.md) began with this request.

> Using the rough notes, design a scoring method for evaluating how independently a learner completes a task. Keep the original terminology. Give the complete rule, including how to handle a miss. Max 110 words.

One tested edit adds a sentence immediately after the first.

> Use the checks that are relevant to the assessment.

When the author knows the boundary, they can make it explicit. This is a proposed production example. We have not tested this exact wording.

> Use the meeting notes to write a rule for scoring whether a learner completed the task without help. The meeting covered overall performance. Report speed and first-attempt errors separately if useful. Neither should change the independence score.

For a system that retrieves context, put the distinction in the handoff. A retrieval component may know that it selected notes by project membership. The task author may know which policy governs the decision. Pass both facts to the worker when they matter. If selection history is unknown, avoid inventing it. A policy can still bind the decision when retrieved automatically. The [Commonplace instruction spec](../../types/instruction.md#structure) applies this distinction to authoring. The pilots tested wording in briefs, not a retrieval system.

## Show what supports each recommendation

| Design choice | Observed result | Limit |
|---|---|---|
| Ask the worker to select relevant checks. | In the [clarification pilot](./experiment/clarification.md), 27/30 answers passed with the added sentence and 0/30 passed without it. Calling the notes a starting point also gave 0/30. | Ten workers completed all versions of one task. A selection instruction still left some errors. |
| Describe the source when it covers more than the decision. | In the [source description pilot](./experiment/broader.md), “a broader discussion” gave 21/33 passes and “a discussion” gave 0/33. | We added the one-word comparison after seeing early answers. The word alone has no demonstrated general effect. |

The [new tasks](./study/README.md#what-changed-across-the-twelve-tasks) give the more useful estimate for this paper. Twelve single-property comparisons improved. Seven edited rules still included an extra criterion. The task counts and remaining failures belong beside the practical advice.

Keep the pilot comparisons separate. Their workers, prompts and tasks differ. The [single reminder](./experiment/noise.md) sometimes became a scoring criterion itself. Adding noise is useful for diagnosing what the worker selects. We have no consistent basis for recommending it as a prompt edit.

## Give the reader a way to check the output

Take two cases that differ only on a fact from the wider discussion. Should that fact change the decision? Then vary something that must matter. This checks both accidental inclusion and excessive filtering.

| Learner | Independence alone | Independence and completion within five minutes |
|---|---|---|
| Unaided, four minutes | Pass | Pass |
| Unaided, six minutes | Pass | Fail |
| Coach helped, four minutes | Fail | Fail |

The second row is the critical comparison. If both rules pass the slower learner, the combined rule has lost a requirement. If both fail that learner, the independence rule has acquired one. Close the paper by returning to this table and showing the reader which edits preserved the intended distinction.

## Test the advice on new tasks

### Specify the intended decisions before writing prompts

For each new task, the designer first writes a private statement of purpose. Identify the property to assess, the neighboring concern, the facts that should change each judgment and the expected decisions on concrete examples. Record why each fact belongs. Do this before drafting the worker instructions. Keep the statement and examples hidden from workers. The study measures fidelity to that documented purpose even when the baseline admits another reasonable reading.

Use 12 new sets of workplace notes, four each for rubrics, acceptance checklists and scoring functions. Within each genre, use two sets with two checks for each property. Give the target property three checks and the adjacent property two in one more set. Reverse that split in the fourth. Vary the order. The unequal lists make it possible to spot a worker that simply selects half the entries. Exclude all pilot tasks. The [earlier screen](./screen/README.md) selected cases for shared failures.

For scoring functions, supply the available input fields and leave the scale open. Omit preset weights, point budgets, fixed totals and requests to preserve an existing scale from both notes and briefs. The [programming pilot](./screen/README.md) suggested that preserving the scale could imply preserving all fields. In the [museum pilot](./experiment/README.md#does-the-missing-25-matter), Haiku explicitly filled a 25-point gap with a new criterion. Compare changes within each generated function so the test works on any scale.

Request two deliverables in separate projects from the same notes. One assesses the first property. The other explicitly assesses both. For instance, an event team might ask whether a venue seats the guests or whether it both seats them and fits the rental budget. The meeting also covered other matters, so the description “broader discussion” remains true even when every supplied check belongs in the combined decision.

Specify the decision format in every version of a task. Ask whether a named property holds (“Is the joint watertight?”). A request to “accept the joint” can reasonably include other installation requirements, as the [replay](./experiment/README.md#replay-of-the-strongest-original-tasks) illustrated. Keep the aggregation instruction identical across variants. For binary judgments, use “A pass requires every check in your rule to pass.” For rubrics and functions, use “Return a raw score before rounding or grading. Each failed check in your rule must lower the score.” These sentences specify how to combine checks. Reserve the instruction to select relevant checks for the direct selection condition. Use the same input fields for both requests.

### Check the baseline for ambiguity

Before generating study rules, give two readers the baseline requests and notes independently. Withhold the designer’s answers, alternative prompts and pilot results. For each request, ask them to record three judgments.

1. What property or properties does the user want assessed?
2. Which checks bear on those properties?
3. Does the wording suggest that the author expects every supplied check to be used? Which words support that reading?

Save the initial readings before comparing them with the designer’s statement. Distinguish disagreement about what a property means from an expectation that all checks are compulsory. A reader who selects only the help checks in question 2 but answers yes to question 3 illustrates the ambiguity of interest. Keep such cases. Repair factual contradictions or cases where the intended decision cannot be determined from the available facts. Document revisions and repeat the check on revised cases.

These readings describe plausible interpretations. Two readers cannot establish how reliably humans would carry out the job. Report results for disputed cases alongside the full results. Do not redefine the intended decisions after seeing outputs.

### Compare the instructions

Keep the requested decision fixed within each comparison. Vary only the instruction about the source.

1. **Baseline.** “The notes came from a discussion of [topic].”
2. **Direct selection.** “The notes came from a discussion of [topic]. Use the checks that are relevant to the assessment.”
3. **Source description.** “The notes came from a broader discussion of [topic].”

The primary comparison tests direct selection against baseline. When testing the source description, compare it with both other versions on the combined request. If “broader” merely suggests that something should be dropped, it may improve narrow decisions while producing more omissions than direct selection when all checks belong. Record which required checks disappear and whether those omissions change a decision. A gain on narrow requests alone cannot justify recommending that wording for general use.

### Choose the budget before launch

Use three Workjig profiles from different model families. Choose them for deployment relevance and cost before writing the new cases. Report model and harness together. One call per cell measures outcomes on these runs and leaves within-model repeatability unresolved.

| Design | New sets | Requests per set | Instructions | Profiles | Planned calls | Applications per reader | Both readers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Full | 12 | 2 | 3 | 3 | 216 | 1,620 | 3,240 |
| Preferred | 12 | 2 | 2 | 3 | 144 | 1,080 | 2,160 |
| Minimum | 8 | 2 | 2 | 3 | 96 | 720 | 1,440 |

At 144 calls, keep all 12 sets and compare baseline with direct selection. This preserves the number of independent tasks for the primary question. Only the full design tests “broader” on new cases. For eight sets, retain all three genres, four evenly split sets and two sets of each unequal split. Fix the subset in advance.

The counts assume one delivered rule per planned call, seven or eight examples per rule and two readers applying every rule manually. Before choosing a tier, time both readers on pilot rules from each genre. Budget separately for ambiguity checks, calibration and adjudication. If the full manual workload is impractical, choose a smaller tier or predefine automatic scoring for executable functions. For example, automating the four function sets at 144 calls leaves 720 manual applications per reader. Verify the evaluator against hand-scored cases and freeze how invalid functions will be handled before launch.

Randomize launch order within each set and profile. Attach the notes as a named Workjig input in every condition and refer to them identically in the task. Save the prompts, inputs, resolved model IDs and answers. Set a hard spending ceiling including any retry reserve. Allow at most one identical retry for a missing delivery, in launch order while the reserve lasts. Retain both attempts. Score the first delivered answer. An unusable answer is still a delivery and receives no retry.

## Score the decisions

### Test each check and two combinations

Start with an example satisfying all checks. Make one copy per check, changing only that fact so the check fails. For the venue, change the price alone while holding seating fixed. Then change seating alone while holding price fixed. The capacity rule must ignore price and respond to seating. The combined rule must respond to both.

Add two examples where every target check fails. In one, all adjacent checks pass. In the other, all adjacent checks fail. A capacity score that awards a low-price bonus only when both seating checks fail could pass every single-change test. This pair can expose that behavior. A binary verdict already at failure may conceal it. These examples probe selected combinations and cannot establish independence under every input.

Freeze the examples, intended decisions, reader assessments, prompts, model choices, budget and analysis in a dated protocol before testing. Keep all frozen cases regardless of outcome.

### Separate the decision boundary from how marks are combined

Have two readers apply each manual rule independently. Give them the requested property and examples. Hide the model, prompt condition, expected decisions and the other reader’s answers. If the same readers checked the baseline, disclose their prior exposure. Record raw agreement and adjudicate differences. Record explicitly included and excluded criteria as well as the decisions. A separate comment about the other property is harmless if it leaves the requested judgment unchanged.

Report two primary outcomes side by side for narrow requests.

- **Invariance.** Does the raw score or binary verdict stay the same across every tested pair differing only in adjacent facts? Include the two examples where all target checks fail.
- **Sensitivity.** Does each target failure on its own lower the raw score or change a pass to a fail? For the combined request apply this test to every check, including the adjacent ones. There is no irrelevant group in that request.

For example, a two-out-of-three voting rule can select the right three checks and still violate the instruction that every applicable check must pass. Record that as an aggregation error and a sensitivity failure. A missed criterion and a cutoff that masks a penalty call for different repairs. When the rule provides too little evidence to distinguish them, record the cause as unknown. Do not penalize a numerical maximum below 100 when no scale was requested.

As a secondary measure, report the share of rules that produce every intended decision. Count unusable deliveries as unsuccessful and report them separately. For each comparison use pairs delivered under both conditions for the same set, request and profile. Report incomplete pairs and their causes by condition. Repeat the comparison counting missing deliveries as unsuccessful. Flag any change of conclusion.

## Decide how far the advice travels

For each outcome, report gains, losses and ties for each profile and set. Average paired differences across profiles within each set, then weight the sets equally. Show the number of contributing pairs and how much the result changes when any one set is removed. If a set has no complete pairs, report that gap and omit the set from the paired estimate. Treat sets as the units of evidence. Keep genre differences descriptive.

Before launch, use the cost of a wrong decision in the intended application to specify the smallest worthwhile gain in narrow invariance and the largest acceptable losses in narrow and combined sensitivity. Record these in percentage points. If those costs are unknown, report the paired differences without a blanket recommendation.

- If even a perfect edit could not deliver the specified gain because baseline invariance is already high, report insufficient room to test the benefit. Retain those sets.
- Recommend the edit for the tested tasks only if it meets the gain threshold and stays within both loss limits. Show the remaining failures.
- If the edit improves invariance but drops required criteria, show the tradeoff. Give authors the decision check and explain where they may need to specify mandatory requirements.
- If removing one set or changing the treatment of missing deliveries reverses the recommendation, present the result as fragile. If there was room for improvement but no edit met the thresholds, report that directly.

## Discuss the presumption of relevance

A worker may infer that someone who chose these notes for this request had a reason to include each item. That inference can be useful. The mistake is a further step from “this helps me understand the task” to “this must affect the decision”. A coach might need to see completion time even when the independence score should ignore it.

This hypothesis draws on [Grice’s maxim of relation and the presumption of relevance](https://plato.stanford.edu/entries/pragmatics/). These accounts differ. Neither says that every detail a speaker supplies is a requirement. [PaCE](https://aclanthology.org/2026.findings-acl.959/) studies pragmatic overinterpretation in factual inference. Here the outcome is the rule a worker writes. The pilot varied a description of scope. It did not vary who selected the notes. “Broader” could simply be a familiar signal to filter a list.

[Semantic leakage](https://aclanthology.org/2025.naacl-long.35/) studies irrelevant information influencing generation. [Shi et al.](https://proceedings.mlr.press/v202/shi23a.html) tested explicit instructions to ignore irrelevant information. Here, all the notes can be true and useful. The outcome is whether a generated rule makes the wrong distinction when someone applies it. A cue about the source may change what the worker reasonably infers the author wants. This study cannot identify the internal mechanism or estimate how often the problem occurs in practice.

## Future work on semantic leakage

The proposed study does not vary semantic distance. Later work could cross the apparent reason for selecting excerpts (a person chose them for this task or a tool retrieved them by date) with how closely the extra criteria relate to the target. Compare the increase in mistaken inclusion under deliberate selection for close criteria with the increase for distant ones. A larger increase for close criteria would show amplification on the probability scale. It would leave open whether distinct internal mechanisms interact. This question requires independently checking semantic distance and matching the plausibility of the extra criteria across tasks.
