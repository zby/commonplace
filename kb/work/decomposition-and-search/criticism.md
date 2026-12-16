# What does criticism contribute beyond selecting a better variant?

**Parallel inquiry, requested by the operator on 2026-12-16.** Develop the relation to recursive decomposition and debugging before deciding what “content-directed criticism” should name outside the [analysis schema](../../agentic-system-analyses/instructions/agentic-analysis-records.md). This is a working argument, not a definition or a prerequisite for deregistering “theory builder”.

## Debugging as a goal, criticism as a method

Debugging names a job: explain and correct a defect. Criticism names one way to do it: challenge what a program implements, an instruction requires or an explanation implies. Code is content too. Bisection can help debug a regression without explaining it. Reading code can expose a counterexample before anyone observes a failure. The activities overlap; the vocabulary need not partition them.

A debugger also has a conjecture about the defect. A failed repair can challenge that conjecture, the implementation of the repair or the test itself. This is where the [problem–conjecture–error elimination cycle](../../theory/definitions/tentative-theory.md) can occur twice: in revising the system and in revising the account of what is wrong with it. Finding a common explanation for two satisfactory accounts need not be called debugging.

## A failure in a check that passed

On 24 August a sweep found all 59 entries well formed, yet five of 183 purportedly verbatim extracts were absent from their pinned sources. Four silently cleaned up capture artifacts; one joined separated passages. The historical reconstruction in [findings-and-theory](../findings-and-theory/README.md) (local `conversation-trial/solo/which-change-would-let-the-error-through-again.md`) points to the repairs (`516699536`) and the later occurrence check (`8148829c3`).

An editor can reject all five extracts and keep the replacements. What else can the system learn from this failure?

Consider the inference *the entry passed validation, so the extract occurs in the source*. A deliberately false extract that passes is a counterexample. It does not show that the grammar check is broken. The check can do exactly what it promises and leave the inference unsupported. Nor does an instruction to copy verbatim establish that any later step checks the copy.

This criticism suggests a different repair from correcting the five passages: compare each purported quotation with the pinned text. It also suggests a test for a future change in the division of work. If the same agent chooses and saves passages, which independent check would still catch a silently repaired word? The answer matters even before another transcription error occurs.

## Where decomposition enters

A [recursive decomposition](../../theory/definitions/recursive-decomposition.md) says what the parts do and how they combine. In forward reasoning, an established guarantee for a part can stand in for its internals. In debugging, ask the question in reverse: **if every part kept its stated promise, could this failure still occur?**

- If yes, a guarantee may be too weak, a condition may be missing between steps, or the conclusion may demand more than the procedure promises. In the example, even perfect enforcement of entry shape leaves verbatim occurrence unsettled. Inspecting the grammar checker in finer detail would not close that gap.
- If no, the observation conflicts with at least one premise of the account. Look for evidence that distinguishes a violated guarantee from a mistaken account of how the parts were connected, or an error in the test. For instance, before blaming a new occurrence checker, establish that it actually ran on this extract against the same snapshot. If it did, open that part and repeat the inquiry inside it.

This is a way to narrow a [debugging problem](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md), not a deduction of a unique culprit. A prose instruction is not an established guarantee of compliance. An [addressable theory](../../theory/definitions/addressable-theory.md) gives criticism somewhere to start, not a guarantee that its parts are the right ones. And [locating a fault does not verify a repair](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md). An occurrence check can reject a nonexistent passage and still accept an exact passage cited for the wrong claim.

## What might be worth naming?

Compare three things that could survive the episode: corrected quotations; a new occurrence check; the reason why the old check could not establish fidelity. The last can guide criticism of another workflow even when neither the extracts nor the checker can be reused. For example, a perfectly formed source reference need not support the assertion beside it. That transfer is a possible use of the diagnosis, not a reported outcome of the sweep.

The distinction to settle is between **making a criticizable diagnosis** and **learning from it**. A critic can challenge the inference without anyone using the result. A team can install a better check by comparing scores without ever stating the diagnosis. And criticism can direct the next test even when the challenged claim survives. These differences matter to [conditions 3 and 4](../theory-building-and-selection-based-learning/deregistering-theory-builder.md#what-the-four-conditions-still-distinguish).

Before settling a term, ask whether the same account covers criticism of a whole conjecture with no useful internal decomposition, criticism of how parts combine when none is faulty, and criticism of the test itself. Which require a debugging process, and which merely benefit from one? The desired result is a short account of the distinction and its limits, with a recommendation on whether ordinary prose suffices. No new learning category is assumed.

## Where the material could go after the inquiry

- [Credit assignment as debugging](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md): the distinction between locating a change and explaining a defect, including the possibility that no component violated its own guarantee. Keep the worked quotation case here if it helps readers trace a real failure.
- [Recursive decomposition](../../theory/definitions/recursive-decomposition.md): a short reverse use of the existing sorting example. If equal keys change order, a permutation guarantee for every stage can still hold. If a record disappears, those guarantees and the assumed pipeline cannot all describe what happened. Leave the definition itself intact.
- [Diagnostic richness](../../theory/diagnostic-richness-constrains-outer-loop-learning-quality.md): distinguish evidence available to the investigator from a diagnosis inferred and used. The four-condition framework can retain the separate requirement that criticism shape a later round.
- [What does a diagnosis change about search?](../decomposition-and-search/what-does-a-diagnosis-change-about-search.md) owns the unresolved distinction between two ways to pursue improvements. Keep it independent of the fate of the terminology. These destinations are proposals, not edits to the library.
