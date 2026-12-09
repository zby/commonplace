# Consequences and migration map

This map lists what adopting [candidate-definition.md](./candidate-definition.md) changes in the library. It assumes the candidate's recommended open choices: form stays a field in the four-field record, execution governance lives in behavioral authority, `codification` narrows to moving content into `formal-symbolic` form, and the third governance regime is named *implementation-governed*.

Rewritten 2026-12-09 for the revised candidate (governance, graded opacity, form as the decomposition a notation supplies). Line numbers marked *checked* were matched against the working tree on that date by searching for the quoted phrase. Other line numbers are carried over from the earlier map and need checking before use.

The change touches about 25 existing files and adds up to three new ones. Do not apply it piecemeal: land the ADR and the Tier 1–3 edits together, so the root vocabulary in `AGENTS.md` never disagrees with the live theory hubs.

---

## New artifacts (up to 3)

1. **ADR 146, superseding or amending [ADR 124](../../reference/adr/124-retire-unique-operational-semantics-as-the-form-criterion.md).** If ADR 124 is fully superseded, move it to `kb/reference/adr/superseded/` under [ADR 145](../../reference/adr/145-superseded-adrs-move-to-adr-superseded.md) in a separate relocate commit.
   - *Keep from ADR 124:* retiring *"unique operational semantics"*; the distinction between formalizing one consumer and establishing a language's shared semantics; the separation of reference conformance, inspection cost, and task adequacy.
   - *Change:* form no longer depends on a consumption path or on reference adoption. Adopting a model package is a governance change. Opacity gains the decomposition approach and the question's tolerance as parameters, and non-opacity gains two grades.
