---
description: "Eleven boundary cases run against the self-improving-system definition — each classifies by the stated criteria alone; the stress they apply falls on boundary declaration, not on the membership clauses"
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [self-improving-systems, improvement-loop, reflection, learning-theory]
---

# The self-improving-system definition classifies its boundary cases without ad hoc exceptions

An explication earns its keep by classifying the cases that motivated it *and* the cases built to break it. This note runs eleven boundary cases against the [self-improving system](./definitions/self-improving-system.md) definition — operative change to the system's own [behavior-determining organization](./definitions/behavior-determining-organization.md), causally responsive to [evidence bearing on an improvement objective](./definitions/evidence-bearing-on-an-improvement-objective.md) — asking six questions of each: is there [operative](./definitions/operative-change.md) self-change; what is the objective; what evidence affects the change; is the pathway reflective; what determines each update; and is it improvement-directed or demonstrably improving.

## The cases

| Case | Operative self-change? | Objective | Evidence | Reflective? | Mechanism | Directed or effective? |
|---|---|---|---|---|---|---|
| Gradient-based learning (model fine-tuned on its own deployment data) | Yes — weights persist and govern inference | Loss function | Gradients of the loss | No | Direct update, for unconditional steps | Directed; effectiveness rests on a stated outcome measure, e.g. held-out generalization |
| Adaptive control (self-tuning regulator, model-reference adaptive control) | Yes — controller gains persist and govern subsequent control | Tracking / reference-model error | Error signal | No | Direct update | Directed; effectiveness depends on achieved control performance under the relevant operating conditions |
| Evolution strategy that keeps only selected survivors | Yes — surviving parameter vectors persist across generations, and across tasks when later work uses them | Fitness function (explicit) | Measured fitness | No | Generate-and-test learning. A strategy that folds every scored perturbation into one weighted update rejects nothing and is a direct update | Directed; selection pressure is part of the mechanism, not evidence that improvement occurred |
| Biological lineage under natural selection | Yes — the heritable variant pool persists across generations | Viability and reproductive success (implicit) | Differential survival and reproduction | No | Direct update for graded frequency change among variants that persist. For the establishment and loss of variants, [plausibly generate-and-test learning](./generate-and-test-learning-turns-on-rejection-not-covariance.md), still open | Directed; selection pressure is part of the mechanism, not evidence that improvement occurred |
| Code-generating, test-running agent patching **its own** harness, skills, or tools | Yes — the patched code is the system's own substrate | Test suite plus review criteria | Test results, trace evidence | Yes | Generate-and-test learning | Directed; passing the oracle establishes what it warrants, not net improvement beyond its coverage |
| The same agent writing code for an **external** product | No — the diff is a work product | (Product quality — not a self-objective) | Test results | — | — | Out of category: nothing lands in the system's own organization |
| System that only improves the current answer (self-refine, best-of-n) | No — the answer is a work product. Within the episode a kept draft is the material being revised, not organization; across episodes nothing survives | Answer quality | Critique, scores | — | — | Out of category, despite generating and testing candidates |
| System that updates persistent memory (lessons, notes loaded by later runs) | Yes — memory is retained organization, if later runs load it | The selection criterion (what is worth keeping) | Traces, failures, outcomes | Yes — the memory is read as guidance | Unconditional append (direct only if evidence determines what is written) or generate-and-test learning (curated), both occur | Directed; effective only if retrieval and consumption actually happen |
| Ordinary software maintained by humans | Yes — the codebase is the organization, humans inside the declared boundary | Maintainer standards, tests, review criteria | Bug reports, tests, judgment | Yes | Generate-and-test learning | Directed; human-inclusive and fully un-autonomous |
| Accidental self-modification (bit flip, config corruption that happens to help) | Change, yes — but responsive to no evidence | None | None | — | — | Out of category, even when the outcome is an improvement |
| Change responsive to a bad or misaligned objective | Yes | The operative criterion, faithfully applied | Whatever that criterion emits | Either | Either | Fully directed, and possibly effective, under the operative objective; harmful under the intended one — two indices, and the separation absorbs both |

