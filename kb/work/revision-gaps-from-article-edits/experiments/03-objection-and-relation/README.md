# Experiment 03: objection and relation criteria

## One gate or two?

**Decision: two gates**, not one:

1. [`unanswered-first-objection.md`](./unanswered-first-objection.md) (`semantic/unanswered-first-objection`) — local, per-section dialectical check.
2. [`unstated-claim-relation.md`](./unstated-claim-relation.md) (`structural/unstated-claim-relation`) — document-level architectural check across multiple main claims.

### Why two gates

- **Different scopes and applicability.** Most atomic `kb/theory/` notes make one main claim, so `unstated-claim-relation` is trivially N/A on them, whereas `unanswered-first-objection` applies to every claim-bearing note and article.
- **Opposite noise profiles.** Objection-hunting has high false-positive risk and needs strict brakes (first objection from the claim's own premises; prefer acknowledging as open over adding new argument). Claim-relation is near-binary on multi-claim pieces and rarely hallucinates defects. Combining them hides which half produces noise in replay experiments.
- **Overlap with `experiments/01-draft-gates/unsupplied-step.md`.** Item 4 of `prose/unsupplied-step` already asks "How do the claims relate?" Keeping `unstated-claim-relation` separate lets the workshop compare whether item 4 belongs inside `unsupplied-step` or as its own structural gate without contaminating the precision/recall of `unanswered-first-objection`.

## Strongest reason this gate would be noise in practice

**Reviewers are trained to be "helpful critics" and can always invent a plausible counter-question—even when a note is intentionally narrow or the objection is already handled in a linked note.**

Specifically, `semantic/unanswered-first-objection` risks turning into a scope-creep generator:

1. **Simulated scepticism has no natural stopping rule.** Given a prompt asking for "the first counter-question a sceptical reader would ask," an LLM reviewer feels pressure to find one rather than return PASS, especially on short, focused `kb/theory/` notes that deliberately isolate one mechanism and link out to caveats.
2. **Inflationary rewrites.** Even with a length rule preferring "acknowledge as open," downstream editors acting on WARN findings tend to bolt on defensive "Caveats" paragraphs, trading one flaw (omission) for another (`sentence/local-redundancy` and `complexity/could-be-a-paragraph`).

If `unanswered-first-objection` produces WARN on two or more of the three PASS controls in [`controls.md`](./controls.md), or if its findings mostly ask for caveats already carried by `## Scope` or a linked note, the gate is too noisy to ship as a standing catalog check and belongs only as an optional prompt for articles or ad hoc critique.
