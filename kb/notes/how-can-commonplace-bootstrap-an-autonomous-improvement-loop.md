---
description: "How a human-assisted reflective system can move update decisions to computation one kind at a time, distinguish codification from delegation, and measure progress by an operator-removal test."
type: types/note.md
traits: [has-comparison]
tags: [warranted-autonomy, reflection, improvement-loop, self-improving-systems, learning-theory]
---

# How can Commonplace bootstrap an autonomous improvement loop?

In Commonplace today, a human operator still initiates key reframings, diagnoses recurring failures, and decides which procedure or tool changes to keep. Under [Commonplace's declared frame](../reference/commonplace-declared-frame.md), the operator sits inside the system boundary alongside the repository, tools, and agents, so the combined system runs a human-assisted [proposal-selection loop](../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) over its own [reflective](../theory/definitions/reflective-system.md) rules and checks. An installation can serve purely as a reference knowledge base without doing any of this self-revision.

Starting from hand-written instructions and human judgment fits Richard Sutton's Bitter Lesson [only if automated learning eventually outgrows that starting state](../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md). The bootstrap strategy uses ordinary work—where [day-to-day use tests retained claims](../theory/system-use-selects-theory-fit-without-a-fixed-oracle.md) and records which instructions ran and why checks passed—to move internal update decisions from the operator to computation one decision class at a time.

Keep the autonomy boundary clear. Users outside the loop still supply tasks, bug reports, and objections, and judge delivered work against what they asked for. Depending on outside feedback does not make a [self-improving system](../theory/definitions/self-improving-system.md) human-assisted; a person making an internal update decision—noticing a recurring flaw in the system's methods, diagnosing it, proposing repairs, selecting what to install, or revising the acceptance standard—does.

## Three levels of change

One recurring failure can trigger changes at three distinct levels:

1. **Domain correction.** A failed build reveals that a packaging tool reads `README.md`. Updating the note about that tool changes retained domain knowledge while leaving review procedures fixed.
2. **Method or representation change.** Revising the review procedure to inspect configured packaging inputs—or changing how discoveries are organized for later sessions, as when Commonplace retired exhaustive topic-page completeness marks in favor of generated member lists and selective reading guides ([ADR 140](../reference/adr/140-tag-heads-are-selective.md))—changes how future work records and uses knowledge. Tightening enforcement of an unchanged acceptance rule stays single-loop.
3. **Criterion revision ([double-loop learning](../theory/definitions/single-loop-and-double-loop-learning.md)).** Suppose a new check catches the original failure on replay, yet slows unrelated projects—or rewards maintaining completeness links that agents bypass anyway ([ADR 140](../reference/adr/140-tag-heads-are-selective.md)). Adding a requirement that rejects procedures imposing net downstream waste changes *what counts as an acceptable method update*, so the same evidence can now flip a verdict.

Because improvements to search, review, and selection run across many later updates, [an optimal long-run learning strategy invests in its own machinery](../theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md). Reflection makes the method editable, not automatically better: showing that a method change compounds [requires an independently measured later improvement episode connected by a causal trace](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md), not merely passing the check that admitted it.

## Two routes from operator judgment to computation

An update episode decomposes into separable decision classes. Suppose an agent repeatedly files unfinished drafts into a directory reserved for finished proposals: noticing the misfiling, tracing it to the routing instructions, generating candidate rule or tool changes, and choosing which candidate to keep can each move at different times. Because [procedures acquired at fixed model weights must persist outside the weights](../theory/a-fixed-model-house-must-retain-missing-procedures-for-theory-use.md), candidate changes include building validators, schedulers, and test harnesses as well as editing text.

Once a recurring decision's scope stabilizes, it can transfer by one of two routes ([methodological and computational closure track different changes](../theory/methodological-and-computational-closure-track-different-changes.md)):

- **[Codification](../theory/definitions/codification.md) into deterministic checks or code.** A validator that rejects draft frontmatter in the proposals directory holds consumers to a fixed reference, exploiting [the error-correction asymmetry between schedulers and LLMs](../theory/scheduler-llm-separation-exploits-an-error-correction-asymmetry.md). This settles the decision in the method.
- **Delegation to an LLM under a retained natural-language procedure.** An LLM that compares candidate routing rules against replayed filings under a written rubric automates the step while the method leaves judgment open.

Handing a step to an unattended model is easy; [warranted autonomy is bounded by the oracle domain](../theory/warranted-autonomy-is-bounded-by-oracle-domain.md) where checks reliably defeat bad choices. Transfer is reversible: a decision moves back to the operator when its check proves to be a misleading proxy.

Recording each transfer, return, and remaining human contribution is informative because [warranted transfer leaves people the hardest-to-warrant decisions](../theory/warranted-transfer-leaves-people-the-hardest-to-warrant-decisions.md). In [a 2026-08-30 search episode](../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md), the model searched reformulations from retained notes while the operator selected which formulation fit. In a later [two-note revision episode](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), automated review passes accumulated 21 local repairs across two drafts until the operator stepped back and reframed what job each note should do.

## The bootstrap

Progress toward an autonomous loop is judged by an **operator-removal test** ([computationally directed self-improvement is a reallocation](../theory/computationally-directed-self-improvement-is-a-reallocation.md)):

1. Pick one **decision class**—distinguished by the decision withheld (such as selecting among candidate routing rules), not by the file edited.
2. Withhold the operator's decisions over a stated scope and observation window that contains eligible opportunities.
3. Check whether an eligible failure leads to a selected, installed update that passes its checks without operator intervention.

The bootstrap advances when a decision class that previously failed the removal test now passes and previously passing classes continue to hold (or, if one regresses, when the trade-off is judged favorable on balance under [defining improvement for open-ended work](../theory/defining-improvement-for-open-ended-work.md)). Passing the removal test shows only that a decision class *moved*; whether computation's selections improve fresh downstream work is a separate test.

Count human decisions **only within one decision class** before and after a transfer—for example, operator decisions per routing-rule repair. Total operator hours across the repository cannot measure bootstrap progress: updates vary in size, and [increasing computational autonomy relocates human effort](../theory/increasing-computational-autonomy-relocates-human-effort.md) from routine checks to harder open-ended problems that demand more judgment each. Nor does the bootstrap cover replacing Commonplace's top-level objective itself, since [revising an improvement objective is licensed only from outside it](../theory/revising-an-improvement-objective-is-licensed-from-outside-it.md).

## Scope

- Commonplace has not yet demonstrated autonomous transfer on the hardest decision classes—noticing unflagged flaws, reframing tangled purposes, or revising misleading selection criteria—and has not yet fixed the observation-window length for a formal removal trial. Where withholding the operator live is impractical, evidence weakens to an audit of recorded decision attribution across episodes.
- Under [the Bitter Lesson bootstrap condition](../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md), the conjecture fails if the set of decision classes passing the removal test stops growing across windows with eligible opportunities while transfer work continues, or if transfers remain permanently confined to already-stabilized routine checks.

---

Relevant Notes:

- [Computationally directed self-improvement is a fixed-boundary reallocation ending in contraction](../theory/computationally-directed-self-improvement-is-a-reallocation.md) — see-also: the removal test and boundary-contraction measure of autonomy progress.
- [Methodological and computational closure track different changes](../theory/methodological-and-computational-closure-track-different-changes.md) — see-also: why codifying a rule into a check differs from delegating open judgment to a model.
- [A bootstrap fits the Bitter Lesson only if learning outgrows it](../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md) — see-also: the scaling condition and refuters for starting from a hand-built harness.
- [What would count as a better improver?](./what-would-count-as-a-better-improver.md) — see-also: how to test whether an improvement to review machinery compounds on later repairs.
- [Who reconsidered the two concept-formation notes?](../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md) — evidenced-by: a Commonplace episode where automated local repairs accumulated until the operator reframed each note's purpose.