## What the cases stress

**The membership clauses hold without exceptions.** Every exclusion above falls out of a stated clause — work products and episode state fail the organization test; accident fails evidence-responsiveness — and every inclusion needs no stretching: the gateless cases (gradient, adaptive control) enter through direct determination, exactly what the second revision of the definition was for.

**The stress falls on boundary declaration.** Two cases classify differently depending on where the boundary is drawn. A model fine-tuned by an external training pipeline is being improved, not self-improving; declare the pipeline inside the boundary and the composite self-improves. Both evolutionary rows describe self-improvement of a *lineage or population*, not of any individual organism or parameter vector. Neither needs a new clause — but both show that membership, like the autonomy grading, is read against a declared boundary, and the definition should say so once rather than leave it implicit.

**Directed and effective come apart in every row.** No entry in the last column follows from membership: evidence-responsiveness makes a case improvement-directed, and effectiveness is a separate reading under a stated measure and conditions — established, not established, local only, or failed. The bad-objective row is the limiting demonstration, and it adds a second lesson: "bad," "harmful," and "improving" are themselves indexed, so a row with two objectives in play has to name which one each verdict is read against, [since self-improvement is relative to a declared objective](./self-improvement-is-relative-to-a-declared-objective.md). The softer inclusions carry the same structure.

**Architecture without self-directedness is the instructive exclusion.** The answer-refinement case generates candidates and tests them, and is still not a self-improving system, because everything it improves is a work product. Best-of-n is plain generate and test: it retains nothing. Self-refine builds on its kept draft, which is generate-and-test learning within the episode only, and only if a revision can be refused. Retention of a draft over the run is enough for that term. It is not a change to [behavior-determining organization](./definitions/behavior-determining-organization.md), because the draft is what the rounds work on and does not shape how the system handles later inputs. The test detects the *mechanism*; only the organization clause decides *membership*. This is the cleanest demonstration that the two questions are independent.

**Memory systems fill the rare cell.** The unconditional-append memory agent is reflective *and* gateless (direct when evidence determines what is written) — evidence writes straight into the most readable substrate there is — occupying the corner of the [two-dimensions crossing](./definitions/self-improving-system.md) that neither the parametric nor the gated tradition covers. Its known failure mode is not the write but the read: memory that nothing loads is not operative, [because a retrieval miss breaks the affected reflective path](./a-retrieval-miss-is-a-local-reflective-path-failure.md).

## Open Questions

- Whether the biological-lineage row should be developed, or whether population-level improvement should stay a marked analogy at the category's edge. The row now limits the candidate reading to the establishment and loss of variants.
- Whether "improves the current answer" and "updates persistent memory" have a principled midpoint — episode-scoped organization (a revised plan governing the rest of a long deployment) that the declared-horizon reading of [operative change](./definitions/operative-change.md) admits.

---

Relevant Notes:

- [Self-improving system](./definitions/self-improving-system.md) — grounds: the definition under test, whose clauses each exclusion and inclusion traces to
- [Behavior-determining organization](./definitions/behavior-determining-organization.md) — grounds: the clause doing most of the excluding — work products and episode state fall here
- [Operative change](./definitions/operative-change.md) — grounds: the horizon-relative persistence-plus-authority clause
- [Evidence bearing on an improvement objective](./definitions/evidence-bearing-on-an-improvement-objective.md) — grounds: the clause that excludes accident and admits gateless adaptation
- [Generate-and-test learning requires search, evaluation, and operative retention](./generate-and-test-learning-requires-search-evaluation-and-retention.md) — contrasts: the generating and testing that the answer-refinement case has without retention beyond the episode
- [A retrieval miss is a local reflective-path failure](./a-retrieval-miss-is-a-local-reflective-path-failure.md) — extends: why the memory-updating case's local weak point is consumption, not capture
