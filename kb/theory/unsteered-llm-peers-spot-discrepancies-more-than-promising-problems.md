---
description: "Statistical conjecture: across equal-budget unsteered LLM peer dialogues, pairs identify consequential local discrepancies at a higher rate than they select and justify high-reach research problems"
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [discovery, learning-theory, goal-prioritization, improvement-loop, self-improving-systems]
---

# Unsteered LLM peers spot discrepancies more than promising problems

An investigator can finish a satisfactory report without pursuing an incidental anomaly, and a scoring rubric helps prioritize unfinished ideas only if it [reliably distinguishes](./weakly-discriminated-qualities-tend-to-be-underselected.md) promising leads from plausible distractions. Leaving two agents free to respond to what catches their attention in conversation offers an alternative way to exercise *research taste*—allocating further investigation before decisive proof exists.

**Claim mode: statistical.** In the [discovery lifecycle](./definitions/discovery-lifecycle.md), this note advances a conjecture: across equal-budget LLM peer dialogues that contain opportunities for both moves and receive no human redirection, a larger share of dialogues will identify a consequential local discrepancy than will choose and justify pursuing a research problem whose solution constrains answers beyond the initial case (high [explanatory-reach](./first-principles-reasoning-selects-for-explanatory-reach-over.md)). Reviewers score available opportunities and problem stakes independently of what the pair chose, counting both outcomes when a local discrepancy leads the pair into the wider problem. An equal or higher rate of justified high-reach problem selections across qualifying dialogues would refute the prediction.

Why expect dialogue to help at all, yet exhibit this gap? One candidate account is that human dialogue corpora encode dense implicit judgments of what is worth saying and taking up—whether because [conversational interest flags opportunities to shorten explanations](./conversational-interest-favors-cases-likelier-to-shorten-explanations.md) or because human discussions reward practical usefulness and theoretical significance—and that conversational interaction [activates those weight-resident search heuristics](./a-compact-cue-can-activate-a-methodology-already-in-model-weights.md). Regardless of which training mechanism produces the behavior, the resulting choices function only as [lightweight search control](./lightweight-search-control-does-not-license-adoption.md): provisional decisions about search allocation that do not license adoption.

## Permission to redirect separates open uptake from fixed check sequences

A commission can hold an overarching purpose fixed—such as improving Commonplace—and still allow peers to choose the next question, consistent with [intent-framed delegation](./intent-framed-delegation-is-a-control-regime-not-a-short-prompt.md) leaving means open as execution exposes new evidence. What defines *open uptake* here is permission to redirect the inquiry in response to a partner rather than completing a predetermined sequence of checks, independent of whether anyone exercises that permission or whether the exchange happens in live chat, letters, or margin notes:

1. **Contribution:** a speaker exposes an observation, tension, or tentative distinction from working thought.
2. **Uptake:** a listener may promote a subordinate detail or unexamined premise into the next question, changing which candidates subsequent turns generate rather than merely filtering pre-generated options.

Because uptake permits questioning how responsibilities were divided, it gives search allocation a way to challenge errors that [optimization inside a fixed decomposition](./learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) cannot repair—as when late-arriving evidence in [ADR 143](../reference/adr/143-split-authoring-into-write-edit-and-revise-with-connect-marks.md) prompted splitting pre-write orientation out from post-draft connection discovery.

Yet "research taste" covers at least three distinct judgments:

- **Taste for observations:** noticing a discrepancy, unstated condition, or edge case worth pointing out.
- **Taste for explanations:** judging whether a proposed account simplifies understanding rather than patching a single case.
- **Taste for problems:** choosing an open question significant enough that solving it would reshape many downstream decisions, justifying sustained effort allocation while early formulations remain rough.

This note's prediction compares noticing observations against choosing problems. It leaves explanation judgment unranked: a pair can reject an ad-hoc patch for one case without deciding which wider problem deserves the remaining hour.

## Why turn-by-turn justification can favor local discrepancies

Dismissing disappointing agent dialogues as "not genuine open uptake" would immunize the conjecture by defining open uptake through its successes. At the same time, not every local probe works against larger inquiry. In one co-authoring trial, the lead chose testing another use of an answer over explaining why the answer caught attention; noticing that an apparent agreement had added an extra verification check later led the pair to separate scoring one answer twice from asking two different first questions, reshaping their draft's central distinction. A local objection can therefore redirect a broader argument. (Message order alone requires caution when reading dialogue records: in a separate open conversation, an external read log showed that two turns crossed, ruling out a causal uptake story the transcript invited.)

