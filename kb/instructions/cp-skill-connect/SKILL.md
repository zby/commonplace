---
name: cp-skill-connect
description: Discover connections for a single artifact. Writes a connect-report under kb/workflow-state/data/current/connect/<collection>/ without mutating library artifacts or indexes. Use with an artifact path or artifact name.
type: types/instruction.md
user-invocable: true
allowed-tools: Read, Write, Grep, Glob, Bash, Skill
context: fork
---

# Connect — Discovery Only

Find candidate connections for a single artifact and write them to a **discovery report** at `kb/workflow-state/data/current/connect/<collection>/<artifact-name>.connect.md`. The report is the only retained write this skill performs. Do not edit the source artifact or its `connected:` field, other artifacts, indexes, collection files, or logs.

Connect reports are gitignored; they are immediate downstream context and can be regenerated from the source artifact plus current KB state.

The caller chooses the execution route. The type owns the report contract.
Use this skill for routing, setup, tool use, delegated skill calls, and file writes.
Use the loaded type spec for section meanings, quality standards, and the template.
If the skill and type both mention the same report-content rule, prefer the type.

## Input

Target: `$ARGUMENTS` — one artifact path or artifact name, optionally followed by `--profile <name>`. If none provided, ask which artifact to connect. Determine the source **collection** from the artifact's path (`kb/theory/` -> theory, `kb/reference/` -> reference, etc.).

## Execution route

- **Workjig worker**. When the launch brief supplies a frozen source and an answer file, use the brief for input and output. Read the source copy, the report type, the collection contract and project goals as directed. Apply Setup steps 4–6, Discovery, Reverse-edge candidates and Authored surfaces below. For raw text mark the report provisional. Write the report to the answer file only. The controller checks the source, validates and publishes. Stop after returning the candidate or a problem. Never launch another worker.
- **Caller with an explicit worker profile**. Resolve the artifact path and run `commonplace-connect <path> --profile <name>` once. The command needs headless harness state and network access. In a restricted sandbox request escalated execution up front. On zero exit and JSON status `published`, return `Report saved: <full path>` using `report`. Otherwise give the problem and available run path. Stop without substituting a different model or reusing an old report.
- **Interactive discovery**. With no worker brief or requested profile, follow the remaining instructions in this session.

## Setup

1. Determine the source collection from the target artifact's path (`kb/theory/...` -> `theory`, `kb/reports/retained/foo.md` -> `reports`, etc.). **Hard fail immediately if `kb/<source-collection>/COLLECTION.md` does not exist** — do not attempt discovery, do not fall back to defaults, do not soldier on. Report the missing file path to the user and stop. The COLLECTION.md is the only linking-rules surface; without it the skill has no authorised destinations or labels and any output would be invented.
2. Read the global [`connect-report`](../../types/connect-report.md) type spec before candidate discovery. It defines the report sections, quality standards, and template you will use while judging candidates.
3. Capture the target's bytes once in a private temporary `.md` file outside the workspace. Run `commonplace-note-hash <temporary-file>` and retain its output as `source_sha256`. Read that same unchanged copy fully and use it for all source-content judgments, including frontmatter and existing links. Resolve paths, links, and collection rules from the original target path, not the temporary path. If capture, reading, or hashing fails, stop without saving a report; never substitute a digest from a later read of the live target. Remove the temporary copy when done. Identify the source's claim, mechanism, implications, scope, and tensions. If it has no frontmatter (`text` file), continue discovery from its title/body and mark the report as provisional.
4. Read `kb/<source-collection>/COLLECTION.md` and find its **outbound-linking section** (heading varies — look for the one that names destinations and labels). If the frontmatter has an `outbound-links` field, that field is where the labels are: one entry per label, with the destinations where it is permitted and its reader need. It governs footer labels; the body section still holds the search guidance and posture. A contract without the field states its labels in the body, as before. Read the section and the field together as authoritative guidance — extract three things, regardless of whether the section is structured as per-destination blocks, a single labels table with a destinations column, prose, or any mix:
   - **Which local destination collections to prospect from this source** (and which are excluded), and whether the reserved `external` destination is authorized. The destination wildcard `any` includes `external`.
   - **Which labels are authorised for which source->destination pairs**, with the reader-need each label serves.
   - **Any direction or composition hints** — inverse-edge expectations, rare/common edges, frontloading posture, sub-agent invocation preferences. The skill below leans on these for reverse-edge candidates and for tightening prospecting on rare edges.

   This is the only linking-rules surface. There is no compiled topology and no separate vocabulary doc to consult.
