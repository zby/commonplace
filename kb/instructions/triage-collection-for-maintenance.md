---
description: Use when a KB collection needs an automated, read-only maintenance triage report before retirement, relocation, consolidation, split, or rewrite work.
type: types/instruction.md
---

# Triage a collection for maintenance

Produce one read-only maintenance triage report for a KB collection under `kb/workflow-state/data/current/collection-triage/<collection>/`, separating verbatim automatic edits from changes that require stronger judgment or operator approval.

## Scope and authority

- **Consumer:** Executed unattended by a lightweight worker (such as `hydrogen`) as the read-only discovery step of a collection-maintenance workflow. Downstream procedures own execution: `commonplace-relocate-note` for moves (note: moves orphan review results, so `kb/instructions/retire-artifact.md` step 9 applies afterwards), `kb/instructions/retire-artifact.md` for retirements, and `cp-skill-edit` / `cp-skill-revise` for rewrites.
- **Inputs:**
  - `collection` (default: `theory`)
  - `subset` (optional path relative to `kb/<collection>/`, e.g., `questions` or `evidence`)
  - `run-id` (optional caller token appended to the report filename)
- **Read-only boundary:** The **only** file you may write is the single report file defined in Stage 4. Never edit any tracked file, `README.md`, `COLLECTION.md`, `properdocs.yml`, `kb/log.md`, or review state; never run mutating `git` commands or `commonplace-relocate-*`; never revert pre-existing working-tree changes; never stop to ask questions.

## Prerequisites

Stop without writing a report and report the missing precondition if any of these fail:

- Working directory is the repository root.
- `kb/<collection>/COLLECTION.md` exists.
- `## Collection rules` below has a subsection for `<collection>`.
- The resolved target path (`kb/<collection>` or `kb/<collection>/<subset>`) exists inside `kb/<collection>/`.

## Steps

### Stage 0 — Capture provenance and working-tree baseline

Run and retain verbatim in context:

```bash
date +%Y-%m-%d
git rev-parse HEAD
git rev-parse --short=9 HEAD
git status --short
```

Set `dirty-tree: true` if `git status --short` lists any path inside the resolved target scope; otherwise `false`. Keep the full `git status --short` output to compare at verification.

### Stage 1 — Deterministic pre-scan (no full body reads yet)

Run only commands backed by the resolved scope (using `kb/<collection>` when `subset` is omitted, or `kb/<collection>/<subset>` when provided) and the exempt-file filters in `## Collection rules`:

1. **Validate structure:** Run `commonplace-validate <scope>` (pass `kb/<collection>` for a whole collection, or explicit `.md` paths for a small subset). Record the summary counts and keep only failing or warning file paths.
2. **Collect description inventory:**
   ```bash
   rg '^description:' <scope> --glob '*.md' --glob '!README.md' --glob '!COLLECTION.md' --glob '!*.brief.md' --glob '!types/**'
   ```
   Also list any non-exempt `.md` files in `<scope>` that lack a `description:` line (or frontmatter).
3. **Collect word counts** (ignore line counts — paragraphs are single lines):
   ```bash
   find <scope> -name '*.md' ! -name 'README.md' ! -name 'COLLECTION.md' ! -name '*.brief.md' ! -path '*/types/*' -exec wc -w {} + | sort -n
   ```
4. **Run collection-specific mechanical probes** listed in `## Collection rules` for `<collection>`.

Count total non-exempt files scanned (`files-scanned`).

### Stage 2 — Build a bounded shortlist

Scan the description inventory in batches of 60–100 lines alongside Stage 1 outputs. Treat size and regex hits as **hints**, not automatic verdicts.

Shortlist a file when it has a Stage 1 defect/hint **or** its title, description, or sibling cluster indicates one of:

1. **Retire:** claim appears subsumed by a stronger sibling, tied to a retired/unused feature, or a raw pattern observation without a mechanism.
2. **Relocate or rename:** content kind fails the collection's placement test and belongs in another collection or subdirectory (see `## Collection rules`).
3. **Consolidate cluster:** a subdirectory or sibling group of thin, parallel cards better served by one reference checklist or synthesis note.
4. **Split:** long note (`> 1400` words, excluding `synthesis` notes and `definitions/` unless clearly overloaded) whose description bundles multiple independent claims or mixes theory with local status.
5. **Rewrite or refresh:** useful claim paired with stale concrete references, weak framing, or a mismatch between title and contribution.
6. **Automatic edit candidate:** unambiguous mechanical defect matching the strict gate in Stage 3.

**Inspection cap:** Inspect at most **35 files in full** per run. If the shortlist exceeds 35, prioritize in this order:
1. Validator failures and missing-frontmatter files
2. Stale-reference probe hits
3. Very short notes (`< 180` words) and obvious misplacement/cluster candidates
4. Remaining semantic shortlist items (shortest or least-connected first)