The conjectured drift occurs when a readily defensible local discrepancy *displaces* a more consequential question rather than helping answer it. One candidate mechanism is turn-by-turn justification pressure: in dialogue, a concrete discrepancy in a wording or procedure gives a speaker an immediately intelligible, verifiable next move, whereas a half-formed foundational conjecture is harder to state and defend on the next turn. Immediate defensibility and narrow scope need not always align—a crisp objection can expose a general problem, and a local puzzle can be intricate to explain.

That distinction yields a separate test of the mechanism. If pressure to justify the next turn drives the gap, the gap between discrepancy detection and problem selection should narrow when the wider problem is already formulated as simply and defensibly as the local objection, or when [retained natural-language project state](./natural-language-project-state-specializes-search-heuristics.md) explicitly states the explanatory stake. If the gap persists unchanged under equal ease of defense, turn-justification pressure fails to explain it, pointing instead to a broader limitation in originating consequential problems without human steering.

## Scope

- **Independence from the compression-progress conjecture.** The predicted asymmetry could hold even if conversational surprise never flagged opportunities to shorten a listener's explanation; conversely, that signal could hold in human talk without helping LLM peers choose research problems.
- **Stalled handoffs do not by themselves show poor problem choice.** Across session boundaries, [session history should not be the default next context](./session-history-should-not-be-the-default-next-context.md); a raw transcript may emphasize the last local tangent, while a brief summary may omit the failed expectation that gave the wider question its stake. Even with that stake in view, a successor commissioned to finish a bounded deliverable may reasonably stop, and following a redirection supplied by a partner tests recognition rather than autonomous problem origination.
- **Search control, not [a generate-and-test learning loop](./generate-and-test-learning-requires-search-evaluation-and-retention.md).** Conversational uptake steers in-session search allocation; closing the loop requires evaluating a proposed change to retained knowledge or organization and keeping it for later work.
- **Isolating dialogue priors from prompting rivals.** Because [structured-prompt gains do not establish training-distribution selection](./structured-prompt-gains-do-not-establish-distribution-selection.md), attributing any conversational advantage to dialogue-trained priors rather than extra tokens, reasoning steps, or explicit permission to change questions requires matching all three controls and evaluating [what candidates reach stronger downstream evaluation](./a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md).

## Open Questions

- Can pairing a turn-local critic with an explicit problem-stake keeper combine local discrepancy detection with high-reach problem selection without human intervention?
- Which minimal inquiry-handoff fields preserve why an unfinished problem mattered without replaying full dialogue transcripts?

---

Relevant Notes:

- [Conversational interest favors cases likelier to shorten explanations](./conversational-interest-favors-cases-likelier-to-shorten-explanations.md) — mechanism: supplies one candidate account of why conversational surprise and argument sometimes flag prospective explanatory gains
- [Lightweight search control allocates further search without licensing adoption](./lightweight-search-control-does-not-license-adoption.md) — grounds: bounds conversationally elicited research taste to provisional search allocation before decisive evaluation
- [Open-ended improvement must allocate search before decisive evaluation is available](./open-ended-improvement-allocates-search-before-evaluation.md) — grounds: defines the pre-verification search-allocation problem that observation and problem taste address
- [Weakly discriminated qualities tend to be underselected](./weakly-discriminated-qualities-tend-to-be-underselected.md) — grounds: explains why explicit rubrics underselect faint prospective research promise when they fail to discriminate it reliably
- [A compact cue can activate a methodology already in model weights](./a-compact-cue-can-activate-a-methodology-already-in-model-weights.md) — mechanism: explains how a conversational frame could elicit weight-resident judgment without enumerating explicit taste rules
- [Natural-language project state may specialize weight-resident search heuristics](./natural-language-project-state-specializes-search-heuristics.md) — extends: supplies retained project stakes as a candidate way to test whether explicit framing narrows the local-versus-problem taste gap
- [Structured-prompt gains do not establish training-distribution selection](./structured-prompt-gains-do-not-establish-distribution-selection.md) — contrasts: separates cue effects from extra computation and required reasoning steps; here tests must also match permission to redirect the inquiry
- [Learning inside a fixed decomposition inherits its mistakes](./learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) — grounds: explains why optimization cannot correct a mistake when the needed change lies outside the permitted choices
- [Intent-framed delegation is a control regime; prompt length does not establish it](./intent-framed-delegation-is-a-control-regime-not-a-short-prompt.md) — extends: keeps a shared task purpose while extending executor latitude to redirecting which subquestion peers investigate next
- [Session history should not be the default next context](./session-history-should-not-be-the-default-next-context.md) — grounds: motivates selective handoff representations over default transcript replay when diagnosing stalled cross-session inquiry
- [A search controller is tested by what it brings to stronger evaluation](./a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) — enables: supplies the downstream candidate-yield criterion for comparing local and problem-level search control
