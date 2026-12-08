# When does a procedure’s parameter justify a document type?

Posed by the operator on 2026-12-08 while reviewing the since-retired theory note “Document types should be verifiable”. On 2026-12-08 the operator separated the work into two tracks:

1. **Theory (`kb/theory/`):** define what distinguishes a document type from other carriers (directories, tags, and call preconditions) through the variable bindings introduced by procedure parameters, outputs, and reference slots—without leaning on Commonplace's `traits:` mechanism—and then retire `kb/theory/document-types-should-be-verifiable.md` in a controlled pass.
2. **Commonplace policy (`kb/reference/` and `kb/types/`):** decide afterwards whether Commonplace's own `type:` admission rule in [ADR 012](../../reference/adr/012-types-for-structure-traits-for-review.md) and [type-spec authoring guidance](../../types/type-spec.md#writing-shape) should stay strictly structural or admit non-structural whole-artifact contracts.

## Track 1: Theory note and controlled retirement plan

### Working resolution

In a file-based KB at rest, most artifacts sit at fixed paths like global constants, so storage container (directory / collection), subject matter (`tags:`), and value contract (`type:`) sit on the same file and appear redundant. Variables over documents enter at procedure boundaries—input parameters, return values, staged workflow candidates, and typed reference slots. Across those bindings:

