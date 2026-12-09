---
description: "Candidate common account of addressable theory and block-and-interface decomposition, with counterexamples, revision-side distinctions, and tests for deciding whether both concepts unify."
type: types/note.md
---

# Addressability and block-and-interface decomposition

**Status:** candidate. **Recorded:** 2026-11-03, operator discussion of prompt
semantics following the opacity coherence audit.

**Terms and homes.** [Addressable theory](../../theory/definitions/addressable-theory.md)
exposes assumptions, scope conditions and parts for individual inspection and
revision. Its definition states them as the parts of a
[recursive decomposition](../../theory/definitions/recursive-decomposition.md)
and requires no composition rules or interfaces; whether that decomposition
is a block-and-interface one is the open question here. The local-inspection conjecture ([Pre-inspection dependency structure is conjectured to predict where local reading is accurate](../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md))
states its local structural condition as a **block-and-interface decomposition**
whose pre-inspection dependencies route through named interfaces with accurate
summaries, with plain decomposability as the empty-interface special case
(see [a borrowed term's built-in hedge belongs in explicit claim conditions when its measure stays behind](../../theory/a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md)).

**Proposed unification.** Both may express one organization into meaningful
parts with manageable interactions, used for different goals. Addressability
uses it for targeted criticism and revision; the block-and-interface conjecture
uses it for understanding behavior locally. At a coarse semantic level, a prompt clause can expose
a commitment such as target language without exposing the model computation
that realizes it. Its usefulness for both goals depends on how well that
description captures the relevant interactions.

**Distinctions still to test.** The current minimum for addressability is
weaker than this common account: separately identifiable and editable
commitments can remain strongly coupled, and the definition already separates
locating a candidate from bounding a repair's effects. On the revision side,
three distinct conditions must not be conflated: (1) **separate editability**
(locating and modifying one unit individually), (2) **mechanism modularity** in
Pearl's sense, where replacing one unit's rule leaves other units' rules intact
— "after fixing the parents of a variable by intervention, the corresponding
function should be insensitive to any other intervention elsewhere in the
system. In words, the parents Pai interventionally shield Vi from interventions
(do(X)) on other variables."
([Bareinboim et al.](../../sources/on-pearls-hierarchy-foundations-causal-inference.ingest.md),
verbatim) — and (3) **bounded downstream impact**, because even a modular
replacement still propagates through downstream dependents and can break
required invariants outside the edited unit. On the inspection side, a system
may have a block-and-interface decomposition that an agent cannot access or
does not know, and accurate local reading additionally requires pre-inspection
dependency routing and verified interface summaries that addressability alone
does not supply. Determine whether these are different grades or access
conditions of one property, or differences that require separate concepts. Compare the same
semantic level, consumer, question and tolerance; editable text and isolated
parameter blocks are not interchangeable tests.

The [JSON/exception case](../../theory/clear-instructions-can-compose-into-an-unsettled-contract.md)
is a constructed test: the clauses are separately editable, but their combined
obligations are unsettled until scope and exception handling are specified.
It shows that separate editability does not establish a usable semantic
decomposition. It does not show that no decomposition is possible, or that
behavior under an adopted package has strong cross-part interactions; those
are further questions.

**Decision for new text.** Keep [addressable theory](../../theory/definitions/addressable-theory.md)
as the registered term and definition. Reserve `near-decomposability` for
attributing Herbert Simon's dynamic-systems model; state local artifact
conditions explicitly as plain decomposability or block-and-interface
decomposition rather than adopting `near-decomposability` as local vocabulary.
Do not infer mechanism modularity or bounded downstream impact from separate
editability, do not infer bounded downstream impact from mechanism modularity
alone, and do not infer absence of semantic addressability from absence of
separately located parameter blocks.
Treat the common account as a candidate, not an adopted synonym relation.

**Resolution test.** Explain both useful local revision and useful local
inspection through the proposed common organization, accounting for both
pre-inspection interface summaries (inspection) and the editability /
mechanism-modularity / bounded-downstream-impact separation (revision). Check
the account against a prompt's coarse semantic clauses, [explicit but coupled equations](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md),
and a decomposition unavailable to the inspecting agent. State what would
change in the current definition of addressability if the common account were
adopted, and which distinctions writers would still need. The existing
[matching and bounded-impact account](../../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md)
is a comparison target: determine whether it supplies the missing conditions
or establishes a substantive separation. For the unadopted vocabulary question
around mechanism modularity itself, see the open
[mechanism-modularity proposal](../../theory/proposals/mechanism-modularity-and-interventional-contrast-testing.md).