Record any unread shortlisted paths under `## Pending (capped)` and set `coverage: partial`. Set `coverage: complete` only when every shortlisted file was inspected.

### Stage 3 — Inspect every shortlisted file in full

**Never classify a file under Retire, Relocate or rename, Consolidate clusters, Split, or Substantial rewrite or refresh from its title or description alone.**

For each shortlisted file (up to the cap):

1. **Read the full file.**
2. **Apply the brief guard.** If frontmatter has `brief:` or a sibling `<stem>.brief.md` exists, read the brief. Clear **only** the aspect the brief explicitly commissions (for example, an intentional minimal skeleton); keep any independent defect (such as a broken link or stale artifact reference).
3. **Check live dependents.** Search inbound links outside `kb/workflow-state/`, `kb/reports/`, and `kb/work/`:
   ```bash
   rg -n '<filename-stem>\.md' kb/ -g '!kb/workflow-state/**' -g '!kb/reports/**' -g '!kb/work/**'
   ```
   Confirm the resolved target and distinguish **note-to-note live dependents** (which import a term, claim, premise, or anchor) from `README.md`/tag-head listings and `kb/sources/` dated records. Record the live-dependent count and what dependents rely on; leave exhaustive per-reference rewrites to `kb/instructions/retire-artifact.md`.
4. **Verify successors before recommending Retire.** Open the proposed successor note and confirm its text actually states the claim. Record any unique claim or nuance that must be extracted first. For retired-feature claims, cite evidence that the feature is actually retired or unused.
5. **Apply the automatic-edit gate.** Put an item in `## Automatic edits` **only if all four hold**:
   - the change is purely local and mechanical (no claim, scope, relation-label choice, or title/anchor change);
   - the exact existing line(s) and exact replacement line(s) are uniquely determined by a cited contract;
   - no live dependent's imported premise or anchor changes;
   - `commonplace-validate` (or the relevant landing validator) verifies the result.
   Route relation-label selection (such as unlabeled footer bullets), `title-as-claim` additions, and heading/prefix edits to judgment sections, never `## Automatic edits`.
6. **Group shared contract issues by cause.** Emit one entry under `## Collection-level or contract issues` only when evidence identifies a shared contract or collection-rule mismatch across multiple notes (do not collapse unrelated note defects merely because they share a symptom).
7. **Prefer precision over volume.** Do not invent minor style quibbles to populate sections.

### Stage 4 — Write the triage report

Create parent directories if needed and write the report to a **new, non-existing** file:

`kb/workflow-state/data/current/collection-triage/<collection>/<YYYY-MM-DD>-<short-sha>[-<subset-slug>][-<run-id>].md`

If that path already exists, append `-2`, `-3`, etc.; never overwrite an earlier report. Use repo-root paths (`kb/...`). Do not add topic `tags:` or a `Relevant Notes:` footer (`kb/workflow-state/COLLECTION.md`). Omit empty sections or write `None`.

```markdown
---
description: "Maintenance triage report for <scope>"
collection: <collection>
scope: <resolved repo-root scope>
date: "<YYYY-MM-DD>"
commit: "<full 40-char git HEAD SHA>"
dirty-tree: <true|false>
coverage: <complete|partial>
files-scanned: <integer>
---

# Maintenance triage: <scope> (<YYYY-MM-DD>)

> If `dirty-tree: true`, downstream passes must recheck cited text against current files before acting.

## Automatic edits

Verbatim mechanical replacements passing the Stage 3 automatic-edit gate.

- **`<repo-root path>`** — `<edit kind>`
  - Old: `<exact existing line or span>`
  - New: `<exact replacement line or span>`
  - Contract / check: `<rule cited and validation command>`

## Retire

- **`<repo-root path>`**
  - Reason: <subsumed | retired-feature | unanchored-stub | out-of-scope> — <concrete evidence>
  - Successor: `<repo-root path>` (verified at `<section/claim>`) | none
  - Unique residue to extract first: <specific passage/claim, or `none verified`>
  - Live dependents: `<N>` note-to-note (`<what they import>`), `<M>` nav/tag, `<K>` sources
  - Open prerequisites: <unresolved extraction, archive, or redirect decision, or `none`>

## Relocate or rename

- **`<repo-root path>`** -> **`<exact destination path including filename>`**
  - Reason: <placement rule failing at source and holding at destination>
  - Live dependents: `<N>` note-to-note (`<key imports or anchors>`)
  - Post-move follow-up (separate commit): <e.g., H1 update, destination `README.md` listing, or `none`>

## Consolidate clusters

- **`<cluster directory or exact member paths>`** (`<N>` files)
  - Proposed target: `<existing verified path or proposed new path and kind>`
  - Overlap: <shared proposition or checklist nature>
  - Standalone exceptions to relocate out first: <paths or `none`>
  - Preserve: <distinct passages, claims, or anchors relied on by dependents>

## Split

- **`<repo-root path>`** (`<words>` words)
  - Bundled claims or roles: <2+ distinct claims/roles found in body>
  - Proposed pieces: <title/scope per piece>
  - Live dependents: `<N>` (note any section anchor links)

## Substantial rewrite or refresh

- **`<repo-root path>`**
  - Defect kind: <stale-framing | missing-mechanism | claim-body-mismatch | unlabeled-footer-set>
  - Evidence: <exact stale references or quoted passages>
  - Preserve: <claims/terms imported by live dependents>
  - Suggested route: `cp-skill-edit` (bounded refresh) | `cp-skill-revise` | `cp-skill-write-multistage`

## Collection-level or contract issues

- **<Short issue name>** (`<N>` affected files)
  - Shared cause: <specific contract or collection-rule mismatch>
  - Sample paths: <3–5 paths>
  - Suggested action: <e.g., log in `kb/log.md` rather than batch-editing notes>

## Needs operator judgment

- **`<repo-root path>`**
  - Options: `<Option A>` vs. `<Option B>`
  - Evidence: <concise observations>
  - Deciding question: <one concrete question>

## Checked and cleared

List only brief-protected notes or recurring false positives worth suppressing in later runs (not every cleared hint).

- `<repo-root path>` — `<reason cleared>`

## Pending (capped)

Include only when `coverage: partial`. List exact unread shortlisted paths in priority order.

## Scan trace

- Validator: `<commonplace-validate summary counts and failing/warning paths>`
- Probes run: `<commands and hit counts>`
- Tree status: `<clean | pre-existing dirty paths | unexpected diff paths>`
```