- **Document types** state portable, checkable value invariants (spanning symbolic schema rules and natural-language conformance clauses) that producers establish and procedures rely on.
- **Directories and collections** govern storage locations and neighborhoods rather than values moving across staging trees, collections, or parameters.
- **Subject tags** classify topical *aboutness* across heterogeneous shapes rather than *inhabitation* of a parameter contract (which is why subject-matter labels such as `design` fail as types even when topical fit is reviewable).
- **Call preconditions** check invocation-time relations across multiple arguments or live workspace state—such as [connect-report application](../../instructions/cp-skill-edit/SKILL.md#apply-a-connect-report-interactively) matching `source` and `source_sha256` against the live target—rather than defining narrower document types.
- **Multiple types** remain a brief scope boundary: when one document satisfies independent parameter invariants for several procedures, a single exclusive type slot hits the single-inheritance limit and pushes systems toward multi-type or interface mechanisms. Commonplace's `traits:` is omitted from the main argument (`title-as-claim` is currently the only trait consumed by `requires_trait` review gates; `has-comparison`, `has-external-sources`, and `has-implementation` have none).

**Current state:** [Document types state value invariants for procedure parameters](../../theory/document-types-state-value-invariants-for-procedure-parameters.md) is committed (`db1d3e84d`). The retirement below was executed on 2026-12-08 on operator direction but is split: a concurrent session's unrelated commit `387fc1fae` swept in the staged deletion of the retired note, and the retargeting edits, redirect and this record landed in the following retirement commit.

### Retirement plan for `kb/theory/document-types-should-be-verifiable.md`

Execute only after the new theory note settles and the operator authorizes Step 2, following [retire an artifact](../../instructions/retire-artifact.md) in a separate commit from the new note:

1. **Extraction verification (no separate general-verification note required):**
   - Checkable value invariants vs. unchecked/topical labels (`design`), symbolic schema failure vs. natural-language semantic misclassification, and the single-type-slot multi-procedure boundary live in [Document types state value invariants for procedure parameters](../../theory/document-types-state-value-invariants-for-procedure-parameters.md).
   - The three-layer text testing pyramid and failure-driven check addition live in [Automated tests for text](../../theory/automated-tests-for-text.md) and [The verifiability gradient](../../theory/verifiability-gradient.md).
   - Interpretive latitude after selecting an artifact or classification lives in [Selecting an LLM output fixes a result, not its interpretation](../../theory/selecting-an-llm-output-fixes-a-result-not-its-interpretation.md).
   - Gradual maturation from untyped capture to typed note lives in [Why notes have types](../../theory/why-notes-have-types.md) and [Progressive constraining commits only after patterns stabilize](../../theory/progressive-constraining-commits-only-after-patterns-stabilize.md).
   - The unconsumed `Base types + traits` showcase is dropped rather than extracted.

2. **Inbound reference retargeting (20 live files outside `kb/work/` and `kb/reports/`):**
   - **Retarget to [Document types state value invariants for procedure parameters](../../theory/document-types-state-value-invariants-for-procedure-parameters.md), updating link text and footer context (15 active frontier artifacts):**
     - Root, types, tags, and reference (6): `kb/index.md` (line 29), `kb/types/note.md` (line 94), `kb/types/type-spec.md` (line 83), `kb/tags/type-system-README.md` (line 18), `kb/reference/epistemic-stance.md` (line 27), `kb/reference/proposals/artifact-function-as-a-routing-field.md` (line 174).
     - Theory (9): `kb/theory/automated-tests-for-text.md` (lines 16, 26; also drop stale "and trait" wording), `kb/theory/directory-scoped-types-are-cheaper-than-global-types.md` (line 76), `kb/theory/instructions-are-typed-callables.md` (lines 10, 47), `kb/theory/programming-practices-for-prompts-need-question-specific-evidence.md` (line 48), `kb/theory/quality-signals-for-kb-evaluation.md` (lines 30, 149), `kb/theory/semantic-review-catches-content-errors-that-structural-validation.md` (line 52), `kb/theory/title-as-claim-enables-traversal-as-reasoning.md` (line 58), `kb/theory/verification-needs-a-typed-target-before-it-needs-an-oracle.md` (lines 26, 59), `kb/theory/why-notes-have-types.md` (lines 21, 68).
   - **Repoint path and link text for link integrity only (2 frozen or archived artifacts):**
     - `kb/agent-memory-systems/thalo-type-comparison.md` (lines 11, 160)
     - `kb/reference/proposals/archive/external-articles-collection.md` (line 104)
   - **Retarget to [Automated tests for text](../../theory/automated-tests-for-text.md) (2 ADRs citing failure-driven schema addition rather than type definition):**
     - `kb/reference/adr/057-articles-use-an-editorial-profile-and-excluded-drafts.md` (line 72)
     - `kb/reference/adr/061-articles-may-circulate-as-revisable-working-papers.md` (line 67)
   - **Leave untouched (1 dated ingest pass record with plain-text slug mention, no link):**
     - `kb/sources/dulleck-kerschbamer-doctors-mechanics-computer-specialists.ingest.md` (line 32)

3. **Disposal, redirect, and cleanup:**
   - `git rm kb/theory/document-types-should-be-verifiable.md`.
   - Add `'theory/document-types-should-be-verifiable.md': 'theory/document-types-state-value-invariants-for-procedure-parameters.md'` alphabetically to `redirect_maps` in `properdocs.yml`, checking that no redirect chain is created.
   - Remove any orphaned review results under `kb/workflow-state/data/current/review/results/kb/theory/document-types-should-be-verifiable.md/`.
   - Verify with `commonplace-validate` on touched artifacts, `commonplace-validate kb/theory`, `commonplace-validate kb/tags`, `commonplace-validate redirects`, `commonplace-review status --json`, and `uv run pytest` for `properdocs.yml` redirect checks.

### Retirement execution record (2026-12-08)

- All listed references were retargeted as planned. Four references outside the plan's inventory were also repointed: root `README.md` (line 67, same bullet as `kb/index.md`), and path-and-link-text-only repoints in `kb/work/old-note-review/README.md`, `kb/work/philosophy-borrowing/README.md`, and `kb/work/philosophy-borrowing/speech-acts.md`.
- Two footer labels changed to avoid circular labels with the new note's own footer: `instructions-are-typed-callables.md` now cites it as `extends`, and `verification-needs-a-typed-target-before-it-needs-an-oracle.md` as `grounds`.
- `properdocs.yml`: added the `theory/` redirect and repointed the older `notes/document-types-should-be-verifiable.md` entry to the new note, which removes the chain.
- Deleted two review results under the retired note's path. Checks: `commonplace-validate` on touched artifacts, `kb/theory`, `kb/tags`, and `redirects` report no failures; `commonplace-review status --json` lists no orphan under the retired path; `uv run pytest` passed (1364 passed, 1 skipped).
- Left open: `title-as-claim-enables-traversal-as-reasoning.md` uses the new note as an example of a spec linking to its claim-notes, but `kb/reference/collections-and-types.md` does not link to it (it did not link to the retired note either).

## Track 2: The Commonplace policy decision that could still change

[ADR 012](../../reference/adr/012-types-for-structure-traits-for-review.md) says a new type must change required structure beyond `note`; [ADR 038](../../reference/adr/038-type-conformance-reviews-use-the-type-spec-as-the-gate.md) makes a type spec's natural-language requirements reviewable; [ADR 084](../../reference/adr/084-kind-rules-live-in-type-specs-and-operations-in-instructions.md) bans binding subdirectory READMEs so sub-collection kind contracts must live in type specs. Five cases in the repository test where Commonplace's `type:` admission rule should sit:

- **Clear structural + parameter types ([ADR 133](../../reference/adr/133-edit-operations-run-alone-through-one-typed-route.md)):** `edit-operation` and `edit-result` carry distinct required fields/sections, while `run edit` checks run-specific call relations (`input-sha256` and `answers` provenance) in code.
- **Shipped non-structural global type ([`types/definition.md`](../../types/definition.md)):** [`definition.schema.yaml`](../../types/definition.schema.yaml) adds no required fields or headings beyond `note.schema.yaml`, violating strict ADR 012, yet acts as an exclusive authoring and conformance contract across `kb/theory/definitions/` and `kb/reference/definitions/` and gates [`explication-quality.md`](../../instructions/review-gates/semantic/explication-quality.md) via `requires_type: types/definition.md`.
- **Sub-collection kind type with minimal schema delta ([`theory-proposal.md`](../../theory/types/theory-proposal.md)):** created under ADR 084 to move `proposals/` rules out of an inert README without taxing `COLLECTION.md`.
- **Deferred type using directory + `COLLECTION.md` ([ADR 142](../../reference/adr/142-questions-are-first-class-objects-in-kb-theory-questions.md)):** standing questions in `kb/theory/questions/` stay `type: types/note.md` with a `COLLECTION.md` claim-title exemption while section structure stabilizes.
- **Cross-cutting axis that should not become a family of types ([artifact-function proposal](../../reference/proposals/artifact-function-as-a-routing-field.md)):** whole-artifact jobs (`claim`, `description`, `decision`, `procedure`, `exposition`) cut across `note`, `structured-claim`, and `article`, so turning them into `type:` values would recreate single-inheritance collisions.

### Recommendation (2026-12-08)

**Operator disposition (2026-12-08):** not adopted as an amendment. The operator doubts that ADR 012 should take further revisions and expects to replace it at some point. The test below is retained as input to that replacement; no ADR or type-spec guidance edit is authorized.

Recommended: change ADR 012's admission test instead of keeping it strictly structural. Proposed test: a distinction is a `type:` when it is an exclusive whole-artifact contract that some consumer binds to by type — a validator schema, a `requires_type` review gate, or a procedure parameter or output. Added required structure is sufficient evidence of such a contract but not necessary. A distinction that can hold together with an existing type on the same artifact is not a type.

- **`definition` is admitted without change.** `explication-quality` binds to it through `requires_type`, and it travels across two collections. The strict alternative would force either invented required sections or a trait, and a trait carries no authoring contract.
- **`question` stays deferred.** It has one location and no consumer that binds a question by type, so directory plus `COLLECTION.md` is enough. It becomes a type when a procedure takes questions as a parameter or the section structure stabilizes.
- **`artifact_function` stays a field.** Its values cut across `note`, `structured-claim`, and `article`, so they fail the exclusivity condition.
- **`theory-proposal` is admitted** as an exclusive contract scoping a sub-collection cohort under ADR 084.

Basis: ADR 038 already made type specs semantic conformance gates, so the remaining strict sentence in ADR 012 ("only if it changes required structure beyond `note`") contradicts shipped practice, and the amended test matches the theory note's account of a type as a checkable value invariant that consumers rely on. Cost: the test needs judgment about whether a consumer really binds by type; the guard is to name the consumer in the type spec. If adopted, this needs a new ADR amending ADR 012 and a matching edit to the type-spec authoring guidance; neither is written.

## What would close this

1. Done: Astra review and operator sign-off on [Document types state value invariants for procedure parameters](../../theory/document-types-state-value-invariants-for-procedure-parameters.md).
2. Done: the retirement plan above for `kb/theory/document-types-should-be-verifiable.md`.
3. Open: the recommendation above is held for a replacement of ADR 012, which is not scheduled: a concrete recommendation on ADR 012 tested against `definition`, `question`, and `artifact_function`: either keep strict structural-only ADR 012 (settling `definition`'s schema or exception status) or adopt a narrow post-ADR-038/084 amendment admitting exclusive whole-artifact contracts that travel across locations or scope a sub-collection cohort.

No new signature syntax, schema, ADR, or retirement mutation beyond Track 1's new theory note is authorized without operator direction. Record the operator's disposition and resulting artifact paths before deleting this workshop and removing its entry from `kb/work/README.md`.