5. Use the project’s `AGENTS.md` goals to decide whether a candidate is in scope; the collection contract decides whether its label is authorised. In a forked invocation, rely on inherited goals only if the runtime supplied them. Otherwise read the project’s goals before applying the scope check.
6. Use repo-local discovery only: curated indexes, scoped `rg`, and link following. Do not call external semantic-search tools or MCP search services; connect must work in Codex without external search state. Complete generated listings (`dir-index.md`, `<tag>-members.md`) are build-time site artifacts and do not exist in the repo (ADR 025).

## Discovery — per destination

`cp-skill-write` orients qualifying claims before drafting and checks for near-duplicates when a new write skips orientation. Connect handles post-write graph placement and runs the full prospecting procedure on every local destination collection the source's `COLLECTION.md` permits.

Active depth: **standard** (quick: index-only single pass; deep: full discovery, multiple passes, synthesis detection).

Capture discovery trace throughout — indexes read, actual query strings, candidate evaluations, and links followed. A trace with only keywords is insufficient.

When a candidate first appears, note which discovery surface exposed it, and note any later surface that exposes it again. The report's `Candidate origins` subsection records these per kept candidate; origins reconstructed after discovery are unreliable.

For **each local destination collection** authorised by the source's outbound section:

### 1. Decide breadth from the source COLLECTION.md's guidance

Use the outbound section's triggers, latitude cues, and direction hints to set prospecting breadth. If the source has no plausible match for a destination's trigger, note that in the trace and skip that destination.

The reserved `external` destination is authorization for already-known targets, not a prospecting surface. Do not search or browse the open web for candidates. If an external target was supplied by the user or is already present in loaded context, it may be evaluated under the collection's `external` rules; otherwise record that external prospecting is skipped.

### 2. Prospect using repo-local tools

In order of cost:

- **A brief is part of its document.** A match in a write brief `x.brief.md` ([write-brief type](../../types/write-brief.md)) counts as a match on `x.md`. Link the document, never the brief.
- **Curated heads.** Read the destination's `README.md` and, when the source carries `tags:`, the matching tag heads at `kb/tags/<tag>-README.md` — their editorial groupings and context phrases capture routing signal a flat listing misses. Heads are selective. Use their picks for orientation, not as a reason to skip a destination search.
- **Full titles listing.** Generate the complete claim-title surface for the destination collection once, fresh (nothing is stored, so nothing can go stale) — titles are claims in this KB, so this is the cheapest complete recall surface for candidate discovery, roughly a quarter of the description listing's size:

  ```bash
  rg -N --no-filename -m1 '^# (.*)' -r '$1' kb/<destination>/ --glob '*.md' --glob '!*.brief.md'
  ```

  The listing omits paths: a filename repeats its title, so paths double the listing. Resolve a path only for a title worth pursuing:

  ```bash
  rg -l -F -x '# <title>' kb/<destination>/
  ```

- **Scoped `rg` description listing.** Enumerate candidates at path + description resolution without loading a complete index:

  ```bash
  # whole destination
  rg '^description:' kb/<destination>/ --glob '*.md'
  # by tag: replace TAG with the literal kebab-case tag name
  rg -l0 '^tags:\s*\[\s*([^]]*,\s*)?TAG\s*(,|\])' kb/<destination>/ --glob '*.md' \
    | xargs -0 -r rg -N --with-filename --no-heading '^description:\s*' -r ''
  ```

  This matches whole names in the usual inline list, not every valid YAML spelling. Use it to find candidates, not to prove membership or absence. For tracked ingests use `kb/sources/ --glob '*.ingest.md'`; keep descriptions and body search available for untagged material. The `xargs -r` guard prevents an empty candidate list from starting another search.
- **`rg` body search.** Run focused queries for terms and adjacent concepts the source's claim foregrounds and the destination's outbound guidance suggests. Multiple queries; capture the actual query strings.

  ```bash
  rg -n "term" kb/<destination>/ --glob "*.md"
  ```

- **Link following.** From promising candidates, follow their existing links one hop, then re-filter. Look for clusters and chains the source should join.

### 3. Articulation test

Every candidate must complete: `[source] connects to [target] because [specific reason].` Keep the candidate only if an agent, or another intended KB consumer named by the collection contract, gains something concrete by following the link. The KB goal frame filters whether a plausible candidate is worth surfacing at all; candidate acceptance still depends on the articulation test and authorised labels.