## Collection rules

### `theory` (`kb/theory/`)

- **Exempt files:** `COLLECTION.md`, `README.md`, `*.brief.md`, `types/*`. Classify subdirectories relative to `kb/theory/` even when `subset` is set.
- **Placement test:** After every named system choice is recoverably scoped, a substantive transferable claim about the design space must remain.
- **Subdirectory expectations:**
  - `kb/theory/` root: transferable claim notes.
  - `kb/theory/definitions/`: transferable vocabulary definitions (exempt from claim-title and long-note split hints).
  - `kb/theory/questions/`: standing cross-cutting theoretical questions (exempt from claim-title rules; must be listed in `kb/theory/questions/README.md`).
  - `kb/theory/proposals/`: finished unadopted theory carrying `type: theory/types/theory-proposal.md`.
  - `kb/theory/evidence/`: bounded empirical/trace casebooks with a theory-facing inference.
- **Relocation targets:**
  - Worked example, ELI5 explainer, static reply, or static reference checklist -> `kb/notes/`
  - Executable procedure or operational checklist -> `kb/instructions/`
  - Raw brainstorming, unfinished exploration, or active scratch work -> `kb/work/`
  - Standing cross-cutting question at root -> `kb/theory/questions/`
  - Pure Commonplace selection or current-state description -> `kb/reference/`
  - Unadopted Commonplace system design -> `kb/reference/proposals/`
- **Mechanical probes (Stage 1 step 4):**
  - Stale early-Commonplace commands/docs (case-sensitive):
    ```bash
    rg -n 'WRITING\.md|(^|\s|`)/(connect|validate|convert)\b' <scope> --glob '*.md' --glob '!*.brief.md'
    ```
  - Hyphen separator on already-labeled footer bullets (candidate for verbatim automatic edit ` - ` -> ` — ` once verified against authorized `kb/theory/COLLECTION.md` labels):
    ```bash
    rg -n '^- \[.*\]\(.*\) - (extends|grounds|enables|exemplifies|mechanism|contradicts|contrasts|defined-in|evidenced-by|derived-from|abstracted-from|operationalized-from|see-also):' <scope> --glob '*.md' --glob '!*.brief.md'
    ```
  - Questions missing from `kb/theory/questions/README.md` (when `kb/theory/questions/` is in scope): compare filenames in `kb/theory/questions/` against `kb/theory/questions/README.md` (missing entry is a valid automatic edit).

## Verify

- Report exists at the Stage 4 path and did not overwrite a prior report.
- `coverage` matches reality (`partial` whenever `## Pending (capped)` is non-empty).
- Every item in `Retire`, `Relocate or rename`, `Consolidate clusters`, `Split`, and `Substantial rewrite or refresh` was read in full in Stage 3, with brief-guard and dependent checks performed.
- `git status --short` output is identical to the Stage 0 baseline. If it differs, record the differing paths in `## Scan trace` and do **not** revert anything.

---

Relevant Notes:

- [Content routing](../reference/content-routing.md) — operates-on: cross-collection placement rules distilled into relocation targets
- [Commands](../reference/commands.md) — operates-on: `commonplace-validate` and `commonplace-relocate-note` interfaces referenced in the scan and handoff
