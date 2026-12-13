---
description: "How the overlap between two LLM reviewers' findings can explain the value of a second review and predict when changing the rule for combining reports reverses the choice."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, llm-reliability]
---

# Empirical regularities can support higher-level explanations

A regularity that remains unexplained at one level can contribute to an explanation at another level. Suppose two reviewers tend to catch the same defects. We can explain what that overlap means for the workflow even if we cannot explain why the reviewers agree.

## Which reviewer should we pair with A?

Suppose three LLM reviewers separately check the same batch of edits. An adjudicator has confirmed 100 defects. Reviewer A catches 80. We want to pair A with whichever reviewer will bring more of those defects to the editor's attention. The numbers below are illustrative.

| Second reviewer | Defects caught | Also caught by A | Additional defects beyond A’s findings |
|---|---:|---:|---:|
| B | 80 | 75 | 5 |
| C | 60 | 45 | 15 |

B catches as many defects as A, yet adds only five that A missed. C catches fewer defects overall but adds fifteen. Which pair should we choose? It depends on how the workflow combines their reports.

| When does the editor see a defect? | A + B | A + C | Better pair |
|---|---:|---:|---|
| Either reviewer flags it | 80 + 5 = 85 | 80 + 15 = 95 | A + C |
| Both reviewers flag it | 75 | 45 | A + B |

When either reviewer can flag a defect, we want the reviewer who catches more of what A missed. When agreement is required, we want the reviewer who confirms more of what A caught. **The same overlap that makes B add so little under the first rule makes B the better choice under the second.**

## What can we predict about the next batch?

We know how to calculate the benefit of a second review for any batch. We may still be unable to say which reviewer to choose for tomorrow's edits.

Suppose C again catches 60 of 100 defects, but this time A catches 56 of those same defects. C adds only four. If A and B repeat their earlier results, B now wins under both rules. The choice changes even though each reviewer catches the same number of defects as before.

The two questions illustrate why [explanatory-reach](./first-principles-reasoning-selects-for-explanatory-reach-over.md) and [decomposition-based answerability](./definitions/decomposition-based-answerability.md) can come apart.

- **How far does the explanation reach?** Once we understand why B added so little coverage, we can also say what requiring agreement would do to the same reports.
- **Which answers can we derive from the parts within budget?** For the completed batch, we can compare the pairs by counting the confirmed defects that each rule would forward. For tomorrow's batch, we need estimates of both the individual counts and the overlap precise enough to tell the pairs apart.

Even with an LLM's weights and inference code, working out which defects it will miss may cost more than we can spend. We can treat each reviewer as an [atom](./definitions/recursive-decomposition.md), a part whose behavior we take as given. By testing reviewers on the same edits, we can measure their overlap without tracing how either model reached its judgments.

## Scope

The table compares two ways of combining fixed reports. If reviewers see each other's findings before deciding, their judgments may change. The table counts real defects that reach the editor. To compare editor workload, we would also need to count false alarms and estimate their cost.

For future edits, the question is how often a change in overlap could lead us to choose the wrong reviewer and how costly that would be. An [idealized decomposition](./definitions/recursive-decomposition.md#grade) can support that choice if it accounts for the variation it leaves out and bounds the resulting errors within the editor's tolerance. A single batch cannot establish that bound for a changing mix of edits.