### 4. Label the candidate from the destination's authorised set

Each authorised label carries a reader-need; pick the one whose reader-need matches the candidate connection's purpose, and record both label and a one-line context phrase in the report. The labels the source's outbound section authorises **for this specific destination** are the only options — do not propose labels outside that set. (Labels often appear in a single table with a destinations column, or as `outbound-links` frontmatter entries with a `destinations` list; filter to the labels whose destinations include the current target collection. A destination matches whole path components: `theory/definitions` covers that directory only.)

If a candidate passes the articulation test but **no authorised label fits**, it is either off-scope or a signal that the collection author should extend the authorisation. Move it to **Off-authorisation Candidates** in the report. Do not invent a label or downgrade to `see-also` to make it fit.

The label and context phrase are recorded *in the report* — connect does not write them anywhere else.

### Honour collection-specific posture

Some `COLLECTION.md` files declare global postures that constrain prospecting beyond the per-label rules. Examples to respect when present:

- **Frontloading** — outbound is exceptional. Do not propose broad `see-also` sprays from frontloaded collections; terms an executing consumer needs should be present in the artifact, not only linked.
- **Excluded destinations** — a collection may explicitly say "do not link into X" (commonly `kb/work/`). Don't surface candidates from excluded destinations even if they pass the articulation test.

Read these from the outbound section before prospecting, not after.

## Reverse-edge candidates

Not every useful link is authored from the source side. When the useful direction is inbound, prospect for artifacts elsewhere that should link to this target under their own `COLLECTION.md` rules. Surface those as Reverse-edge Candidates; do not edit the other artifacts.

The source COLLECTION.md often flags this directly — language like "the usual direction is inverse" or "primary edge is authored from another collection" tells you to look for reverse edges from the named direction. When such a hint is present, treat reverse-edge prospecting as a first-class pass for that destination, not an afterthought.

The skill does **not** edit those source artifacts or write draft links from them. It names the candidate reverse edges so the author of the source artifact (or a future connect run on the source) can decide whether to author the link.

## Authored surfaces

Snapshots in `kb/sources/` are immutable; their authored connection surface is normally the matching `.ingest.md`. For other non-authored artifacts, use the authored companion named by the collection contract, if one exists. If none exists, keep the suggestion in the connect report.

## Output

Before saving, check that the live target still has the captured bytes. If it changed or is no longer readable, stop and report that discovery must be rerun. Set the report's `source` to the workspace-relative target path and `source_sha256` to the digest computed from the copy you examined, including for frontmatter-free sources.

Save the report to `kb/workflow-state/data/current/connect/<source-collection>/<artifact-name>.connect.md`. `<artifact-name>` is the target's filename without its final `.md` and nothing else: `foo.md` gives `foo.connect.md`, and `foo.ingest.md` gives `foo.ingest.connect.md`. Dropping an inner suffix would overwrite another artifact's report. Use the loaded `connect-report` template (`type: types/connect-report.md`) and file-relative markdown links in the body. Once validation passes, tell the user: `Report saved: <full path>`.

Every section describes **candidate** signal for a future writer to act on. The connect skill does not author any of these edges into any artifact — the report is the entire connection deliverable.

- After saving, run `commonplace-validate <report path>` and fix every failure and warning. A missing section is a failure; a link that does not resolve is a warning.
- Write `None` for empty sections.
- Put traversal issues and durable follow-up signals in the report's `Maintenance Observations` section, not in a side file.

## Constraints

**Never** edit the target artifact, other artifacts, indexes, collection files, logs, or any library artifact — the report is the *only* connection output the skill produces. Every section is a candidate signal for future authoring, not committed state.

**Never** add "related" connections without specific reasoning. **Never** force connections — if no genuine connections exist, say so honestly. **Never** propose a label outside the destination's authorised set; route those to Off-authorisation Candidates.

**Always** capture discovery trace per destination. **Always** validate the saved report. **Always** read the source `COLLECTION.md`'s outbound-linking section, and its `outbound-links` frontmatter field when present, before prospecting — together they are the only authoritative linking-rules surface, regardless of how that section is internally structured.

## Maintenance observations

Use `Maintenance Observations` for report-local traversal observations that are not connection candidates. This is a best-effort signal inside a gitignored, regenerable report. A later explicit maintenance or triage step may promote entries from this section into durable local artifacts; connect does not do that promotion.
