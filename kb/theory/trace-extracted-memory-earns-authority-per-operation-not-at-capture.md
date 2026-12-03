---
description: "Trace memories begin as records; verification, abstraction, and consultation earn authority under progressively harder oracles, while unverified stores accumulate guesses presented as knowledge"
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [agent-memory, learning-theory, context-engineering, failure-modes]
---

# Trace-extracted memory earns authority per operation, not at capture

A memory derived from a trace does not arrive as knowledge. It arrives as a record of something that happened, and the weight a future reader should give it — its **epistemic authority** — is earned through operations performed after capture. Each operation, when it succeeds, licenses a stronger reading of the artifact: a documented failure licenses only "watch for this," a verified diagnosis licenses "this is what was wrong," an abstracted rule licenses "do this by default." Capture grants none of these. A store that treats captured records as knowledge has skipped the earning.

## A witness ladder

The claim does not depend on any particular factoring of the operations, but exhibiting one shows the maturation path can be made explicit. One ladder that works:

1. **Fail** — document the failure. A correction, error, retry, or weakened guarantee is captured as a candidate. The artifact's claim is only "this happened."
2. **Investigate** — understand why it happened. The candidate gains a diagnosis: a causal story for the failure.
3. **Verify** — turn the diagnosis into a checked fact. The causal story is tested against evidence — a reproduction, a passing fix, a confirming run — so the claim becomes "this is true," not "this is plausible."
4. **Abstract** — generalize the verified fact into a bounded rule. The checked case, with a stated boundary and mechanism, becomes a transferable claim covering a class of situations. [Abstracting an experience requires stating where the lesson stops](./abstract-an-experience-only-when-you-can-state-the-boundary.md).
5. **Consult** — read the rule instead of re-deriving it. The rule is routed into future contexts so the system applies it without re-running the investigation.

The rung boundaries are free choices — investigate and verify could merge, abstract could split further — and nothing below depends on there being five. What the argument does depend on: verification is a distinct operation from capture, generalization is distinct from verification, and a rule pays off only when read back. Any factoring that preserves those distinctions is an equally good witness.

## The operations have different oracles

The ladder is not one process with intermediate save points; each rung is a different kind of work against a different oracle. Documenting a failure needs only a signal that something went wrong. Investigation needs reasoning over the trace. Verification needs an oracle that can discriminate a correct diagnosis from a plausible-but-wrong one. Abstraction needs judgment about which features of the case generalize. Consultation needs routing machinery that delivers the rule at the moment it applies.