2. **A definition of opacity** (`kb/theory/definitions/opacity.md`), if the operator takes open choice 6 in the candidate. It would carry: the definition relative to question, budget, tolerance and decomposition approach; exact and idealized non-opacity; the `opaque` to `black-box` bridge. Today this content is a subsection of `representational-form.md`.
3. **A theory note for the idealization claim**, written through `cp-skill-write`. Working claim: part-by-part reading of natural-language content is an idealization that holds for models honoring localized semantics, and semantic leakage attacks its non-interference half. It is an ideal-type claim, so it carries its adequacy record in the body. Sources already in the KB: [domain pricing routes an exception to idealization assessment but does not decide it](../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md), [LLM context is composed without scoping](../../theory/llm-context-is-composed-without-scoping.md), [context contamination operates below an agent's compliance reasoning](../../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md), and the [semantic leakage ingest](../../sources/semantic-leakage-lms-gonen.ingest.md).

---

## Tier 0: Root vocabulary (2 files)

1. **`AGENTS.md` vocabulary table.** The entries for `Addressable theory`, `Codification`, `Constraining`, and `Representational form` delegate to their definition files and need no link change. Decide whether to register *execution governance*, *exact non-opacity*, *idealized non-opacity*, and *localized semantics* as terms. The gloss *"prompt is a consumption path, not a fourth form"* stays true.
2. **[Addressability and block-and-interface decomposition](../../reference/vocabulary-unifications/addressability-and-block-and-interface-decomposition.md).** Its account that a prompt clause exposes a commitment "at a coarse semantic level" without exposing the realizing computation agrees with the candidate. Add the link to idealized non-opacity, and remove any assumption that a prompt under an adopted model is symbolic. The rule reserving *near-decomposability* for Simon's model stays.

---

## Tier 1: Registered definitions in `kb/theory/definitions/` (6 files)

1. **[representational-form.md](../../theory/definitions/representational-form.md)** — rewrite.
   - Replace the two-axis derivation table (lines 13–31) with the three forms as notations and the table of what each notation supplies: exact compositional meaning, conventional task-level meaning, or nothing above arithmetic.
   - Add the two separations: prompt from code (exact versus idealized warrant) and prompt from weights (localized semantics).
   - Remove path-relativity of form. Delete the corner cases at lines 52 and 58 (*checked*: *"a prompt under a pinned, adopted LLM is symbolic"*, *"those same weights are symbolic"*) and the misuse cases at lines 74–75 (*checked*). Replace them with two exclusions: execution by a runtime does not make weights `formal-symbolic`, and adopting a model package does not change a prompt's form.
   - Move the opacity subsection out to the opacity definition, or cut it to a pointer.
   - Rule on natural-language instructions followed exactly (the clerk, the human-approval step), which the current text classifies as symbolic. This is open choice 5.
2. **[codification.md](../../theory/definitions/codification.md)** — lines 2, 11, 23–27, 73 (*checked* for the adoption wording).
   - Narrow `codification` to moving a rule or operation into `formal-symbolic` form. State what the move buys: it replaces a judging or opaque consumer with a mechanical one, which moves the operation from idealized to exact non-opacity.
   - Remove "adopted model package" from the list of rule implementers (line 11). Reverse the misuse case at line 73, which currently insists that adopting a pinned model codifies.
3. **[constraining.md](../../theory/definitions/constraining.md)** — line 39 (*checked*). Remove "adopted model packages" from the codification list. Say that adopting a package fixes conformance without changing form.
4. **[addressable-theory.md](../../theory/definitions/addressable-theory.md)** — lines 29–36 and 46–51 (*checked*), line 107.
   - Replace *"It follows the localization axis"* with: addressability follows localized semantics, meaning something assigns the unit a meaning at the level of the change. Drop the sentence about parameters being addressed units under the runtime's path.
   - Rewrite lines 46–51: a prompt under an adopted model stays `natural-language` and separately editable; what an edit will do has no exact derivation and may have an idealized one.
5. **[behavioral-authority.md](../../theory/definitions/behavioral-authority.md)** — add execution governance (*interpreted*, *specification-governed*, *implementation-governed*) beside consumer, channel, and force. State that pinning a version is a precondition for implementation governance and not the same act.
6. **[program-refinement.md](../../theory/definitions/program-refinement.md)** — line 37 (*checked*) already says *"adopted package"* without calling the prompt symbolic. Link check only.

---

## Tier 2: Artifact-analysis and opacity hubs in `kb/theory/` (6 files)

1. **[symbolic-form-holds-consumers-to-a-semantic-reference.md](../../theory/symbolic-form-holds-consumers-to-a-semantic-reference.md)** — largest rewrite, with a retitle through `commonplace-relocate-note` in its own commit. The claim becomes one about governance: holding consumers to a reference fixes conformance, not adequacy and not form.
   - Keep the derivability criterion, the four-way taxonomy of open cases under C11, and the argument that formalizing a consumer is not a language's semantics.
   - Reframe every statement that adoption makes a prompt formal-symbolic (earlier map: lines 12, 67, 77–81, 100).
   - In the boundary table, drop the row *"tensor operand under the runtime's path"* (line 129, *checked*). Keep form fixed in the prompt rows and add a governance column (earlier map: rows 136, 144, 147).
2. **[symbolic-specification-does-not-guarantee-affordable-inspection.md](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md)** — becomes the opacity hub; retitle likely, since the claim now covers every mechanistically fixed artifact.
   - Add the decomposition approach as a parameter, and state scale, missing intermediate parts, and obfuscation as causes that the definition does not distinguish.
   - Rewrite the section *"Missing intermediate parts and the reference's form"* (line 34, *checked*). Drop the runtime-path versus interpreter-path account. Keep the stripped-binary versus trained-weights contrast only as a remark about which approach might succeed at a higher budget.
   - Add exact and idealized non-opacity and the routes table, unless they go to the new opacity definition.
3. **[axes-of-artifact-analysis.md](../../theory/axes-of-artifact-analysis.md)** — lines 36 and 37 (*checked*): remove *"A prompt is also formal-symbolic under a path that adopts a pinned model package"* and the sentence about the runtime executing the same parameters. Rewrite the justification of the form field (line 19 and lines 35–41): form says which decomposition comes with the notation; review evidence and invalidation follow from governance and opacity.
4. **[the-four-field-record-exposes-an-efficiency-security-and-sovereignty.md](../../theory/the-four-field-record-exposes-an-efficiency-security-and-sovereignty.md)** — line 14 (*checked*): delete or shorten the sentence that adoption *"also codifies it"*. Line 24 (*checked*): replace *"can be symbolic and opaque"* with a statement that a short prompt under an adopted model has fixed conformance and no exact derivation.
5. **[inspectable-artifact-not-supervision-defeats-the-blackbox-problem.md](../../theory/inspectable-artifact-not-supervision-defeats-the-blackbox-problem.md)** — line 20 (*checked*): replace *"becomes symbolic ... That codification can be opaque"* with the direct contrast. Extracting code gives an exact derivation; adopting a package for a prompt leaves an idealized one at best.
6. **[locating-an-intervention-point-does-not-establish-safe-repair.md](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md)** — line 17 (*checked*): drop *"under the interpreter path"*. Weights are `distributed-parametric` without qualification. Consider one sentence noting that a validated dictionary is a candidate for idealized non-opacity.

---

## Tier 3: Prompt-semantics cluster and tag heads (5 files and 1 brief)

1. **[prompting-changes-failure-diagnosis-with-the-semantic-reference.md](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md)** and its [brief](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.brief.md).
   - The brief may be amended only on explicit operator direction. Read it in full before editing the note.
   - The two-account diagnosis table stays. Lines 19 and 83 (*checked*) change from *"symbolic under that consumption path"* and codifying *"by adopting a consumer"* to placing a natural-language prompt under implementation governance.
2. **[english-can-approximate-a-model-defined-prompt-language.md](../../theory/english-can-approximate-a-model-defined-prompt-language.md)** — earlier map: lines 10, 28, 36. This note is the closest existing statement of idealized non-opacity. Connect its approximation claim to the adequacy record (declared use, omitted mechanisms, bound, dominance), or hand that to the new theory note and link.
3. **[programming-practices-for-prompts-need-question-specific-evidence.md](../../theory/programming-practices-for-prompts-need-question-specific-evidence.md)** — line 56 (*checked*): `codification` is extraction into code or a schema; adopting a package is a governance change.
4. **[prompt-semantics-README.md](../../tags/prompt-semantics-README.md)** and **[artifact-analysis-README.md](../../tags/artifact-analysis-README.md)** — update link titles and glosses for retitled Tier 2 notes, and list the new artifacts.

---

## Tier 4: Notes that drop an adoption caveat (6 files)

Each of these carries a clause added only to work around ADR 124. All six lines were *checked*.

1. **[llm-context-is-composed-without-scoping.md](../../theory/llm-context-is-composed-without-scoping.md)** — line 48: drop the sentence that a prompt *"can be symbolic ... without thereby acquiring scope"*. This note also gains a role: missing scope is one of the two omitted mechanisms in the idealization, so link it from the new theory note.
2. **[moving-the-interpretation-enforcement-boundary-requires-coverage.md](../../theory/moving-the-interpretation-enforcement-boundary-requires-coverage.md)** — line 14: drop the clause about *"every adopted prompt-language reference"*.
3. **[treat-continual-learning-as-representational-form-coevolution.md](../../theory/treat-continual-learning-as-representational-form-coevolution.md)** — line 40: drop *"including prompts under adopted model references"* from the symbolic bullet.
4. **[readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md](../../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md)** — line 18: replace *"symbolic but does not gain this route"* with a statement that adopting a package gives a prompt no formal rules.
5. **[codification-and-relaxing-navigate-the-bitter-lesson-boundary.md](../../theory/codification-and-relaxing-navigate-the-bitter-lesson-boundary.md)** — line 16: drop the detour beginning *"Adoption also codifies"*.
6. **[skills-derive-from-methodology.md](../../theory/skills-derive-from-methodology.md)** — line 53: replace *"Even a codified skill under an adopted model can be opaque"*. Under the candidate, a skill under an adopted model has an idealized derivation at best.

Also check [context-contamination-operates-below-an-agents-compliance-reasoning.md](../../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md) for a link to the new theory note, since the candidate gives leakage a second consequence: it prevents discharging the idealization part by part.

---

## Expected no-op: collections that already use the forms as notation

Carried over from the earlier map and not re-checked.

1. **`kb/agentic-system-analyses/` and `kb/agentic-systems/`.** The earlier map reports that `agentic-analysis-records.md` (lines 149–162) and `refresh-agent-memory-review-taxonomy.md` (line 90) already apply the three forms to notation and record model version pinning as a separate property. If so, no retained analysis needs a schema change.
2. **`kb/articles/` and general `kb/theory/` citers (about 35 files).** The earlier map reports these use the three form names in their ordinary senses. Run a search for *"adopted"* near *"symbolic"* at adoption time.
