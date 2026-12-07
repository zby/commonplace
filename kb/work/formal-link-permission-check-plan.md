# Plan: check footer link labels against a frontmatter declaration

Posed by the operator on 2026-12-07. The design is in the [formal link permission check proposal](../reference/proposals/formal-link-permission-check.md); this file plans its first three stages and the ADR that records them.

Revised on 2026-12-07 after an outside review by Astra (`gpt-6.2-astra`) of this plan and the proposal at `c508721e6`. The review agreed with the direction and the scope cut, and found the surface, destination, coverage and consumer gaps this revision closes.

## Goal and boundary

**Goal.** `commonplace-validate` warns when a `Relevant Notes:` footer entry in a theory note has no label, an undeclared label, or a label not permitted at its destination. The permissions come from one frontmatter declaration in `kb/theory/COLLECTION.md`, which replaces that contract's body label table.

**Why now.** A missing or undeclared footer label is common and the validator cannot see it. Finding it today takes a paid collection-conformance review per note. In the four theory notes reviewed on 2026-12-07, footer-label findings appeared in every review and every outcome was `warn`, so the outcome did not separate the notes with other contract problems, such as a local commitment presented as theory. Four notes show the mechanism; they do not measure how often it happens.

**In scope.** Proposal stages 1 to 3 and the ADR:

1. The declaration field, in the collection-contract schema and type spec.
2. The theory contract moved to the field, with the site rendering and writer guidance that keep its readers served.
3. The warning-level validator check, and the handover of covered label checks from review to the validator.
4. ADR 144, written when stage 3 ships.

