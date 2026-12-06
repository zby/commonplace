---
description: "Proposal: keep bare mechanism explanatory, separate modular mechanisms from coupled ones, and introduce an interventional-contrast test for mechanism claims rather than defining mechanism via Pearl's atomic replacement"
type: theory/types/theory-proposal.md
traits: [has-comparison, has-external-sources]
---

# Mechanism, modular mechanisms, and interventional-contrast testing

This [theory proposal](./README.md) would add two rare compounds — *modular mechanism* and *interventional-contrast test* — while explicitly keeping bare *mechanism* in its ordinary explanatory sense rather than adopting Pearl's atomic-replacement formula as a registered definition. Adoption would add one or two definition notes under `kb/theory/definitions/`, update [borrowed-pattern transfer](../borrowed-patterns-transfer-only-over-shared-mechanism.md), [problem versus mechanism matches](../problem-matches-guide-method-search-mechanism-matches-bound-transfer.md), and [idealization adequacy](../domain-pricing-routes-an-exception-to-idealization-assessment.md) where they test mechanism claims, and leave `AGENTS.md` unchanged unless a compound becomes everyday vocabulary.

**Triggers.** Adopting *modular mechanism* is justified if repair, decomposition, and transfer notes repeatedly conflate separate editability, mechanism modularity, and bounded downstream impact after ordinary wording becomes too cumbersome to repeat ([minimum viable vocabulary](../minimum-viable-vocabulary-is-the-naming-set-that-most-reduces.md)). Adopting *interventional-contrast test* is justified if review passes on borrowed patterns or ideal-type adequacy records repeatedly pass verbal "mechanisms" that survive conceptual premise variation yet fail to name any target-side manipulation that could distinguish mechanism from analogy.

**Cost.** Adoption commits maintainers and writers to policing two new compounds, maintaining their definitions alongside existing review gates (`semantic/explanatory-reach`, `semantic/underspecified-assertions`) and experimental-contrast vocabulary ([experimental contrast](../an-experiment-identifies-only-the-contrast-it-actually-runs.md)), and guarding against rejecting genuinely coupled or bundle-grain mechanisms for failing a modularity test they do not claim to satisfy.

## Where Commonplace relies on "mechanism"

Commonplace uses bare "mechanism" across five live surfaces without a registered definition:

1. **Quality bar (`AGENTS.md`).** A design insight earns a note when its mechanism is understood; pattern recording without explanation stays in the log.
2. **Ideal-type adequacy records.** [Domain pricing and adequacy](../domain-pricing-routes-an-exception-to-idealization-assessment.md) and [ADR 066](../../reference/adr/066-claims-declare-modality-in-text-and-passes-repair-mode-mismatch.md) require naming an *omitted mechanism* — "what the exceptions are made of: molecular volume, intermolecular attraction, reflective class mutation" — as an attackable commitment in prose.
3. **Borrowed-pattern transfer.** [Borrowed patterns](../borrowed-patterns-transfer-only-over-shared-mechanism.md) and [problem versus mechanism matches](../problem-matches-guide-method-search-mechanism-matches-bound-transfer.md) bound transferred warrant to the layer where source and target share the operative mechanism and its premises.
4. **Review gates.** `semantic/underspecified-assertions` flags missing mechanisms when competing readings change truth conditions, evidence, or intervention; `semantic/explanatory-reach` uses premise variation to separate explanatory claims from adaptive summaries.
5. **Link vocabulary.** The `mechanism` footer label ([ADR 020](../../reference/adr/020-theoretical-default-contrasts-mechanism.md), [link vocabulary](../../reference/link-vocabulary.md)) marks an operational principle or machinery and is already flagged as pre-existing migration debt under [ADR 058](../../reference/adr/058-directional-identifiers-use-source-as-subject.md). This proposal does not govern link-label migration.

## Why Pearl's atomic-replacement formula fails as a definition of bare "mechanism"

