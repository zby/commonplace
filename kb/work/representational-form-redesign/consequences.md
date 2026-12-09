# Consequences and migration map

This inventory maps what changes across the KB when adopting the locked-in [candidate-definition.md](./candidate-definition.md) (implementing all five operator decisions of 2026-12-09: one new technical term (recursive decomposition); keeping `representational form` in the four-field record as the decomposition a notation supplies; reserving `codification` for moving content into `formal-symbolic` form, with frozen-consumer adoption described by *adopting a model package*; keeping clerk prose `natural-language` under a `specification` reference while workflow approval steps stay `formal-symbolic` with external selection; and folding the consumer-class and semantic-leakage argument into `english-can-approximate-a-model-defined-prompt-language.md`).

**Vocabulary used below.** One new technical term, **recursive decomposition** (split a system into parts with rules, down to atoms whose rules fit the budget), with **exact** and **idealized** warrants; *decomposition* alone means this. The operator revised "no new vocabulary" to this on 2026-12-09. The **governing reference** takes three values: none (interpreted), a specification, or an adopted implementation; *reference-governed* covers the last two. It stays in `representational-form.md` as its own question and no longer determines form. **Opaque** keeps one meaning, and the form definition gains one sub-term: **idealized decomposition**, contrasted with **exact decomposition**. **Localized** and **the localized forms** are kept.

The migration touches **28 durable files** (plus 1 ADR) while leaving **~45+ general `representational-form.md` citers and all retained `kb/agentic-system-analyses/` system records valid without edits**.

Do not apply these piecemeal: land the ADR and Tier 1–3 library edits together so active root vocabulary in `AGENTS.md` never disagrees with live theory hubs.

---

## Tier 0: ADR and root vocabulary governance (3 files)

1. **New ADR superseding (or amending) [ADR 124](../../reference/adr/124-retire-unique-operational-semantics-as-the-form-criterion.md)** (`kb/reference/adr/146-...md`; relocate `124` to `kb/reference/adr/superseded/` under [ADR 145](../../reference/adr/145-superseded-adrs-move-to-adr-superseded.md) in a separate relocate commit if fully superseded):
   - *Keep from ADR 124:* retirement of *"unique operational semantics"*; distinction between formalizing one consumer and establishing shared language semantics; separation of reference conformance, inspection opacity, and task adequacy; separation of version pinning from adopting a package as a conformance reference.
   - *Change from ADR 124:* define `representational form` (`formal-symbolic` / `symbolic`, `natural-language`, `distributed-parametric`) as the decomposition a notation supplies before inspection work (ruling out reclassifying GPU weights or adopted-package prompts as `formal-symbolic`); stop determining form by the governing reference, which stays as a separate question with three values (none, a specification, an adopted implementation); introduce **recursive decomposition** with **exact** and **idealized** warrants (grounded in ideal-type pricing and semantic-leakage bounds) while keeping one meaning for `opaque`; reserve `codification` for moving an operation into `formal-symbolic` form.