**Out of scope.** Repairing existing footers, migrating the other six contracts and the scaffold templates, and making violations fail. These are proposal stages 4 to 6; [Later stages](#later-stages) says how each returns to decision. The triage instruction is also out of scope; see stage 4.

**Authority.** The operator chose frontmatter over a body table, approved rendering the field on the published contract page, and on 2026-12-07 directed that this plan be implemented. The two choices marked *operator decision* below proceed on their recommended defaults; each is reported back to the operator and can be reversed by editing the theory contract's field.

**Closes when** stages 1 to 3 are committed, ADR 144 is accepted, the shipped part has left the proposal, and the pilot record below exists. Then delete this file.

## Facts established on 2026-12-07

- **The validator reads no label permissions.** It checks that links resolve. `commonplace-validate kb/theory` reports zero failures while notes with undeclared labels pass.
- **Scale, roughly.** A scan of bullets under a literal `Relevant Notes:` line against each contract's table found a missing or undeclared label in 127 of 393 theory files, 87 of 161 workshop files, 51 of 115 reference files, 18 of 23 report files, 3 of 52 source files, 1 of 6 notes files and 0 of 42 instruction files. In theory, 72 bullets had no label and 323 used an undeclared one; `foundation` accounts for 48. The scan checked label names only, with an ad hoc pattern. The stage 3 check also judges destinations, so its counts are not comparable with these except on the two name-only findings.
- **Collection review sees the frontmatter.** The reviewer's criterion input is the whole `COLLECTION.md`, frontmatter included (checked in run `20261207T183731Z`).
- **The site does not render the field.** `COLLECTION.md` files are published as pages. The site hook in `src/commonplace/docs/properdocs_hooks.py` reads page frontmatter only to print a badge line. This comes from reading the hook; the site was not built.
- **The review wrapper does not exclude label permission.** `COLLECTION_WRAPPER` in `src/commonplace/lib/review_workflows/gates.py` says structural checks are the validator's job but names only frontmatter fields and schema conformance.
- **A precedent exists.** `unquoted-source-limit` is a contract frontmatter field the validator reads through `ValidationRun.unquoted_source_limit` in `src/commonplace/lib/validation.py`. Its check runs in the group labelled `collection` in `_validate_parsed_note`. Bare text files take a separate path through that function.
- **A new warning is not free.** A revise candidate that adds a validation warning is held for operator publication (`kb/instructions/cp-skill-revise/SKILL.md`, the `held` branch). A revise pass that introduces a footer warning will stop there.
- **Few stored results go stale.** Editing `kb/theory/COLLECTION.md` stales every theory collection result; six exist.

## Choices to settle before stage 1

The first two are **operator decisions**: each changes what the theory contract permits, and Astra's review showed that the plan cannot be implemented correctly without them. The rest are defaults the operator may change before the schema is written.

**Operator decision 1: which rows grant permission under `Relevant Notes:`.** Theory's table mixes surfaces. `operationalized-from` is listed with destination `instructions`, but the contract says the relation is recorded under an `Operationalized into:` footer; `kb/theory/skills-derive-from-methodology.md` does this. A flat list of all thirteen rows would let a writer use that label in an ordinary `Relevant Notes:` bullet and pass. Recommended: the field holds only the labels valid under `Relevant Notes:`, so `operationalized-from` stays in body prose with the lineage rules. Lineage footers are reported as an unchecked surface. The alternative is a per-entry surface key, which the check does not need until a second surface is covered.

**Operator decision 2: how a target outside `kb/` is classified.** `kb/theory/kb-goals-in-always-loaded-context-guide-inclusion-decisions.md` links `../../INSTALL.md` from its footer. That is not a URL and not in a collection. Recommended: follow ADR 059, which defines `external` as a target outside the KB, so a repository file outside `kb/` is `external`. Theory permits `external` only for `evidenced-by`, so that link would warn; deciding whether theory should permit it elsewhere belongs to stage 4.

| Choice | Default | Reason |
|---|---|---|
| Field name | `outbound-links` | Matches the body heading writers already look for. |
| Row key | One entry per label, with `destinations` and `reader-need` | Maps one-to-one from the present tables. |
| Repeated label | Not allowed; the schema or the check reports it at the contract | One entry per label keeps lookup unambiguous. A label needing a different reader need per destination is a stage 5 question. |
| Paired labels (`part-of` / `contains`) | Two entries | Only matters from stage 5. |
| Theory's `kind` column | Dropped | The shared catalogue already fixes direction for reserved names. |
| Rules now in cells | Stay in body prose | The entry keeps a one-line reader need. |
| Absent field against empty list | Absent means *cannot check*; an explicit empty list means no formal label is permitted | The proposal requires the distinction. |

## Before stage 1: change packet

The field is a contract several kinds of consumer read. Follow [Change a contract that several consumers read](../instructions/change-a-contract-that-several-consumers-read.md): write its change packet in this file, search for the old form across the checkout and record each pattern with its hit count, and work consumer class by consumer class. The classes known so far:

- **Validator.** The new check.
- **Writers.** `cp-skill-write` and `cp-skill-connect` tell the agent to find the outbound-linking section in the body. `cp-skill-write-multistage` reads the whole contract. `cp-skill-edit` already says only to follow the contract's permitted labels and needs no change unless the search shows otherwise. `cp-skill-add-collection` describes the linking section of a new contract.
- **Reviewers.** The collection wrapper in `gates.py`.
- **Site readers.** The published contract page.
- **Warning consumers.** `cp-skill-revise` holds a candidate that adds a validation warning.
- **Decision records and type contracts.** ADR 019 describes one body block per destination, read by a model. `kb/types/collection-contract.md` describes a table. `kb/reference/validation-contract.md` lists what the validator checks, including the two exceptions to bare text's structural opt-out.
- **Installed projects.** Their contracts have no field. They must keep validating, and stay at *cannot check*.

The packet's temporary-project probe applies: run `commonplace-init --root <scratch dir>` on a fresh directory and on one with a body-table contract, then validate both. Never run it in this checkout.

## Stage 1: declaration

Add the optional field to `kb/types/collection-contract.schema.yaml` and describe it in `kb/types/collection-contract.md`, replacing "usually a table under an 'Outbound links' heading" and the per-destination table guidance where they conflict. Each entry requires a label, at least one destination and a reader need, and rejects an unknown key.

Verify on fixture `COLLECTION.md` files through the public `commonplace-validate` entry point, not through `commonplace-validate types`, which checks type specs and not a contract's rows. The existing schema accepts extra frontmatter properties, so a valid example passing proves little. Assert a diagnostic at the contract for each of: a misspelled entry key, a missing reader need, an empty destination list, and two entries with the same label. Assert that an omitted field and an explicit empty list are both accepted, and that a contract with only a body table still validates.

Done when those assertions pass. Nothing reads the field yet.

## Stage 2: theory contract

Move the rows settled under operator decision 1 into the field and remove the table. Keep the surrounding prose: the inline-versus-footer convention, the scan list, "Origin is not corroboration", and the lineage rules, including the instruction that `operationalized-from` is recorded under `Operationalized into:`. Where a cell carried a rule, make sure the prose still states it. Preserve the restriction that a link to `kb/sources/` targets a tracked ingest and never a local snapshot.

Point the writers at the field. `cp-skill-write`, `cp-skill-connect` and `cp-skill-write-multistage` must say that the permitted labels may be in the `outbound-links` frontmatter field, that the field governs when present, and that a contract without it is read as before. Do not let `cp-skill-add-collection` contradict the type spec; its default for new contracts changes at stage 5.

Render the field on the published contract page; the operator approved this route on 2026-12-07, over accepting the loss or generating a table into the file body. In the site hook, print the `outbound-links` entries as a table on a page whose type is the collection contract, at build time. The file itself holds the labels once. Add a test beside the existing hook tests.

The table removal, the writer changes and the site hook land in one commit, so no reader sees a contract without its labels.

Done when:

- the theory contract validates;
- the built contract page shows the labels for theory, and a contract that still has a body table renders as before;
- a writer gets the labels on both kinds of contract: run `cp-skill-connect` on one theory note and on one note from a collection that still has a table, and check that each report uses only labels its contract permits. One worker naming a label from the contract alone does not exercise the skill's routing and is not enough.

If writers do worse without the table, restore it and return to the operator; that is the proposal's stated fallback.

Use `cp-skill-edit` for the contract and the type spec. The skills are instructions; edit the canonical files under `kb/instructions/`.

## Stage 3: warning-level check

Add the check beside the unquoted-source check: a `ValidationRun` accessor that returns the collection's declaration, and a `validate_*` function in the `collection` group. The rules below fix what the review found would otherwise give wrong verdicts. The executor chooses the implementation.

**Formal surface.** The `Relevant Notes` footer. Accept the two heading forms in use: a line `Relevant Notes:` and a Markdown heading `## Relevant Notes` (two theory notes use the latter). The surface ends at the next heading of either form, at any other line that is only a capitalised phrase followed by a colon, such as `Source:` or `Operationalized into:`, or at the end of the file. Report a note that has a lineage or other footer but no supported surface as *unsupported surface*, not as clean.

**Entries.** Every list item in the surface is an entry. A well-formed entry is `- [text](target) — label: context phrase`. A list item that does not start with a link, or has a link and no label, is a malformed entry and warns; it must not be skipped as prose. Accept the hyphen separator when reading the label. Reporting the separator stays with the existing triage probe.

**Destination.** Compute it from the resolved target path relative to `kb/`:

- Match whole path components. `theory/definitions` authorises a file under that directory and nothing beside it; `theory` does not match `theory-x`.
- A target under `kb/sources/` that is not a tracked ingest, including anything under `.snapshots/`, is not the `sources` destination.
- A URL, and a repository file outside `kb/`, are classified per operator decision 2.
- A target that does not resolve to an existing file is *cannot check* for this link. Link health already reports it. Decide this before applying `any`, so a broken link is never reported as permitted.
- Ignore the fragment and percent-escapes when resolving, as the existing resolver does.

**Findings.** Three warnings: a malformed entry, a label the contract does not declare, and a declared label at a destination it does not permit. Each names the label, the resolved destination and the contract.

**Coverage must be visible.** A run reports, in both the normal and the JSON output, each reason it could not check: a collection with no field, an unreadable field, an unsupported surface, an unresolved target. An implementation that returns early and prints nothing does not meet this. Decide explicitly whether bare text files are covered; they have no frontmatter and take a separate path in the validator, and `validation-contract.md` lists only two exceptions to their structural opt-out. Recommended: not covered, and reported as such when a bare text file has a `Relevant Notes` footer in a declaring collection.

**Review results.** A review result can be named `COLLECTION.md` after its criterion and lives under the workflow-state tree. The unquoted-source check does not skip these; it applies the state tree's own contract to them. For this check, state the rule on its own terms: a review result is checked against the contract of the collection it lives in, which has no field, so it is *cannot check*. A real collection `COLLECTION.md` is never checked as a note.

**Acceptance cases**, as tests in a new file under `tests/commonplace/validation/`:

1. A permitted label at a permitted destination passes.
2. The same label at a forbidden destination warns.
3. An undeclared label warns.
4. A local label declared only by this contract passes.
5. A URL, an outside-KB file and an internal target are each classified as decided.
6. A sibling of an allowed subdirectory warns; a snapshot under `sources` warns; a link with a fragment resolves to its file.
7. A missing target yields *cannot check*, also when the contract declares `any`.
8. A footer item with no label warns, and so does an item whose link is not at the start.
9. Both heading forms are recognised. A following `Source:` or lineage section is not read as part of the footer.
10. The same label and target pass or warn under `Relevant Notes` according to operator decision 1, and a file with only a lineage footer reports an unsupported surface.
11. A label in prose, in a quoted example or in a fenced block does not warn.
12. A collection without the field reports *cannot check* visibly, including on a file with no footer. An explicit empty list warns on every well-formed entry. An unreadable field is reported at the contract.
13. A permitted label on a semantically wrong link passes; the check claims permission only.

Also update `kb/reference/validation-contract.md` with the new check and its source label.

**Hand covered label checks to the validator in review.** Extend the structural-checks sentence in `COLLECTION_WRAPPER`. The reviewer stops reporting a missing, undeclared or wrongly placed label only where the validator gives a verdict: an entry in the `Relevant Notes` footer of a note whose contract has a valid field and whose target resolves. The presence of the field alone does not justify the handover. The reviewer keeps reporting labels on every surface the validator does not cover, keeps reporting them for a contract without the field, and keeps judging whether a label's meaning fits the link. The wrapper is outside the freshness hashes, so the change stales no stored result. Test both branches of the wrapper text. As a bounded observation, and only on the operator's word, rerun the four collection reviews of 2026-12-07 with `--force` (four paid launches) and check that the covered footer findings are gone and the other findings remain.

**Verify.** `uv run pytest tests/commonplace/general tests/commonplace/validation tests/commonplace/review_workflows tests/commonplace/docs` and `uv run ruff check .`. Then run `commonplace-validate kb/theory`.

**Pilot record.** Compare the check's per-link verdicts with a maintainer's reading of the contract on a sample that includes passes, each kind of warning and each kind of *cannot check*. A disagreement is a contract decision to bring to the operator, not a parser detail to adjust. Record the counts by finding kind, the most frequent undeclared labels, the unchecked counts by reason, and the sample comparison. Compare with the rough scan only on the two name-only findings. Put the record in a retained report under `kb/reports/retained/`, so it survives the deletion of this file and stage 4 can start from it.

Done when the tests pass, theory validation reports zero failures, coverage is visible in the output, the wrapper change is in place, and the pilot record exists.

## ADR 144

Write it when stage 3 ships, as `kb/reference/adr/144-<slug>.md` with `type: reference/types/adr.md`, `status: accepted`, a description that discriminates it for retrieval, the numbered title and the decision date. Read `kb/reference/types/adr.md` first. Suggested title: *Collections declare permitted link labels in contract frontmatter*. The ADR amends the grammar ADR 019 describes, one body block per destination read by a model; mark ADR 019 as amended by it.

**Context** must carry both sets of problems.

Found in this session:

- A footer entry with a missing or undeclared label passes validation, and the pilot counts show how often it occurs in theory. Use the pilot counts, not the rough scan.
- The only detector was collection-conformance review, at one paid review per note. In the four theory notes reviewed on 2026-12-07, each review reported footer labels and each outcome was `warn`. State this as four observations, not as a rate.
- The permissions existed only as a body table. The validator had no declared way to read them, and the seven tables differ in column layout and in how they group labels.

From the proposal:

- Permission depends on the destination. The reference contract permits `derived-from` for a tracked source and not for a theory note, so a lookup in the shared catalogue cannot decide the case.
- ADR 019 gives the source collection authority over destinations and local labels. A global list would reject legitimate local labels and accept reserved labels at forbidden destinations.
- An unrecognised or missing declaration is not an empty permission set. A check that treats it as one gives a clean result that means nothing.
- The declaration warrants a verdict about permission only. Whether the evidence supports the asserted relation, whether an edge is reversed, and whether a local gloss changes a reserved meaning stay with semantic review.
- A formal use is recognised by declared position and syntax, not by finding a catalogue word. A malformed entry in a formal position must not pass as prose.
- Existing installations own their contracts. A library refresh must not rewrite them, and an unmigrated project must not start failing.

**Decision** states what shipped: the field and its entry shape; which rows and which surface it covers, and which were left out; that it replaces the body table where declared; the destination rules; the three findings and their warning severity; how coverage gaps are reported; the site hook; and the review handover with its limit to covered uses. State which choices in this plan remain open.

**Operativity path**, by consumer class and not by file, as the ADR type requires: the validator reads the field and warns; writers read it through the writing and connect skills, by instruction; reviewers receive it in the embedded contract and are told which uses the validator owns; site readers see it rendered by the hook; the revise workflow holds a candidate that adds one of the new warnings.

**Considered alternatives**, with why each lost: a regular Markdown table as the single declaration; a frontmatter list kept beside the table; collection-conformance review alone; one global label list. The proposal's Alternatives section has the arguments.

**Consequences** names what is easier (a free, deterministic footer check; one home for a collection's permissions; destination checking), what is harder (contract frontmatter grows; the published contract page depends on the site hook; a covered label check leaves collection review; a revise pass that adds a footer warning is held), and in its own paragraph where the decision stops: one contract migrated, one footer surface, warnings only, no judgment of meaning, and no experience yet of how installed projects adopt the field.

After the ADR, [extract the adopted part of the proposal](../instructions/extract-adopted-part-of-a-proposal.md): stages 1 to 3 leave it, its current-state anchor records the adoption, and stages 4 to 6 remain as the open part. Correct the sentence in `kb/work/linking-contract-consistency/README.md` that says the proposal compares two declaration formats. Then rescan for the old form once more, as the change packet requires, and record what the rescan finds.

## Commits

- Stage 1 alone, or with the change packet.
- Stage 2 as one commit: contract, writer guidance and site hook together.
- Stage 3 code, tests, the wrapper sentence and `validation-contract.md` together.
- ADR 144, the ADR 019 amendment note and the proposal extraction together, after stage 3. Put file counts and lists in this commit message, not in the ADR.
- Trailers: `Decision: ADR 144` on the commits that implement it, and `Model: <model id>` for an agent commit.

## Later stages

These stay in the proposal. Each returns to decision on a named trigger, not on a date.

- **Stage 4, review and repair theory footers.** Trigger: the pilot record exists. First decision for the operator: which frequent undeclared labels show a missing permission, and which map to an existing label. `foundation` is the first case. If theory's label set changes, update the separator probe in `kb/instructions/triage-collection-for-maintenance.md`, which carries its own copy of the thirteen names; that instruction is otherwise untouched by this work. The repair procedure is a new maintenance instruction; the operator has also raised a `maintenance/` subdirectory under `kb/instructions/` to hold it with the triage and retirement procedures.
- **Stage 5, remaining contracts and scaffold templates.** Trigger: stage 4 has shown that the theory warnings match the maintainer's reading of the contract. Decide then whether the workshop collection declares the field at all; its contract is deliberately loose and 87 files would warn. The reports contract permits "any durable collection, external", which is narrower than the wildcard `any` and needs its own destination rule. Template changes are scaffold-package changes and follow the editable-installation rule in `INSTALL.md`.
- **Stage 6, failing validation.** A separate operator decision, after every in-scope contract and formal surface is either checked or explicitly excluded.

Parked from the same session, and not part of this plan: adding stored collection warnings and a local-commitment body probe to the triage instruction, and a paragraph in the theory contract stating that a local commitment is not a premise.
