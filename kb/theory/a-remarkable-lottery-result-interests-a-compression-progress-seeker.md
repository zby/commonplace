---
description: "Why equal odds under a lottery model don't settle whether to investigate a real report, and what a learner needs besides willingness to revise the model."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [discovery, learning-theory]
---

# A remarkable lottery result is interesting even to a compression-progress seeker

A lottery screen shows `1–2–3–4–5–6`. [Jean-Louis Dessalles](../sources/dessalles-algorithmic-simplicity-and-relevance.ingest.md) uses this combination to illustrate unexpectedness. It takes very little to describe the result (*the first six positive integers*), yet a uniform draw of six numbers from 49 is very unlikely to produce that particular set.

Why take this as [a clue to where we might learn something](./unexpected-simplicity-as-a-heuristic-for-compression-progress.md)? A curious learner in [Jürgen Schmidhuber’s sense](../sources/driven-by-compression-progress.ingest.md) seeks opportunities to describe its observations more economically than it could before. It already knows how to count. What could it learn from a chance pattern in independent random draws?

**Knowing the odds is not knowing what produced the report.** If the draw samples sets uniformly and the screen faithfully reports the draw, `1–2–3–4–5–6` is exactly as likely as `4–13–19–27–32–46`. The calculation establishes neither assumption about this lottery.

[Phil Maguire and colleagues](../sources/seeing-patterns-in-randomness.ingest.md) make this point about lottery sequences: people are uncertain how the numbers were generated. They argue that we can notice a pattern where we expected randomness before any particular alternative comes to mind.

What happens next depends on the learner’s epistemology. If it treats the draw and the display as reliable by stipulation, it can recognize the pattern but cannot learn that either assumption is wrong. If it treats both assumptions as conjectures, the short description gives it a question: **what else would make these six numbers easy to produce?**

Answering takes background knowledge. The short description *the first six integers* doubles as an instruction a programmer might use to fill six slots for a display test. Suppose those values remain on screen until the draw data arrive. We would then expect precisely this report while the feed was late, whereas a faithful report of a uniform draw would be very unlikely to show it. The draw itself could be perfectly fair.

The next draw is no easier to predict. But the same software runs for every draw. That gives the learner a reason to compare the official results, display history and feed logs. A single rule about delays might account for many discrepancies. It would make the report less surprising, an instance of what [Dessalles calls second-order relevance](../sources/dessalles-algorithmic-simplicity-and-relevance.ingest.md). It would deliver [compression progress](../sources/schmidhuber-formal-theory-creativity.ingest.md) only if it saved more on the same observations than it cost to describe the rule and the remaining exceptions.

## Why this result and not another

The suspicion rests on two premises, and neither is about lotteries. What follows reconstructs the argument for this one example. It is our reading, not a result proved by the authors cited.

**The first premise is that the learner works by conjecture and criticism.** [Karl Popper](../sources/popper-conjectures-and-refutations.ingest.md) writes that all theories "remain essentially tentative, or conjectural, or hypothetical, even when we feel unable to doubt them any longer". He describes knowledge as growing through tentative solutions to problems, which criticism then tests. Applied here, *the draw is uniform* and *the screen is faithful* are conjectures. A report that fits them badly is a problem, and the learner answers a problem by proposing a rival process. It is not limited to the faults it already knows.

This premise applies to every result equally. It gives no reason to look twice at `1–2–3–4–5–6` and not at `4–13–19–27–32–46`.

**The second premise is the progress criterion, which works here as a conditional Occam's razor.** A rival account yields compression progress only if it shortens the description of the same observations, counting the rival itself and what it leaves unexplained. A longer rival can still win if it removes enough exceptions. The short description of `1–2–3–4–5–6` supplies a first rival: something carries out that description. *Each slot shows its own position* is short [in the learner's vocabulary](./comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md), and it makes the report nearly certain. The rivals we can think of that make `4–13–19–27–32–46` nearly certain do so by naming those six numbers. [A premise that encodes the outcome moves the cost into the account](./conversational-interest-favors-cases-likelier-to-shorten-explanations.md) and saves nothing on that report alone.

So in the lottery case the two premises pick out the results Dessalles calls unexpected as the ones that warrant a conjecture: those the current account makes unlikely and the learner can describe briefly. The first premise tells the learner to propose a rival. The criterion says which results a rival could explain at a saving. Whether the inquiry pays off is a separate question, taken up under Scope. Maguire and colleagues already connect the cue to curiosity and compression progress. This section adds the epistemic premises that make following it reasonable.

The cue can miss a cheap rival. Suppose the draw is rigged with a simple pseudo-random generator. A learner who lacks the seed may see no pattern in one draw, although over many draws the generator and its seed could cost less than listing the results.

## Scope

Dessalles explains why the report attracts attention. Schmidhuber’s criterion gives a reason to investigate the process that produced the *report*, even when the learner expects no progress in predicting the *draw*. The record might confirm the display, and other inquiries might promise more progress for the time spent.

If the entire process from draw to display is fixed and already fully understood, the pattern alone offers no reason to expect progress about that process. In a real lottery, the judgment that there is nothing left to learn is itself fallible.