2. **`AGENTS.md` (Vocabulary table, lines 74–95):**
   - Existing table entries (`Addressable theory`, `Codification`, `Constraining`, `Representational form`) already delegate to `kb/theory/definitions/*.md` and keep `"prompt is a consumption path, not a fourth form"`. Decide at ADR landing whether `Recursive decomposition` gets a dedicated row pointing to `representational-form.md` (or is listed inside the `Representational form` row's gloss).
3. **[Addressability and block-and-interface decomposition](../../reference/vocabulary-unifications/addressability-and-block-and-interface-decomposition.md):**
   - Update lines 22–25 and 47–48 to align with the shifted meaning of **localized** (separating a unit having a meaning assigned by a reference from bounded interference, which an idealized decomposition needs) and drop any residual assumption that adopted prompts are `formal-symbolic`.

---

## Tier 1: Registered definitions in `kb/theory/definitions/` (5 files)

1. **[representational-form.md](../../theory/definitions/representational-form.md)** *(major simplification)*:
   - Replace the path-relative `localization × held-to-reference` derivation (lines 13–31) with **notation-supplied decomposition**: `formal-symbolic` (explicit syntax and composition rules at the notation's level), `natural-language` (conventional task-level meaning per unit), and `distributed-parametric` (numerical parameters supplying no unit decomposition above arithmetic).
   - State the two separations (`What separates a prompt from code`, `What separates a prompt from weights`), the two gaps between being localized and having an exact decomposition (**reference gap** and **composition gap**), and the warrant table (exact under a mechanical reference vs. idealized for `natural-language` behavior vs. none supplied for `distributed-parametric`), with the caveat that form gives the default and the question's tolerance and budget decide.
   - Keep the **governing reference** in this file as a separate subsection with its three values, and state that it no longer determines form.
   - Define `opaque` here (no recursive decomposition, of the warrant the question needs, answers question $Q$ within budget $B$), with the atom as its base case and the boundary against execution, together with **exact decomposition** and **idealized decomposition** and its four commitments. Point to the opacity note for mechanisms and to `english-can-approximate-a-model-defined-prompt-language.md` for the idealization argument (consumer class, semantic leakage).
   - Update line 54 (the clerk / human-approval subtlety): a workflow step waiting on a human approval input is `formal-symbolic` under a `specification` (external selection), while exact English instructions followed without insight by Turing's clerk stay `natural-language` in notation under a `specification` governing reference (crossing into `formal-symbolic` only under an explicit formal grammar such as Gherkin).
   - Delete the defensive runtime-path-weights and adopted-prompt-is-symbolic corner/misuse cases (lines 52, 58, 71, 74–75), replacing them with clean exclusions: runtime arithmetic does not make weights `formal-symbolic`, and adopting a model package changes the governing reference without changing the prompt's `natural-language` form.
2. **[behavioral-authority.md](../../theory/definitions/behavioral-authority.md)**:
   - No new field. Cross-reference the governing reference in `representational-form.md` from each consumer / channel / force authority path, noting that its value can be `unestablished` when evidence is absent, and noting reference precedence (for example, when a language specification and a reference implementation coexist).
3. **[codification.md](../../theory/definitions/codification.md)** *(lines 2, 11, 23–27, 73)*:
   - Reserve `codification` for moving a formerly interpreted decision into `formal-symbolic` form under a mechanical consumer whose rule can be read (replacing an idealized decomposition with an exact one — requiring an operation-level check of *which* choice is now mechanically applied rather than merely wrapping prose in formal JSON/YAML syntax).
   - Contrast `codification` explicitly with **adopting a model package** as the governing reference, which fixes conformance without changing notation or giving an exact decomposition. Update Misuse Case line 73 accordingly.
4. **[constraining.md](../../theory/definitions/constraining.md)** *(lines 33–42, 58, 76–78)*:
   - Update `## Two regions: interpreted and codified` and `## Misuse Cases` so adopting a frozen model package is recorded as a constraining move that changes the governing reference, distinct from `codification` into `formal-symbolic` form, and preserve same-form `relaxing` alongside cross-form `relaxing`.
5. **[addressable-theory.md](../../theory/definitions/addressable-theory.md)** *(lines 29–36, 46–51, 92–99, 107)*:
   - Ground addressability in localization (a reference assigns a unit meaning at the grain of the intended revision — including surviving dispatch-table entries, source routines, and `natural-language` clauses, while distinguishing naming/editing a unit from bounding edit consequences).
   - Update lines 47–51 and **Misuse Case 1** (lines 92–94: *"For a natural-language part, 'derived' means interpreted until the part is codified"*) so a `natural-language` prompt under an adopted model package has consequences fixed by the package without being `formal-symbolic`, while its decomposition remains at best idealized.

---

## Tier 2: Artifact-analysis and opacity hub notes in `kb/theory/` (7 files)

1. **[symbolic-form-holds-consumers-to-a-semantic-reference.md](../../theory/symbolic-form-holds-consumers-to-a-semantic-reference.md)** *(largest rewrite + probable `commonplace-relocate-note` retitle, e.g. `Holding consumers to a governing reference fixes conformance, not form`)*:
   - Preserve the Tarski / Turing's-clerk derivability criterion, the C11 `N1570` four-way open-case taxonomy (permitted variation, external selection, excluded guarantee, reference defect), and the GCC-vs.-C argument (formalizing a consumer ≠ establishing shared language semantics).
   - Reframe the boundary around whether the consumer is reference-governed (by a specification or by an adopted implementation) rather than around `formal-symbolic` notation membership, so adopting a frozen model changes a `natural-language` prompt's governing reference rather than reclassifying its notation as `formal-symbolic`.
   - Update the 22-row boundary table (lines 124–148) to separate `Form (notation)` from `Governing reference` and available decomposition (exact, idealized, or none).
2. **[symbolic-specification-does-not-guarantee-affordable-inspection.md](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md)** *(retitle via `commonplace-relocate-note`, e.g. `Fixed execution rules do not guarantee affordable inspection` or `Reference-governed execution does not guarantee affordable inspection`)*:
   - Host the **two-route table** (`Reference-governed` vs. `No governing reference` × `Exact decomposition` / `Idealized decomposition` / `Opaque for Q, B`), and explain why zero-tolerance questions reject idealized decompositions.
   - Replace the runtime-path vs. interpreter-path paragraph in `### Missing intermediate parts` with the decomposition framing (why stripped binaries, checkpoints, and 5M-line coupled codebases all fail source-structure reading at low budget, while differing at higher budgets because a stripped binary was compiled from compact source whereas trained weights have no guaranteed source-level decomposition — plus independent single-entry lookup and checked proxies relocating the decomposition onto the proxy).
3. **[axes-of-artifact-analysis.md](../../theory/axes-of-artifact-analysis.md)** *(lines 19, 35–41, 59–66)*:
   - Keep `Representational form` as Field 2 (locked decision): rewrite Field 2's justification around the decomposition each notation supplies (and localization for editing grain), remove *"weights are symbolic under that different path"* (line 37) and *"a prompt is also formal-symbolic under an adopted package"* (line 36), and cross-reference the governing reference from Field 4 (`Behavioral authority`, lines 59–66).
4. **[designing-agent-memory-systems.md](../../theory/designing-agent-memory-systems.md)** *(lines 38–45)*:
   - Update line 42 (which currently defines `symbolic` artifacts by *"consumers are held to a reference that fixes what it permits"* and contrasts script codification with *"adopting a model as the reference"*) to align with notation-based `formal-symbolic` form and adoption as a change of governing reference.
5. **[the-four-field-record-exposes-an-efficiency-security-and-sovereignty.md](../../theory/the-four-field-record-exposes-an-efficiency-security-and-sovereignty.md)** *(lines 14, 24)*:
   - Line 14: drop *"Adopting an existing model package as a prompt's governing reference also codifies it"* (replacing with: adopting a package fixes conformance without codifying into a cheaper script).
   - Line 24: update *"A short prompt under an adopted model can be symbolic and opaque"* -> *"A short prompt under an adopted model has fixed conformance yet no exact decomposition."*
6. **[inspectable-artifact-not-supervision-defeats-the-blackbox-problem.md](../../theory/inspectable-artifact-not-supervision-defeats-the-blackbox-problem.md)** *(lines 18–20)*:
   - Replace *"A prompt... becomes symbolic under a path that adopts a pinned model package... That codification can be opaque"* with the contrast between `formal-symbolic` code (an exact decomposition when modular) and prompts under an adopted model (`natural-language` notation, an idealized decomposition at best).
7. **[locating-an-intervention-point-does-not-establish-safe-repair.md](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md)** *(lines 17, 41)*:
   - Drop *"under the interpreter path"* when classifying raw model weights as `distributed-parametric`, and note SAE dictionaries as candidate idealized decompositions whose invariant preservation remains uncertified.

---

## Tier 3: Prompt-semantics cluster, analysis instructions, and tag heads (7 files + 1 brief)

1. **[prompting-changes-failure-diagnosis-with-the-semantic-reference.md](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md)** + **[prompting-changes-failure-diagnosis-with-the-semantic-reference.brief.md](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.brief.md)**:
   - **Check and amend `.brief.md` with operator authorization first** (`cp-skill-edit`).
   - Keep the two-account failure-diagnosis comparison intact (fixing *"inadequacy of the prompt–package program to the requirement"*); update lines 19 and 83 from *"makes its prompts symbolic under that consumption path"* / *"codify an operation... by adopting a consumer"* to *"holds the consumer of the `natural-language` prompt to an adopted implementation."*
2. **[english-can-approximate-a-model-defined-prompt-language.md](../../theory/english-can-approximate-a-model-defined-prompt-language.md)** *(lines 10, 28, 36)*:
   - Host the full idealization argument from `candidate-definition.md` (locked decision): connect the coarse English behavioral account to **idealized decomposition** and its four commitments (declared use/tolerance, consumer departure + unscoped-context interference, empirically probed bound, and explanatory dominance), add the consumer-class selection regime and Gonen et al.'s [semantic-leakage](../../sources/semantic-leakage-lms-gonen.ingest.md) attack on non-interference (verifying retained quote grounding via `cp-skill-ground` before saving), and keep Grünwald's two-part residual `L(D|H)` alongside it.
3. **[programming-practices-for-prompts-need-question-specific-evidence.md](../../theory/programming-practices-for-prompts-need-question-specific-evidence.md)** *(lines 55–56)*:
   - Simplify line 56: `codification` moves an operation into `formal-symbolic` form, whereas adopting a model package changes the governing reference without exposing an exact formal rule.
4. **[agentic-analysis-records.md](../../agentic-system-analyses/instructions/agentic-analysis-records.md)** *(lines 147–162, 223–225)*:
   - Update lines 151–153 (which currently define `symbolic` content partly by *"fixed consumer rules determining its permitted behavior"*) to the notation-supplied decomposition criterion.
   - Under `Behavioral-authority path` / `distributed-parametric` components (lines 147, 158–162), distinguish *version pinning* from *evidence of reference adoption* (governing reference: adopted implementation, allowing `unestablished` when external repos do not state whether a pinned model is treated as the conformance standard). Historical retained analyses keep their original evidence dates without backfill.
5. **[prompt-semantics-README.md](../../tags/prompt-semantics-README.md)**, **[artifact-analysis-README.md](../../tags/artifact-analysis-README.md)**, and **[learning-theory-README.md](../../tags/learning-theory-README.md)** *(line 37)*:
   - Update link titles and one-line glosses (including `learning-theory-README.md:37`, which currently says *"codification commits an interpretation by rewriting or adoption"*).

---

## Tier 4: Downstream theory notes simplified by removing "except adoption-based codification" caveats (6 files)

Reserving `codification` for moving content into `formal-symbolic` form removes defensive exception clauses across six downstream notes:

1. **[llm-context-is-composed-without-scoping.md](../../theory/llm-context-is-composed-without-scoping.md)** *(line 48)* — drop *"A prompt can be symbolic under a path that adopts a model package as its reference without thereby acquiring scope"*; prompts are `natural-language` and unscoped whether or not the consumer is held to an adopted implementation (and cite back from the idealized decomposition's interference mechanism).
2. **[moving-the-interpretation-enforcement-boundary-requires-coverage.md](../../theory/moving-the-interpretation-enforcement-boundary-requires-coverage.md)** *(line 14)* — drop *"it does not extend to every adopted prompt-language reference."*
3. **[treat-continual-learning-as-representational-form-coevolution.md](../../theory/treat-continual-learning-as-representational-form-coevolution.md)** *(line 40)* — drop *"including prompts under adopted model references"* from the `Symbolic` bullet (leaving large/stripped/obfuscated code as opaque `formal-symbolic` cases).
4. **[readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md](../../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md)** *(line 18)* — replace *"A prompt under an adopted model is symbolic but does not gain this route merely from adoption"* with *"Adopting a model reference for a prompt fixes conformance without giving it exact `formal-symbolic` rules."*
5. **[codification-and-relaxing-navigate-the-bitter-lesson-boundary.md](../../theory/codification-and-relaxing-navigate-the-bitter-lesson-boundary.md)** *(line 16)* — drop the two-sentence detour explaining that *"Adoption also codifies... though it provides neither the readable rules of code extraction nor lower inference cost."*
6. **[skills-derive-from-methodology.md](../../theory/skills-derive-from-methodology.md)** *(line 53)* — replace *"Even a codified skill under an adopted model can be opaque"* with *"Even adopting a frozen model package for a skill leaves its decomposition idealized at best."*

*(Also check minor wording in [comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md](../../theory/comparing-explanation-lengths-requires-fixing-the-unit-vocabulary.md) line 19 and [pre-inspection-dependency-structure-predicts-accurate-local-reading.md](../../theory/pre-inspection-dependency-structure-predicts-accurate-local-reading.md) line 31 — both remain compatible with the decomposition framing.)*

---

## Verified NO-OP tier: Downstream collections that already match (~45+ files)

1. **Retained records in `kb/agentic-system-analyses/retained/` and `kb/agentic-systems/`:**
   - Existing retained system analyses and [refresh-agent-memory-review-taxonomy.md](../../agentic-systems/instructions/refresh-agent-memory-review-taxonomy.md) (line 90) already classify artifacts by notation (`natural-language`, `symbolic`, `distributed-parametric` / `parametric`) without reclassifying prompts or GPU weights as `symbolic`.
2. **`kb/articles/` and general `kb/theory/` citers (~35 files):**
   - Articles (`continual-learning-with-fixed-model-weights-llm-selected-updates.md`, `an-automated-software-house-as-a-second-test-of-a-theory-builder.md`) and general `representational-form.md` citers (`code-complements-weight-prompt-with-symbolic-operations.md`, `the-bitter-lesson-selects-production-methods-not-representational.md`, `deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md`, `reflective-coverage-is-graded-across-representational-forms.md`, etc.) already use the three forms in their notation sense. Run a final `rg` check for `"equating form with fixed consequences"` as well as `"adopted prompt"` before closing the migration.