Because the oracles differ in strength, the rungs differ in tractability. The fail rung is cheap and its signal quality is well understood: [trace extraction must respect signal quality](../notes/checklist-for-agentic-memory-systems.md#use-trace-extraction-as-meta-learning), and the candidate-status, confidence, and source-pointer fields it prescribes are exactly the markers that keep a rung-1 artifact from being read as a rung-4 rule. Verify and abstract are where oracles get hard — the same place [automating KB learning stalls](./questions/what-gaps-remain-in-our-learning-loop.md): generation is easy, evaluation is the bottleneck.

## Attribution can route verification but cannot complete it

The investigate rung can itself be staged. Trace evidence can nominate where to look without proving that the nominated source is wrong. In [TRACE](../sources/trace-trajectory-attribution-for-automated-context-engineering.ingest.md), the discrepancy between a user's correction and the agent's response becomes a loss signal, then the Root Cause agent reads the execution trace in reverse to nominate candidate fault sources while deferring inspection of the underlying context files to the Recommender. The Recommender treats that output as a hypothesis, reads and cross-checks implicated context against authoritative sources, may confirm, refine, expand, or override the attribution, and emits a CRUD recommendation for human review. This is a bounded architecture evaluated on synthetic traces that expose chain-of-thought, tool calls, and tool outputs.

Those stages consume different evidence. The execution trace supports a candidate causal story. Source inspection tests whether the relevant content exists, was accessible, is correct, and is consistent with its authorities. Neither establishes that the proposed change repairs behavior. In TRACE's synthetic evaluation, “fix effectiveness” is the fraction of traces whose recommendation matches both the ground-truth CRUD operation and target path; the metric evaluates recommendation correctness rather than observed behavior after applying a change. The proposed architecture says approved fixes are applied, but the reported metric contains no application, task rerun, or post-change behavioral outcome. On this ladder, the experiment evaluates investigation through proposal, not the verify rung.

The reusable design is therefore the evidence transition, not TRACE's exact three-agent topology or its reliance on chain-of-thought. A Commonplace-style loop can start from explicit corrections, tool calls, artifact reads, and diffs; use attribution to create a low-authority maintenance candidate; inspect the authoritative artifact in a separate pass; and reserve stronger authority for an accepted edit plus outcome evidence. This preserves the paper's useful separation even when hidden reasoning is unavailable or cannot serve as faithful process evidence.

## Stalling early accumulates guesses that masquerade as knowledge

A store that captures failures and diagnoses but never verifies or abstracts fills with rung-1 and rung-2 artifacts that *look* like knowledge. An unverified diagnosis is a guess with a confident tone. If nothing in the store's format or review process records which rung an artifact has reached, readers grant rung-4 authority to rung-2 content, and the store's apparent knowledge outruns its actual knowledge.

One candidate measure: **verification coverage** — the fraction of stored claims that have been checked rather than merely asserted. A store with high capture volume and low verification coverage is accumulating guesses, and the measure makes that legible without a per-claim audit.

## The consult rung is contextual activation

Reaching the top rung means the rule is *read instead of re-derived* — and a rule that sits in storage unread has not reached it. Climbing to "abstracted" is necessary but not sufficient, because [knowledge storage does not imply contextual activation](./knowledge-storage-does-not-imply-contextual-activation.md). The consult rung is precisely the activation step: the rule must be routed into the context where it applies and actually change what the agent does. An abstracted-but-never-activated rule is the storage-to-context failure described there, one rung short of paying off.

## Full automation is not required

The ladder describes maturation, not an automation target. Where the oracle is strong — a failure with a natural verifier such as a reproducing test or a passing fix — the climb from fail through verify can be automated. Where it is weak — verify and abstract for judgment-heavy claims — full automation is out of reach for the same reason [automating KB learning is an open problem](./questions/what-gaps-remain-in-our-learning-loop.md): the mutations lack oracles we can manufacture. A human-directed loop with automated parts is therefore a valid operating point, not a degraded one: automate the rungs that have oracles (capture, signal classification, codifiable checks), route the rest to human or agent review. The question is only which rungs the system can climb unattended.

## Boundary: epistemic maturity versus structural refinement

This is the epistemic axis. The related-but-distinct axis is structural: the [wikiwiki principle](./wikiwiki-principle-lowest-friction-capture-then-progressive-refinement.md)'s text→note→structured-claim ladder lowers *capture friction* and adds structure in place. The two are orthogonal. The wikiwiki ladder asks "how much structure has this artifact grown?"; this one asks "how much has its claim been earned?" A structurally complete `structured-claim` can sit at the fail rung — well-formatted, unverified — and a rung-3 verified fact can still be a bare `text` capture. Confusing the two lets formatting pass for authority.

The [change that survives across sessions](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) is not the capture of a trace alone. It is the later decision to consult a rule derived from that trace.

## Open Questions

- Origin is a paraphrased tweet (URL not captured) observing that models exit the maturation path at different stages. The model-capability-determines-exit-stage framing is excluded as too liquid; if the source is captured it belongs as an `abstracted-from` edge to a source snapshot, not in the claim.
- Is verification coverage measurable in practice, or does "verified" itself need gradations (reproduced once vs. survived repeated reuse)?
- Do the middle operations collapse for some claim types — e.g. preferences, where there is no diagnosis to verify, only an accumulation of accept/reject events?

---

Relevant Notes:

- [knowledge storage does not imply contextual activation](./knowledge-storage-does-not-imply-contextual-activation.md) — extends: the consult rung is the activation step; an abstracted rule that is never read back is one rung short of payoff
- [Use trace extraction as meta-learning](../notes/checklist-for-agentic-memory-systems.md#use-trace-extraction-as-meta-learning) — grounds: the fail rung's signal-quality distinctions and candidate-status fields keep early-rung artifacts from being read as mature rules
- [automating KB learning is an open problem](./questions/what-gaps-remain-in-our-learning-loop.md) — grounds: the verify and abstract rungs are where oracles get hard, so full automation of the climb is out of reach for judgment-heavy claims
- [abstract an experience into a lesson only when you can state where the lesson stops](./abstract-an-experience-only-when-you-can-state-the-boundary.md) — mechanism: the abstract rung generalizes a verified case into a bounded lesson
- [Deployed systems can learn from feedback with fixed model weights](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) — extends: shows why keeping a trace and using a rule derived from it are distinct steps
- [the wikiwiki principle: lowest-friction capture, then progressive refinement](./wikiwiki-principle-lowest-friction-capture-then-progressive-refinement.md) — contrasts: structural-refinement ladder (capture friction, structure-in-place) is the orthogonal axis to this epistemic-maturity ladder
