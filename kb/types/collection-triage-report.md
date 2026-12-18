---
type: types/type-spec.md
name: collection-triage-report
description: "Read-only maintenance triage report for a KB collection, separating verbatim automatic edits from judgment-requiring dispositions"
schema: ./collection-triage-report.schema.yaml
---

# Collection triage report

A collection triage report records one read-only maintenance scan over a KB collection or subset. It classifies candidate maintenance actions by disposition and separates verbatim mechanical edits from changes requiring stronger judgment or operator approval.

Use `collection-triage-report` for collection-wide or subset maintenance discovery written under `kb/workflow-state/data/current/collection-triage/<collection>/`. Use [`connect-report`](./connect-report.md) for link discovery on a single artifact, and [`review-result`](./review-result.md) for judging one artifact against a single review criterion.

Every entry in a collection triage report is a **candidate** for a downstream pass, not a committed edit. Because the report is workflow state rather than a library note, it carries no discovery `tags` and no `Relevant Notes:` footer. Use repo-root paths (`kb/...`) in backticks rather than relative Markdown links so downstream passes can consume paths directly.

## Frontmatter

| Field | Required | Use |
|---|---:|---|
| `type` | Yes | `types/collection-triage-report.md` |
| `description` | Yes | One-line summary naming the scanned scope |
| `collection` | Yes | Collection slug (for example `theory`) |
| `scope` | Yes | Resolved repo-root path scanned (`kb/<collection>` or `kb/<collection>/<subset>`) |
| `date` | Yes | Scan date (`YYYY-MM-DD`) |
| `commit` | Yes | Full 40-character Git `HEAD` SHA at scan start |
| `dirty-tree` | Yes | `true` when any path inside `scope` had uncommitted changes at scan start; `false` otherwise |
| `coverage` | Yes | `complete` when every shortlisted file was inspected; `partial` when capped |
| `files-scanned` | Yes | Count of non-exempt files scanned in `scope` |

## Section contract

Lead with the next decision or action and its reason (or say no action is supported). Give distinct file counts for inventory, shortlist, full inspection and pending. An empty disposition describes inspected candidates only. Put verbatim automatic edits after the dispositions.

- **`## Automatic edits`** (always present): Verbatim mechanical replacements only. Every entry must give exact existing text (`Old`), exact replacement text (`New`), and the cited contract plus validation command. Wrap quoted `Old`/`New` text in inline backticks or unindented fenced blocks so quoted relative links do not trigger link-health warnings. Exclude any edit that changes a claim, scope, heading/anchor, trait, or relation label.
- **Disposition sections** (omit if empty, or write `None`):
  - **`## Retire`** — path, reason (`subsumed`, `retired-feature`, `unanchored-stub`, or `out-of-scope`) with evidence, verified successor path (or `none`), unique residue to extract first, live-dependent summary (note-to-note imports vs. nav/tag vs. sources), and open prerequisites.
  - **`## Relocate or rename`** — source path -> exact destination path including filename, failing/matching placement rule, live-dependent summary, and post-move follow-up for a separate commit.
  - **`## Consolidate clusters`** — cluster directory or member paths, existing verified target or proposed new target, shared overlap, standalone exceptions to relocate out first, and distinct passages or anchors to preserve.
  - **`## Split`** — path and word count, bundled claims or roles, proposed pieces, and live dependents (noting any section anchor links).
  - **`## Substantial rewrite or refresh`** — path, defect kind (`stale-framing`, `missing-mechanism`, `claim-body-mismatch`, or `unlabeled-footer-set`), exact evidence, claims/terms imported by live dependents to preserve, and suggested downstream route (`cp-skill-edit`, `cp-skill-automated-revision`, or `cp-skill-write-multistage`).
  - **`## Collection-level or contract issues`** — systemic issues across multiple files only when evidence shows a shared contract or collection-rule cause, with affected count, sample paths, and suggested action (for example logging in `kb/log.md`).
  - **`## Needs operator judgment`** — ambiguous cases listing two concrete options, evidence, and one deciding question.
  - **`## Checked and cleared`** — brief-protected notes or recurring false positives worth suppressing in later runs (not every cleared hint).
- **`## Pending (capped)`** (required when `coverage: partial`; omit when `complete`): Exact unread shortlisted paths in priority order for continuation.
- **`## Scan trace`** (always present): Validator summary counts and failing/warning paths, probes run with hit counts, and working-tree status (`clean`, pre-existing dirty paths, or unexpected diff paths).

The scan trace accounts for every in-scope probe-hit path by disposition, clearance or pending status; it may refer to a group already listed above. Name inspected paths compactly and record sibling comparisons, including a reason to keep distinct notes. Separate counts of distinct referring paths from imports verified in a named passage; do not infer a live-dependent count from search hits.

When `dirty-tree: true`, include a notice under the H1 that downstream passes must recheck cited text against current files before acting.

## Template

```markdown
---
type: types/collection-triage-report.md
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

<Next decision or action and why. Inventoried N; shortlisted S; inspected I; pending P.>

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
  - Suggested route: `cp-skill-edit` (bounded refresh) | `cp-skill-automated-revision` | `cp-skill-write-multistage`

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

- `<repo-root path>` — `<reason cleared>`

## Pending (capped)

- `<repo-root path>`

## Automatic edits

- **`<repo-root path>`** — `<edit kind>`
  - Old: `<exact existing line or span>`
  - New: `<exact replacement line or span>`
  - Contract / check: `<rule cited and validation command>`

## Scan trace

- Inspection and probe accounting: <paths or references to groups above; sibling comparison outcome>
- Validator: `<commonplace-validate summary counts and failing/warning paths>`
- Probes run: `<commands and hit counts>`
- Tree status: `<clean | pre-existing dirty paths | unexpected diff paths>`
```

---

Relevant Notes:

- [ADR 087 — Source and report types are global library types](../reference/adr/087-source-and-report-types-are-global-library-types.md) — depends-on: establishes that workflow-produced report types live in global `kb/types/` rather than inside a single collection
- [Collections and types](../reference/collections-and-types.md) — see-also: how path-valued `type:` fields resolve to global type specs and schemas