In [Bareinboim et al.'s](../../sources/on-pearls-hierarchy-foundations-causal-inference.ingest.md) formalization of Pearl's structural causal models (SCMs), "performing an external intervention (or action) is modelled through the replacement of the original (natural) mechanisms associated with some variables X with a constant x, which is represented by the do-operator" ([Bareinboim et al.](../../sources/on-pearls-hierarchy-foundations-causal-inference.ingest.md), verbatim), under a modularity (missing-link) condition requiring that "after fixing the parents of a variable by intervention, the corresponding function should be insensitive to any other intervention elsewhere in the system. In words, the parents Pai interventionally shield Vi from interventions (do(X)) on other variables." ([Bareinboim et al.](../../sources/on-pearls-hierarchy-foundations-causal-inference.ingest.md), verbatim).

Inverting that formal semantics into Commonplace's general definition — *"a mechanism is what an intervention replaces while the rest stays unchanged"* — fails three standing constraints:

- **It excludes coupled mechanisms that the KB's own witnesses depend on.** In [three-way LLM diagnosis](../llm-output-deviation-requires-three-way-diagnosis.md), a schema written to narrow the valid set `V` simultaneously steers the interpreter distribution `D`; the three relations are distinct but not independent knobs. In [locating an intervention point does not establish safe repair](../locating-an-intervention-point-does-not-establish-safe-repair.md), the explicit equations `x = y + 1` and `y = 2x` are separately editable yet mutually coupled. Many omitted mechanisms in ideal-type adequacy records (molecular attraction, cross-cutting prompt drift) are precisely couplings that cannot be replaced while leaving every other rule intact.
- **It is circular and smuggles in modularity as an unhedged borrowed hypothesis.** In SCM semantics, atomic intervention is defined *in terms of* replacing one mechanism while keeping others invariant, and modularity is an explicit structural assumption rather than a truth about every causal process. Defining bare "mechanism" by surgical replaceability instantiates the unhedged counterpart of [a borrowed term's built-in hedge belongs in explicit claim conditions](../a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md) (its first open question): importing a theorem-bound formal term whose source assumption (interventional shielding) stays behind.
- **It creates a write-time vocabulary collision.** Under [Commonplace's anti-essentialist naming stance](../../reference/epistemic-stance.md) and [write-time vocabulary collision prevention](../vocabulary-collisions-prevented-at-write-time-not-read-time.md), no unqualified word should carry two load-bearing senses across co-loadable artifacts. Bare "mechanism" is pervasive across theory, reference, and system-analysis docs in its ordinary explanatory sense; capturing the bare word for Pearl's narrow modular sense would break existing prose rather than clarify it.

## Proposed distinctions and operational test

Instead of redefining bare "mechanism," this proposal separates three concepts and proposes one empirical test:

1. **Explanatory mechanism (unregistered bare word, kept as ordinary language).** The operating causal or structural process, constraint, or coupling that produces an effect, pattern, or exception — whether modular or coupled.
2. **Modular mechanism (proposed rare compound).** A mechanism satisfying Pearl's interventional shielding condition: an external intervention can replace or modify its operative rule while leaving the other mechanisms' rules intact. Separate from both *separate editability* (addressability) and *bounded downstream impact* (even a modular replacement still propagates through downstream dependents).
3. **Interventional-contrast test (proposed rare compound and diagnostic test).** A target-side test for whether a claimed mechanism is substantive rather than a verbal restatement or surface analogy: name a feasible contrast at the target that varies or disables the claimed mechanism while holding surface form constant — or state explicitly that only a bundle contrast is feasible, bounding attribution to that bundle under [an experiment identifies only the contrast it actually runs](../an-experiment-identifies-only-the-contrast-it-actually-runs.md).

## How this differs from existing Commonplace tests

Commonplace already ships three mechanisms for disciplining explanatory claims; this proposal must justify any addition against them:

| Check | What it varies or inspects | What it catches | What it leaves open |
|---|---|---|---|
| **Conceptual premise variation** ([explanatory-reach](../first-principles-reasoning-selects-for-explanatory-reach-over.md), `semantic/explanatory-reach`) | A premise inside the explanation itself | Decorative stories where premises move while the conclusion stays rhetorically intact | Whether the named premise corresponds to a manipulable target factor rather than an untested analogy |
| **Underspecification materiality** (`semantic/underspecified-assertions`) | Competing readings of the claim text | Omitted mechanism details when rival readings change truth conditions, evidence, or action | Whether a clearly stated mechanism has an identifiable empirical contrast |
| **Experimental contrast & grain** ([experimental contrast](../an-experiment-identifies-only-the-contrast-it-actually-runs.md)) | Treatment vs. comparison arms of a run experiment | Over-attribution from missing comparisons, bundle contrasts, or unrun nearby treatments | Prospective discipline when authoring a borrowed-pattern transfer or ideal-type adequacy record before an experiment runs |
| **Proposed interventional-contrast test** | A specified target manipulation varying the claimed mechanism against fixed surface form | Analogy wearing the costume of shared mechanism, and untestable "omitted mechanisms" in adequacy records | Does not prove modularity or replace running the experiment; still bounded by contrast validity |

As [systematic prompt variation serves verification and diagnosis, not explanatory-reach testing](../systematic-prompt-variation-serves-verification-and-diagnosis-not.md) establishes, varying a claim's premises tests the explanation while perturbing the system tests target behavior. The proposed interventional-contrast test sits on the bridge between them: it asks what target-side contrast the claimed mechanism predicts will change behavior, while remaining honest about bundle grain when atomic isolation is unavailable.

## Adoption paths and deferred literature

The two compounds are independent and admit partial adoption:

- **Adopt neither yet (current default).** Use plain wording (*interventional shielding*, *coupled vs. modular mechanism*, *target-side contrast varying the mechanism*) until recurring collisions or repeated review failures meet a trigger above.
- **Adopt *modular mechanism* alone** if repair and decomposition notes need a compact handle separating editability, mechanism modularity, and downstream impact.
- **Adopt *interventional-contrast test* alone** if transfer and ideal-type reviews repeatedly accept verbal mechanism claims that survive conceptual premise variation.

If Commonplace later requires a graded, DAG-free formalization of causal invariance and causal-explanation grain for natural-language claims (beyond Pearl's modular SCMs), James Woodward's interventionist account of invariance under intervention and proportionality is the candidate external literature to inspect — deferred until an adoption trigger arrives.

## Scope

- Governs transferable theoretical vocabulary only; does not change `kb/reference/` architectural uses of "mechanism" or the pending migration of the `mechanism` link label under [ADR 058](../../reference/adr/058-directional-identifiers-use-source-as-subject.md).
- Does not require every real mechanism to be modular or atomically isolable; where only a bundle contrast is feasible, the test requires stating that bundle bound rather than pretending to atomic isolation.

---

Relevant Notes:

- [A borrowed pattern transfers only as far as source and target share a mechanism](../borrowed-patterns-transfer-only-over-shared-mechanism.md) — extends: one of the main surfaces relying on bare "mechanism" that an interventional-contrast test would sharpen
- [Problem matches guide method search; mechanism matches bound transfer](../problem-matches-guide-method-search-mechanism-matches-bound-transfer.md) — extends: distinguishes problem, causal-origin, and mechanism matches and flags composition interaction checks
- [Domain pricing routes an exception to idealization assessment but does not decide it](../domain-pricing-routes-an-exception-to-idealization-assessment.md) — grounds: defines the ideal-type adequacy record's omitted-mechanism commitment, including non-modular cases
- [First-principles reasoning selects for explanatory-reach over adaptive fit](../first-principles-reasoning-selects-for-explanatory-reach-over.md) — contrasts: conceptual premise variation on the explanation against empirical interventional-contrast testing on the target
- [Systematic prompt variation serves verification and diagnosis, not explanatory-reach testing](../systematic-prompt-variation-serves-verification-and-diagnosis-not.md) — grounds: separates conceptual premise variation from empirical system perturbation
- [An experiment identifies only the contrast it actually runs](../an-experiment-identifies-only-the-contrast-it-actually-runs.md) — grounds: supplies the experimental-contrast and treatment-grain vocabulary bounding any interventional-contrast test
- [Locating an intervention point does not establish safe repair](../locating-an-intervention-point-does-not-establish-safe-repair.md) — evidenced-by: qualifying witness (`x = y + 1`, `y = 2x`) showing editability without modular interventional consequences
- [LLM output deviation requires three-way diagnosis because remedies target different relations](../llm-output-deviation-requires-three-way-diagnosis.md) — evidenced-by: qualifying witness showing non-modular coupling between specification narrowing and interpreter steering
- [A borrowed term's built-in hedge belongs in explicit claim conditions when its measure stays behind](../a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md) — grounds: provides the borrowed-term precedent and the unhedged theorem-hypothesis open question that Pearl's modular mechanism instantiates
- [Load-bearing vocabulary collisions should be prevented or visibly scoped at write time](../vocabulary-collisions-prevented-at-write-time-not-read-time.md) — grounds: rules out capturing bare "mechanism" for a narrow formal sense across co-loadable artifacts
- [Minimum viable vocabulary is the naming set that most reduces extraction cost for a bounded observer](../minimum-viable-vocabulary-is-the-naming-set-that-most-reduces.md) — grounds: sets the adoption threshold for coining new compounds versus keeping plain wording
- [Causal layer and claim modality jointly determine which tests bear](../causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md) — contrasts: separates causal-layer test eligibility from this proposal's mechanism-modularity and interventional-contrast distinctions
- [Epistemic stance](../../reference/epistemic-stance.md) — see-also: anti-essentialist naming commitment guiding this proposal
- [020-Theoretical-default additions (contrasts, mechanism)](../../reference/adr/020-theoretical-default-contrasts-mechanism.md) — see-also: current registered link-label meaning for `mechanism`
- [058-Directional identifiers use the source as subject](../../reference/adr/058-directional-identifiers-use-source-as-subject.md) — see-also: marks the `mechanism` link label as pre-existing migration debt
- [On Pearl’s Hierarchy and the Foundations of Causal Inference](../../sources/on-pearls-hierarchy-foundations-causal-inference.ingest.md) — abstracted-from: supplies Pearl's do-operator mechanism-replacement semantics and modularity (interventional shielding) condition
