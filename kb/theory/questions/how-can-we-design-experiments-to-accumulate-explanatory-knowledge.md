---
description: "Which measurements can answer a later design question, when competing explanations require new comparisons, and what to retest after a model upgrade."
type: types/note.md
traits: [has-comparison]
tags: [evaluation]
---

# How should we design experiments to accumulate explanatory knowledge?

## Stakes

An experiment can settle which workflow to use today and still leave us starting from scratch when a model changes. Which comparisons and measurements would help us explain the result well enough to predict what happens in a different workflow? Under a fixed budget, what should we give up to collect them?

## Current answer

Our tentative answer is to start with a second decision we expect to face. Ask which property of the system would change that decision. Then look for a comparison where [competing explanations predict different outcomes](../competing-causal-theories-can-guide-distinguishing-experiments.md). Keep the distinctions needed to tell those outcomes apart.

The aim is [explanatory-reach](../first-principles-reasoning-selects-for-explanatory-reach-over.md). An explanation of the first result should constrain the second decision. Sometimes we can get that extra answer by keeping more detail from the same runs. Sometimes we need a different experiment.

### When the same runs can answer another question

Suppose we want to know how many real defects a pair of LLM reviewers catches when either reviewer can flag a defect. We may later require agreement. If we keep only the combined count, we lose the information needed to evaluate that change. If we keep each reviewer's findings against the same adjudicated defects, [their overlap](../empirical-regularities-can-support-higher-level-explanations.md) tells us how many true findings would survive the new rule. With reports from a third reviewer on the same defects, we can also check whether another pair would now do better.

That calculation holds the reports fixed. If a new model replaces one reviewer, the combining rule still applies, but the overlap could change even if each reviewer's detection rate stays the same. We now know which measurement to repeat.

### When we need another comparison

Two briefs can protect the same number of requirements while protecting different ones. A tool that selects which requirements to show an editor depends on whether protection follows the selection.

In the [write-brief pilot](../evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md), editors asked to change a document broke fewer requirements with a full brief than without one. The largest drop in violation rate was among requirements a careful editor could not recover from the document and its surrounding guidance. The pilot covered ten documents and one model family. Its primary analysis excluded two runs that stopped with questions, a choice made after unblinding.

The pilot scored individual requirements, but [the experiment varied whole briefs](../an-experiment-identifies-only-the-contrast-it-actually-runs.md). Two explanations could account for the advantage of the full brief. Naming a requirement might help the editor preserve that particular requirement. Or a detailed brief might induce greater care across the document regardless of which requirements it names. Greater care could help most where the editor otherwise makes the most mistakes.

#### Proposed test of specific protection

For each document, choose two requirements, A and B, that the draft satisfies but whose importance the editor cannot recover from the available guidance. Make two equally detailed briefs of matched length with a common core. One names A in the remaining space and the other names B. For example, one might protect an exception to a rule and the other a reason for rejecting an alternative.

Randomly assign fresh edits of each document to the two briefs under the same model, editing request and budget. Score both requirements blind to assignment. Decide before the runs how to count requests for clarification. Compare each requirement with itself across briefs, keeping repeated edits of the same document together when assessing uncertainty.

- **Specific protection** predicts that A survives more often with the A brief and B survives more often with the B brief, on average across documents.
- **General care alone**, if equal detail induces equal care, predicts no systematic advantage for the named requirement.

A reversal in which requirement survives could distinguish the explanations even if the total losses tie. An imprecise estimate near zero leaves the question open. The swap measures the effect of naming one requirement *instead of another*. It could reveal competition for limited space. Estimating the effect of adding A while keeping B requires a separate comparison.

#### Testing transfer to a different workflow

Suppose the advantage follows the named requirement. A tool that puts a selected requirement directly into the edit request could then use the same prediction **if the effect depends on making the requirement explicit wherever the editor reads it**. A rival account in which the editor gives special weight to a separate brief predicts that moving the text could lose the advantage. Repeating the swap inside the request on fresh documents would test that transfer. The proposed brief experiment alone cannot establish it.

## Unsettled

- **Which regularities deserve a separate experiment?** Working backwards from a second decision favors changes we can already anticipate. What would let us recognize a reusable property before we know the next design?
- **When should we spend the budget on the whole workflow?** If the only decision is whether to supply an existing brief, measuring its overall effect and cost may suffice. A [limited budget alone](./when-do-we-need-decomposability.md) does not settle whether to split the workflow into parts. How much precision on the immediate choice should we trade for a comparison that could distinguish explanations?
- **What survives a model upgrade?** A rule for combining reports can remain useful after the measured overlap changes. In the brief experiment, would the advantage of naming a requirement persist, or would only the comparison still be useful? Which changes in the model or task should trigger a fresh test?

---

Relevant Notes:

- [Assessing explanatory-reach requires form-matched tests of mechanism](../assessing-explanatory-reach-requires-form-matched-tests-of-mechanism.md) — extends: how to test whether a proposed condition explains success beyond the cases that suggested it
