# When background notes become requirements: a practical guide to prompting for decision rules

Short paper proposal for prompt writers and designers of agentic systems. The pilots are complete. The proposed study on new tasks has not run. The [larger conference plan](./paper-plan.md) addresses a separate question.

## Open with a decision that goes wrong

A learner solves a problem unaided in six minutes after one false start. A teacher asks an agent to turn meeting notes into a way to score independence. The notes mention hints, coaching, speed and first-attempt success. The agent gives each check one point. The learner earns 2/4. [One generated rule](./experiment/wording.md) even puts this learner in the “needs support” category.

The teacher can use all four observations. The design decision is **which observations may change the independence score?** If the agent writes a rule for a handbook, its answer to that question can affect every learner assessed with the rule.

The paper asks what an author should say when handing an agent material collected for a wider purpose. Judge the advice by the decisions people would make using the resulting rule.

## Give the reader an instruction they can use

**Name the decision and tell the agent how to use the source.** If the source offers candidate criteria, say that selection is part of the task. If it contains mandatory requirements, identify the ones that apply. When both occur, distinguish them where the agent receives the material.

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
| Check the resulting decision even if the worker has visibly filtered the notes. | In the [longer lists pilot](./experiment/mixed-notes.md), all 24 answers removed eight staff duties. Only one also scored independence correctly. | The [cross-task pilot](./experiment/selection-across-tasks.md) gave 4/8 passes for legibility and 8/8 for originality with those duties. |

Keep the pilot comparisons separate. Their workers, prompts and tasks differ. The [single reminder](./experiment/noise.md) sometimes became a scoring criterion itself. Adding noise is useful for diagnosing what the worker selects. We have no consistent basis for recommending it as a prompt edit.

## Give the reader a way to check the output

Take two cases that differ only on a fact from the wider discussion. Should that fact change the decision? Then vary something that must matter. This checks both accidental inclusion and excessive filtering.

| Learner | Independence alone | Independence and completion within five minutes |
|---|---|---|
| Unaided, four minutes | Pass | Pass |
| Unaided, six minutes | Pass | Fail |
| Coach helped, four minutes | Fail | Fail |

The second row is the critical comparison. If a prompt change makes both columns identical, it has lost a real requirement. Close the paper by returning to this table and showing the reader which edits preserved the intended distinction.

## Test the advice on new tasks

Freeze 12 new sets of ordinary workplace notes before generating answers. Use four rubrics, four acceptance checklists and four scoring functions. Vary wording, domain and check order. Give each set two criteria for one property and two for another. Use a meeting topic wider than both properties so every description of the source stays true. Exclude all pilot tasks. The [earlier screen](./screen/README.md) selected cases for shared failures.

For every set, request two deliverables in separate projects. One assesses the first property. The other explicitly assesses both. Keep the four notes identical. For instance, an event team might ask whether a venue seats the guests or whether it both seats them and fits the rental budget. A venue with enough seats can still cost too much.

Keep the requested decision fixed within each comparison. Vary only the instruction about the source.

1. **Baseline.** “The notes came from a discussion of [topic].”
2. **Direct selection.** “The notes came from a discussion of [topic]. Use the checks that are relevant to the assessment.”
3. **Source description.** “The notes came from a broader discussion of [topic].”

The primary comparison tests the direct edit against baseline. The optional third condition tests whether describing scope alone helps. Neither edit tells the worker which specific checks to select. A combined edit would need its own test.

Use two Workjig profiles from different model families, fixed in advance. Report the model and harness together. One call per cell gives 12 sets × 2 requests × 2 instructions × 2 profiles = **96 calls**. Adding the source description brings the total to **144 calls**. Choose the budget before starting. Randomize order within each case and profile. Save prompts, inputs, resolved model IDs and answers. Report missing answers separately. Set a retry limit and spending ceiling before launch.

## Score the decisions

Before seeing outputs, have a second reader check what each request means and whether the examples below discriminate between the two properties. Revise unclear tasks now. Freeze the cases, correct decisions, model choices and analysis in a dated public protocol before testing. Keep all frozen cases regardless of outcome.

For each set, prepare two otherwise identical examples that satisfy the first property and differ on the second. The narrow rule should treat them alike. The combined rule should distinguish them. Add a third example that fails the first property alone. This catches rules that always pass. For numerical scores, record the expected direction of change. Keep the examples hidden from workers.

Have two readers apply the generated rules independently with the model, wording and source description hidden. Give readers the requested property and examples. Record raw agreement and adjudicate differences. Count unusable rules separately and as unsuccessful in the primary outcome. A separate comment about the other property is harmless if it leaves the requested judgment unchanged.

The main outcome is the change in the share of narrow rules that make all three intended decisions. Report combined-rule results alongside it to expose over-filtering. Show gains, losses and ties for each profile and case. Average paired differences across profiles within each case before summarizing across cases. Treat 12 cases as the units of evidence. Show all 12 and how much the result changes when any one is removed. Keep genre differences descriptive.

## Decide how far the advice travels

- If the direct edit helps narrow decisions and retains the required criteria in combined decisions, show the paired results and the remaining failures. Limit the recommendation to the tasks tested.
- If the edit helps one request but harms the other, show both outcomes. Tell authors where to specify binding requirements directly.
- If results vary sharply by task or worker, lead with the decision check. Treat the prompt edits as options to test locally.
- If no tested edit helps on new cases, present the learner result as a caution about generalizing from a compelling example.

## Discuss the presumption of relevance

A worker may infer that someone who chose these notes for this request had a reason to include each item. That inference can be useful. The mistake is a further step from “this helps me understand the task” to “this must affect the decision”. A coach might need to see completion time even when the independence score should ignore it.

This hypothesis draws on [Grice’s maxim of relation and the presumption of relevance](https://plato.stanford.edu/entries/pragmatics/). These accounts differ. Neither says that every detail a speaker supplies is a requirement. [PaCE](https://aclanthology.org/2026.findings-acl.959/) studies pragmatic overinterpretation in factual inference. Here the outcome is the rule a worker writes. The pilot varied a description of scope. It did not vary who selected the notes. “Broader” could simply be a familiar signal to filter a list.

[Semantic leakage](https://aclanthology.org/2025.naacl-long.35/) studies irrelevant information influencing generation. [Shi et al.](https://proceedings.mlr.press/v202/shi23a.html) tested explicit instructions to ignore irrelevant information. Here, all the notes can be true and useful. The outcome is whether a generated rule makes the wrong distinction when someone applies it. A cue about the source may change what the worker reasonably infers the author wants. This study cannot identify the internal mechanism or estimate how often the problem occurs in practice.

## Future work on semantic leakage

The proposed study does not vary semantic distance. Later work could cross the apparent reason for selecting excerpts (a person chose them for this task or a tool retrieved them by date) with how closely the extra criteria relate to the target. Compare the increase in mistaken inclusion under deliberate selection for close criteria with the increase for distant ones. A larger increase for close criteria would show amplification on the probability scale. It would leave open whether distinct internal mechanisms interact. This question requires independently checking semantic distance and matching the plausibility of the extra criteria across tasks.
