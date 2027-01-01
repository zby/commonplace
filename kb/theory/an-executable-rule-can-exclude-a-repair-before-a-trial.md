---
description: "When only the top 25 scores can change but all classes compete for five places, counting untouched competitors tells an investigator which misses require a different repair."
connected: "2027-01-01"
type: types/note.md
traits: [title-as-claim, has-external-sources, has-comparison]
tags: [learning-theory, artifact-analysis, continual-learning, self-improving-systems, improvement-loop]
---

# An executable rule can exclude a repair before a trial

A program executes a rule. A later investigator can use the same rule to decide which repairs to try. Ask: **Even if the proposed change worked as well as possible, what would still prevent success?** If the parts left unchanged would still block the required outcome, the investigator can reject every repair confined to that change.

An earlier repair can supply such a rule. In [Weng’s Breakout account](../sources/learning-beyond-gradients.ingest.md), a controller periodically shifted the paddle’s target after a long stretch without reward to break a repeating trajectory. A later version reduced the shift near contact late in the game. This is [formal-symbolic](./definitions/representational-form.md) learning: the controller retained a new condition and applied it mechanically on later moves.

The condition tells an investigator when the controller reduces the shift. It says nothing on its own about which bricks the ball will hit. The useful question for a repair is whether some obstacle survives *every* possible output of the part being changed. When it does, the investigator can skip predicting that part’s behavior.

## Which misses can a change in scoring fix?

[Weng describes a classifier for the ImageNet task](../sources/beating-neural-nets-with-code.ingest.md). It uses weights fitted by ridge regression to score an image for each of 1,000 classes. A second stage, the reranker, adjusts the top 25 scores. The program then picks the final five from **all 1,000 classes**.

Consider two hypothetical images with distinct initial scores for each. Can changing only the reranker put the correct class in the final five? Hold the initial scores, the cutoff of 25 and the final selection rule fixed. Select the leaders once, by initial score. Give the reranker every advantage: let it assign any scores it likes to those 25 classes and leave all others untouched.

- **Initially 26th.** The correct class gets no adjustment of its own. But if at least 21 of the leaders fall below it, it makes the final five. At most four classes can still beat it.
- **Initially 31st.** Even if all 25 leaders fall below it, the classes ranked 26th through 30th still beat it. No change confined to the adjustment can fix this miss.

The bound is **25 + 5 = 30**. If all the leaders drop far enough, ranks 26 through 30 take the five places. No class initially ranked 31st or worse can get in. The argument covers every assignment a real reranker could produce, so the exclusion holds for every proposed reranker. The reverse inference fails: a real reranker might never produce the demotions that would rescue rank 26.

For the first image, testing a different reranker remains an option. For the second, the investigator has a reason to redirect the search. [What the system retains](./treat-continual-learning-as-representational-form-coevolution.md) determines what to reconsider:

- Refitting the initial weights can change the correct class’s rank for this image. The bound stays at 30, but the investigator must check the new rank.
- Editing the code to raise the cutoff to 26 moves the bound to 31. Even with the original scores, only four untouched competitors now outrank the correct class.
- A written instruction to a coding agent can guide either experiment. Until someone changes the classifier, the instruction leaves both the rank and the bound intact.

## Scope

The bound follows from the algorithm as described. It does not show that Weng’s implementation obeys it or that anyone used it to redirect search. For a running program, [decomposition-based answerability](./definitions/decomposition-based-answerability.md) depends on whether the investigator can verify the premises and derive the exclusion within budget. Seeing the cutoff in code is not enough. Do the edits preserve the initial scores, the one-time choice of the top 25, all untouched scores and the final selection rule? Retraining a reranker that shares parameters with the initial scorer could change the initial ranks.

A reranker that cannot fix one miss may still improve overall accuracy. And even a correctly skipped trial need not save work: checking the dependencies that justify the exclusion may cost more than running the trial.

---

Relevant Notes:

- [Learning inside a fixed decomposition inherits its mistakes](./learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) — grounds: the limit applies to what the permitted changes can accomplish together, not just what one operation can change directly.
- [A failure explanation becomes search control only when it changes a later branch decision](./failure-explanation-changes-later-branch-decisions.md) — contrasts: a reason to redirect search and evidence that someone acted on it are different results.
- [A search controller is tested by what it brings to stronger evaluation](./a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) — extends: how to judge the experiments a change in search direction brings forward, beyond counting the trials it avoids.
