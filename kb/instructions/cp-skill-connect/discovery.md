---
type: types/instruction.md
description: "Use inside a commonplace-connect Workjig launch to discover candidate links and topic tags for the supplied frozen source and return a report."
---

# Discover candidate connections

Write one discovery report that helps a future writer decide which links serve a concrete reader need and which topics the artifact substantively addresses.

The Workjig brief supplies the source copy, original path, collection contract, report metadata and final report location. Use the designated answer file only. If blocked, use the named problem file. The controller checks the source, validates the answer and saves it. Never launch another worker or invoke the skill.

## Setup

1. Read the complete frozen copy. Identify the source's claim, mechanism, implications, scope and tensions. Resolve links from the original path. For text without frontmatter use its title and body and mark the report provisional.
2. Read the [connect report type](../../types/connect-report.md) for section meanings, quality standards and template. Use the brief's source line and metadata.
3. Identify the source collection from the original path under `kb/`. Stop with a problem if its contract is missing.
4. Read `kb/<source-collection>/COLLECTION.md` and find its **outbound-linking section** (heading varies — look for the one that names destinations and labels). If the frontmatter has an `outbound-links` field, that field is where the labels are: one entry per label, with the destinations where it is permitted and its reader need. It governs footer labels; the body section still holds the search guidance and posture. A contract without the field states its labels in the body, as before. Read the section and the field together as authoritative guidance — extract three things, regardless of whether the section is structured as per-destination blocks, a single labels table with a destinations column, prose, or any mix:
   - **Which local destination collections to prospect from this source** (and which are excluded), and whether the reserved `external` destination is authorized. The destination wildcard `any` includes `external`.
   - **Which labels are authorised for which source->destination pairs**, with the reader-need each label serves.
   - **Any direction or composition hints** — inverse-edge expectations, rare/common edges, frontloading posture, sub-agent invocation preferences. The skill below leans on these for reverse-edge candidates and for tightening prospecting on rare edges.

   This is the only linking-rules surface. There is no compiled topology and no separate vocabulary doc to consult.
5. Use the project’s `AGENTS.md` goals to decide whether a candidate is in scope; the collection contract decides whether its label is authorised. In a forked invocation, rely on inherited goals only if the runtime supplied them. Otherwise read the project’s goals before applying the scope check.
6. Use repo-local discovery only: curated indexes, scoped `rg`, and link following. Do not call external semantic-search tools or MCP search services; connect must work in Codex without external search state. Complete generated listings (`dir-index.md`, `<tag>-members.md`) are build-time site artifacts and do not exist in the repo (ADR 025).

## Choose how to search

The source and this KB may describe the same problem in very different terms. A search using the source's vocabulary can miss the relevant work. Decide how to handle that risk using what you learn about the source and how this KB organizes knowledge. Keep the same standard for recommending a link. Finding none is fine.

After understanding the source and before choosing searches, read the optional `discovery` fields at the top of the permitted destinations' `COLLECTION.md` files. They describe local navigation and approximate costs (Markdown file count and kilobytes of titles without paths). They do not change link permissions. If absent, use the local landing. Choose a bounded search for each destination; a lead is not an obligation to continue.

A large or fast-growing collection can dominate search results without offering the most useful connections. Decide how much effort to spend on each collection by what it offers the reader, not by how many matches it returns. Consider whether another collection explains the same problem more directly.

## Discover topic tags once per source

Consider tag membership even when the source has no tags or no useful links. Check whether the authored artifact's collection and type permit tags. For a source snapshot, consider the future ingest, never the snapshot. If tagging is inapplicable, write `None` under `Tag Membership`.

When tags are permitted, follow [Discover topic tags](../discover-topic-tags.md). Reuse those guides for link discovery where permitted.

Recommend supported assignments in `Tag Membership`. For an existing artifact, report missing tags and concrete doubts about current assignments, not a restatement of its tags. For a snapshot, explain what the ingest would need to address for each recommendation to hold. A mention, a source-specific search term or a linked note's tags do not establish fit. No quota; record the menu and heads consulted in the trace.

## Discovery — per destination

`cp-skill-write` orients qualifying claims before drafting and checks for near-duplicates when a new write skips orientation. Connect handles post-write graph placement and considers every local destination collection the source's `COLLECTION.md` permits.

Active depth: **standard** (quick: index-only single pass; deep: full discovery, multiple passes, synthesis detection).

Capture discovery trace throughout — indexes read, actual query strings, candidate evaluations, and links followed. For title searches, distinguish a complete listing read from filtered or partial results. A trace with only keywords is insufficient.

When a candidate first appears, note which discovery surface exposed it, and note any later surface that exposes it again. The report's `Candidate origins` subsection records these per kept candidate; origins reconstructed after discovery are unreliable.

For **each local destination collection** authorised by the source's outbound section:

### 1. Decide breadth from the source COLLECTION.md's guidance

Use the outbound section's triggers, latitude cues, and direction hints to set prospecting breadth. If the source has no plausible match for a destination's trigger, note that in the trace and skip that destination.

The reserved `external` destination is authorization for already-known targets, not a prospecting surface. Do not search or browse the open web for candidates. If an external target was supplied by the user or is already present in loaded context, it may be evaluated under the collection's `external` rules; otherwise record that external prospecting is skipped.

### 2. Prospect using repo-local tools

Use native search tools when shell commands are unavailable. Choose the most useful combination of the following routes. Record actual queries and limits on coverage; recover truncated results if claiming a complete scan.

- **A brief is part of its document.** A match in a write brief `x.brief.md` ([write-brief type](../../types/write-brief.md)) counts as a match on `x.md`. Link the document, never the brief.
- **Curated heads.** Read the destination's `README.md` and, when the source carries `tags:`, the matching tag heads at `kb/tags/<tag>-README.md` — their editorial groupings and context phrases capture routing signal a flat listing misses. Heads are selective. Use their picks for orientation, not as a reason to skip a destination search.
- **Titles.** Choose between searching selected titles and reading the complete listing. To generate a fresh path-free listing:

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

- **Incoming links.** Other artifacts may already discuss this one in different terms. A body search for its filename can reveal those discussions. An incoming link does not by itself justify a reciprocal link.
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

Return the complete Markdown report in the answer file. Resolve links relative to the final report location in the brief. Use `None` for empty sections. Record any skipped searches and their effect on coverage.

## Constraints

**Never** edit the target artifact, other artifacts, indexes, collection files, logs, or any library artifact — the report is the *only* connection output the skill produces. Every section is a candidate signal for future authoring, not committed state.

**Never** add "related" connections without specific reasoning. **Never** force connections — if no genuine connections exist, say so honestly. **Never** propose a label outside the destination's authorised set; route those to Off-authorisation Candidates.

**Always** capture discovery trace per destination. **Always** read the source `COLLECTION.md`'s outbound-linking section, and its `outbound-links` frontmatter field when present, before prospecting — together they are the only authoritative linking-rules surface, regardless of how that section is internally structured.

## Maintenance observations

Use `Maintenance Observations` for report-local traversal observations that are not connection candidates. This is a best-effort signal inside a gitignored, regenerable report. A later explicit maintenance or triage step may promote entries from this section into durable local artifacts; connect does not do that promotion.
