# Plan: check footer link labels against a frontmatter declaration

Posed by the operator on 2026-12-07. The design is in the [formal link permission check proposal](../reference/proposals/formal-link-permission-check.md); this file plans its first three stages and the ADR that records them.

## Goal and boundary

**Goal.** `commonplace-validate` warns when a `Relevant Notes:` footer entry in a theory note has no label, an undeclared label, or a label not permitted at its destination. The permissions come from one frontmatter declaration in `kb/theory/COLLECTION.md`, which replaces that contract's body label table.

**Why now.** A missing or undeclared footer label is common and the validator cannot see it. Finding it today takes a paid collection-conformance review per note, and the footer findings then turn every outcome into `warn`. That hides the findings the review is needed for, such as a local commitment presented as theory.

**In scope.** Proposal stages 1 to 3 and the ADR:

1. The declaration field, in the collection-contract schema and type spec.
2. The theory contract moved to the field.
3. The warning-level validator check.
4. ADR 144, written when stage 3 ships.

**Out of scope.** Repairing existing footers, migrating the other six contracts and the scaffold templates, and making violations fail. These are proposal stages 4 to 6; [Later stages](#later-stages) says how each returns to decision.

**Authority.** The operator chose frontmatter over a body table and asked for this plan. Starting the work needs the operator's word. Until then nothing here authorises a schema change, a contract edit or validator code.

**Closes when** stages 1 to 3 are committed, ADR 144 is accepted, the shipped part has left the proposal, and the theory warning counts are recorded for stage 4. Then delete this file.

## Facts established on 2026-12-07

- **The validator reads no label permissions.** It checks that links resolve. All theory notes with undeclared labels validate cleanly.
- **Scale.** A rough scan of bullets under `Relevant Notes:` against each contract's table found a missing or undeclared label in 127 of 393 theory files, 87 of 161 workshop files, 51 of 115 reference files, 18 of 23 report files, 3 of 52 source files, 1 of 6 notes files and 0 of 42 instruction files. It checked label names only, with an ad hoc pattern. In theory, 72 bullets had no label and 323 used an undeclared one; `foundation` accounts for 48.
- **Collection review sees the frontmatter.** The reviewer's criterion input is the whole `COLLECTION.md`, frontmatter included (checked in run `20261207T183731Z`). Removing the body table does not hide the labels from review.
- **A precedent exists.** `unquoted-source-limit` is a contract frontmatter field the validator reads through `ValidationRun.unquoted_source_limit` in `src/commonplace/lib/validation.py`. Its check runs in the group labelled `collection` in `_validate_parsed_note`, and its tests are in `tests/commonplace/validation/test_validation_unquoted_sources.py`.
- **Few stored results go stale.** Editing `kb/theory/COLLECTION.md` stales every theory collection result; six exist.

- **The site does not render the field.** `COLLECTION.md` files are published as pages. The site hook in `src/commonplace/docs/properdocs_hooks.py` reads page frontmatter only to print a badge line (type, status, tags, user-verified). Without a change, the labels disappear from the published theory contract when the table goes. This comes from reading the hook; the site was not built.
- **The review wrapper does not exclude label permission.** `COLLECTION_WRAPPER` in `src/commonplace/lib/review_workflows/gates.py` tells the reviewer that structural checks are the validator's job, but names only frontmatter fields and schema conformance. Reviewers therefore report footer labels today.

## Choices to settle before stage 1

The proposal leaves these open. The defaults below are recommendations; the operator may change any of them before the schema is written. After stage 1 a change means editing the schema, the theory contract and the tests together.

| Choice | Default | Reason |
|---|---|---|
| Field name | `outbound-links` | Matches the body heading writers already look for. |
| Row key | One entry per label, with `destinations` and `reader-need` | Maps one-to-one from the seven present tables. |
| Paired labels (`part-of` / `contains`) | Two entries | One name per entry keeps the lookup trivial. Only matters from stage 5. |
| Theory's `kind` column | Dropped | The shared catalogue already fixes direction for reserved names. |
| Rules now in cells | Stay in body prose | The entry keeps a one-line reader need; `evidenced-by`'s corroboration rule is already stated under "Origin is not corroboration". |

## Stage 1: declaration

Add the optional field to `kb/types/collection-contract.schema.yaml` and describe it in `kb/types/collection-contract.md`, replacing "usually a table under an 'Outbound links' heading" and the per-destination table guidance where they conflict. The schema should require a label, at least one destination and a reader need per entry, and reject an unknown key inside an entry.

Done when a contract with a well-formed field passes `commonplace-validate types` and collection structure validation, and a malformed field is reported at the contract. Nothing reads the field yet.

## Stage 2: theory contract

Move the thirteen rows of theory's label table into the field and remove the table. Keep the surrounding prose: the inline-versus-footer convention, the scan list, "Origin is not corroboration", and the pointers to lineage semantics in `kb/reference/link-vocabulary.md`. Where a cell carried a rule, make sure the prose still states it.

Point the writers at the field. `cp-skill-write`, `cp-skill-edit` and `cp-skill-connect` each tell the agent to find the outbound-linking section in the body; each must say that the permitted labels may be in the `outbound-links` frontmatter field, and that the field governs when present. `cp-skill-add-collection` describes the linking section for new contracts; leave its default alone until stage 5, but do not let it contradict the type spec.

Render the field on the published contract page; the operator approved this route on 2026-12-07, over accepting the loss or generating a table into the file body. In the site hook, print the `outbound-links` entries as a table on a page whose type is the collection contract, at build time, so the published theory contract keeps its label table. The file itself holds the labels once; do not generate a table into the body. Land this with the contract edit, so the published page never lacks the table. Add a test beside the existing hook tests, and add `tests/commonplace/docs` to the pytest run.

Done when the theory contract validates, the built contract page shows the labels, the three skills name the field, and one check shows a writer still gets the labels: run `cp-skill-connect` on one theory note, or have a fresh worker name the permitted label for one theory-to-reference link from the contract alone. If writers do worse without the table, restore it and return to the operator; that is the proposal's stated fallback.

Use `cp-skill-edit` for the contract and the type spec. The skills are instructions; edit the canonical files under `kb/instructions/`.

## Stage 3: warning-level check

Add the check beside the unquoted-source check: a `ValidationRun` accessor that returns the collection's declaration, and a `validate_*` function in the `collection` group. The supported route is below; the executor may differ where the acceptance cases still pass.

- **Formal surface.** Entries under a line reading `Relevant Notes:`, up to the next footer heading or the end of the file. An entry is a bullet that starts with a link. Other footers, such as `Operationalized into:`, are not covered.
- **Entry grammar.** `- [text](target) — label: context phrase`. Accept the hyphen separator for the purpose of reading the label; the separator defect stays with the triage probe that already reports it.
- **Destination.** Resolve the link target to its collection-relative path. A declared destination matches when it equals that path's collection or is a leading part of the path, so `theory/definitions` does not authorise `theory`. A URL is `external`. `any` matches everything.
- **Findings.** Three warnings: an entry with no label, a label the contract does not declare, and a declared label at a destination it does not permit. Each names the label, the resolved destination and the contract.
- **Cannot check.** A collection without the field gets no pass line from this check. Whether to print an info line per file or one line per run is the executor's choice; the requirement is that silence is never reported as conformance.
- **Exclusions.** `COLLECTION.md` itself, and review results named `COLLECTION.md`, as in the unquoted-source check. Links in fenced blocks, prose and unlabelled citations outside the footer are not formal uses.

**Acceptance cases**, as tests in a new file under `tests/commonplace/validation/`. They come from the proposal's adoption test:

1. A permitted label at a permitted destination passes.
2. The same label at a forbidden destination warns.
3. A local label declared only by this contract passes.
4. `external` is distinguished from an internal destination.
5. A footer bullet with no label warns.
6. A label mentioned in prose or in a fenced example does not warn.
7. A collection without the field, and one with an unreadable field, produce neither a warning per link nor a pass.
8. A permitted label on a semantically wrong link passes; the check claims permission only.

Also update `kb/reference/validation-contract.md` with the new check and its source label.

**Hand label permission to the validator in review.** Extend the structural-checks sentence in `COLLECTION_WRAPPER` so the reviewer does not report a missing, undeclared or wrongly placed footer label when the contract declares `outbound-links`. The reviewer keeps judging whether a label's meaning fits the link, and keeps reporting labels for a contract without the field. Without this, every theory note keeps returning `warn` on footer labels until stage 4 finishes, and the outcome still separates nothing. The wrapper is outside the freshness hashes, so the change stales no stored result. Confirm it on the four notes reviewed on 2026-12-07: rerun their collection reviews with `--force`, which is four paid launches and needs the operator's word, and check that the footer-label findings are gone and the other findings remain.

**Verify.** `uv run pytest tests/commonplace/general tests/commonplace/validation tests/commonplace/review_workflows tests/commonplace/docs` and `uv run ruff check .`. The review tests are included because they read collection contracts. Then run `commonplace-validate kb/theory` and record the warning counts by kind and the most frequent undeclared labels in this file. Compare the counts with the rough scan above; a large difference needs an explanation before the ADR is written.

Done when the tests pass, theory validation still reports zero failures, the counts are recorded, and the wrapper change is in place.

## ADR 144

Write it when stage 3 ships, as `kb/reference/adr/144-<slug>.md` with `type: reference/types/adr.md` and `status: accepted`. Read `kb/reference/types/adr.md` first; a `## Considered alternatives` section is required. Suggested title: *Collections declare permitted link labels in contract frontmatter*.

**Context** must carry both sets of problems.

Found in this session:

- A footer entry with a missing or undeclared label is common: about a third of theory notes, by the rough scan, and the validator passes all of them. Give the measured stage 3 counts, not the scan.
- The only detector was collection-conformance review, at one paid review per note. Four theory notes reviewed on 2026-12-07 all returned `warn` with footer-label findings. The outcome therefore did not separate notes with other contract problems, which made stored collection warnings useless as a triage input.
- The permissions existed only as a body table. The validator had no declared way to read them, and the seven tables differ in column layout and in how they group labels.

From the proposal:

- Permission depends on the destination. The reference contract permits `derived-from` for a tracked source and not for a theory note, so a lookup in the shared catalogue cannot decide the case.
- ADR 019 gives the source collection authority over destinations and local labels. A global list would reject legitimate local labels and accept reserved labels at forbidden destinations.
- An unrecognised or missing declaration is not an empty permission set. A check that treats it as one gives a clean result that means nothing.
- The declaration warrants a verdict about permission only. Whether the evidence supports the asserted relation, whether an edge is reversed, and whether a local gloss changes a reserved meaning stay with semantic review.
- A formal use is recognised by declared position and syntax, not by finding a catalogue word. A malformed entry in a formal position must not pass as prose.
- Existing installations own their contracts. A library refresh must not rewrite them, and an unmigrated project must not start failing.

**Decision** states what shipped: the field and its entry shape, that it replaces the body table where declared, the footer surface checked, the three findings, warning severity, the treatment of collections without a declaration, the site hook that renders the field, and the review wrapper's handover of label permission to the validator.

**Considered alternatives**, with why each lost: a regular Markdown table as the single declaration; a frontmatter list kept beside the table; collection-conformance review alone; one global label list. The proposal's Alternatives section has the arguments.

**Consequences** names what is easier (a free, deterministic footer check; one home for a collection's permissions; destination checking), what is harder (contract frontmatter grows; the published contract page depends on the site hook to show the labels; label permission leaves collection review for declaring collections), and in its own paragraph where the decision stops: one contract migrated, one footer surface, warnings only, no judgment of meaning, and no experience yet of how installed projects adopt the field.

After the ADR, [extract the adopted part of the proposal](../instructions/extract-adopted-part-of-a-proposal.md): stages 1 to 3 leave it, its current-state anchor records the adoption, and stages 4 to 6 remain as the open part. Correct the sentence in `kb/work/linking-contract-consistency/README.md` that says the proposal compares two declaration formats.

## Commits

- Stage 1 and stage 2 may be one commit or two; stage 2 must not land before the schema accepts the field.
- Stage 3 code, tests, the wrapper sentence and `validation-contract.md` together.
- ADR 144 and the proposal extraction together, after stage 3.
- Trailers: `Decision: ADR 144` on the commits that implement it, and `Model: <model id>` for an agent commit.

## Later stages

These stay in the proposal. Each returns to decision on a named trigger, not on a date.

- **Stage 4, review and repair theory footers.** Trigger: the stage 3 counts are recorded. First decision for the operator: which frequent undeclared labels show a missing permission, and which map to an existing label. `foundation` is the first case. The repair procedure is a new maintenance instruction; the operator has also raised a `maintenance/` subdirectory under `kb/instructions/` to hold it with the triage and retirement procedures.
- **Stage 5, remaining contracts and scaffold templates.** Trigger: stage 4 has shown that the theory warnings match the maintainer's reading of the contract. Decide then whether the workshop collection declares the field at all; its contract is deliberately loose and 87 files would warn. Template changes are scaffold-package changes and follow the editable-installation rule in `INSTALL.md`.
- **Stage 6, failing validation.** A separate operator decision, after every in-scope contract and formal surface is either checked or explicitly excluded.

Parked from the same session, and not part of this plan: adding stored collection warnings and a local-commitment body probe to the triage instruction, and a paragraph in the theory contract stating that a local commitment is not a premise.
