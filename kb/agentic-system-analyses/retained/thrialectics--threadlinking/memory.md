---
type: agentic-system-analyses/types/agentic-system-memory-report.md
description: "Threadlinking's retained decision text, edit-path bookkeeping and selective recall through CLI, hooks and MCP."
run-id: AAS-2026-12-21-threadlinking-0f07283476dd-01
source-identity: "https://github.com/thrialectics/threadlinking"
reviewed-boundary: "7ebdea7cb25f650f0a2970a7cc89275bf265d1a9"
---

# Threadlinking memory report

## Boundary and evidence

At [the frozen boundary](boundary.md#boundary-and-evidence), Threadlinking's memory loop includes the operations that admit caller-supplied reasons and edit-path events, maintain their local stores, and expose them to subsequent invocations. It includes the shipped instructions and setup code insofar as they direct those operations. It does not include Claude's conversation storage, context assembly, permissions or model execution, nor the implementations of Vectra and Transformers.js. No deployed package, model cache, external reader of exported copies, hook trace, or evaluation result was supplied. The findings establish code paths and intended use, not successful delivery into a model window, compliance, or better decisions.

The table distinguishes source reads and call-site searches at SRC-1 from the supplied runtime account. Routes link to the supplied record where its referent already covers the operation.

| Entry or operation | Direct evidence and coverage | Record or limit |
|---|---|---|
| Entrypoints and dispatch | SRC-1 `package.json`, `src/index.ts`, `src/mcp/index.ts`, `src/mcp/server.ts`: checked CLI registration and the 14 stdio tools. Both `status` surfaces announce features, not retained state; CLI `status` listing analytics/export does not register them as CLI commands (SRC-1 `src/commands/status.ts`). | Runtime launch account; memory-bearing branches below. |
| Create, snippet, attach/detach | SRC-1 `src/core/operations/create.ts`, `src/core/operations/snippet.ts`, `src/commands/snippet.ts`, `src/core/operations/attach.ts`, `src/mcp/server.ts`, `commands/threadlink.md`. | [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet), [RT-RTE-file-association](runtime.md#rt-rte-file-association), [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads). |
| Install and host instructions | SRC-1 `src/commands/init.ts`, `src/core/ignore.ts`, `CLAUDE.md`, `README.md`, `skills/threadlinking/SKILL.md`, `skills/thread-review/SKILL.md`, `commands/context.md`, `commands/explain.md`, `src/mcp/server.ts`. | [RT-RTE-install-integration](runtime.md#rt-rte-install-integration), [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance); actual settings merge, binary resolution, host context and grants unknown. |
| Edit hook, direct `track`, session hook and direct `context` | SRC-1 `src/commands/init.ts`, `src/commands/track.ts`, `src/commands/context.ts`, `src/core/storage.ts`. | [RT-RTE-track-pending](runtime.md#rt-rte-track-pending), [RT-RTE-session-context](runtime.md#rt-rte-session-context); plain hook output differs from direct JSON. |
| Requested list, show, explain and keyword search | SRC-1 `src/core/operations/list.ts`, `src/core/operations/show.ts`, `src/core/operations/explain.ts`, `src/core/operations/search.ts`, `src/commands/list.ts`, `src/commands/show.ts`, `src/commands/explain.ts`, `src/commands/search.ts`, `src/mcp/server.ts`. | [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall); actual projections and budgets below. |
| Analytics and export | SRC-1 `src/core/operations/analytics.ts`, `src/core/operations/export.ts`, `src/mcp/server.ts`, `README.md`. | [MEM-RTE-analytics-read](#mem-rte-analytics-read), [MEM-RTE-export-read](#mem-rte-export-read); no shipped export re-import consumer established. |
| Semantic search and index refresh | SRC-1 `src/core/operations/semantic.ts`, `src/core/operations/snippet.ts`, `src/embeddings/index.ts`, `src/embeddings/embedder.ts`, `src/commands/semantic-search.ts`, `src/mcp/server.ts`. | [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query), [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh); weights, cache identity, embedding input truncation by dependency and retrieval quality uninspected. |
| Update, rename, delete, clear, relate/unrelate, audit, prune, `list --clear-pending` | Dispatch and adapter split checked against SRC-1 `src/index.ts`, `src/mcp/server.ts`, `src/commands/update.ts`, `src/commands/rename.ts`, `src/commands/delete.ts`, `src/commands/clear.ts`, `src/commands/audit.ts`, `src/commands/list.ts`, `src/core/operations/relate.ts`, `src/core/operations/delete.ts`, `src/core/operations/audit.ts`, `src/core/operations/prune.ts`, `src/core/operations/list.ts`. | [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads); audit apply's report is not a commit receipt. |
| Migration and programmatic operations | SRC-1 `src/core/index.ts`, `src/core/operations/index.ts`, `src/core/storage.ts`, `src/core/operations/show.ts`, `src/embeddings/index.ts`, `package.json`; searched `src` and `tests` for consumers. | [RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store); compatibility writers are alternate capabilities, not a third deployed access path. |
| Evaluation | SRC-1 `.github/workflows/ci.yml`, `tests/lifecycle.test.ts`, `tests/audit.test.ts` (selected bodies); `tests/operations.test.ts` (test names). Other test coverage is supplied by the boundary inventory. | Expected stored fields, file-based retrieval and apply-time safety are tested in source; no passing results or closed feedback loop inferred. |

## Core ideas

**File lookup retrieves a thread, not a file's individual decisions.** The organized material is caller-supplied prose plus selectors. A thread links paths independently of snippets, so even a precise path match can retrieve unrelated decisions in the same project thread. Tags can narrow show; the file-explanation path does not use them to select snippets. Stored source labels, timestamps and optional URLs are provenance cues, not verification. The content reaches a reader as data that can inform a decision, not a policy that the reader must apply. See [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions), [MEM-OBJ-linked-files](#mem-obj-linked-files) and [MEM-BAP-decision-recall](#mem-bap-decision-recall). (SRC-1 `src/core/types.ts`, `src/core/operations/explain.ts`, `src/core/operations/show.ts`, `src/core/operations/snippet.ts`.)

> snippets: thread.snippets || [],
> --- `src/core/operations/explain.ts`

**Startup offers cues; later detail is requested.** Startup text favors thread IDs and a few pending basenames, not snippet replay. Explicit lookup can bring reasons back in a later invocation. The selectors bound different units (threads, snippets, lines, characters, path entries), not a total model-token budget. Neither the hook shell process nor the stdio process is an isolated reasoning frame: each receives narrow inputs, performs operations without a chat model, and returns values, not a frame or a live reference. A printed ID is usable in a new call, not a handle that the window resolves automatically. See [RT-RTE-session-context](runtime.md#rt-rte-session-context), [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall), [MEM-ABS-window-compaction](#mem-abs-window-compaction). (SRC-1 `src/commands/context.ts`, `src/commands/init.ts`, `src/mcp/index.ts`, `src/mcp/server.ts`.)

**Selection can depend on a derivative that is out of date.** Semantic recall ranks retained vectors, then reads current thread content; neither the readable indexed preview nor a percent-like score warrants the returned rationale. Edit events separately produce a queue of paths for possible attachment, not reasons. Neither transformation turns success or failure in past work into tested guidance. See [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh), [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query) and [MEM-OBJ-pending-file](#mem-obj-pending-file). (SRC-1 `src/commands/track.ts`, `src/core/operations/semantic.ts`, `src/mcp/server.ts`.)

## Shared records

### Components

none declared in this member

### Operative objects

#### MEM-OBJ-snippet-content
Label: Snippet content

Natural-language caller text in a per-thread JSON file under `~/.threadlinking/threads/`. A person, host assistant, or selected input file can supply the words; core trims, sanitizes and caps them. Original provenance is not inferred from the adapter. Show/explain/export may deliver the text, keyword search tests it, and indexing encodes it. This is the reason-bearing result of [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet), not that route or a transcript automatically retained by it. (SRC-1 `src/core/types.ts`, `src/core/operations/snippet.ts`, `src/commands/snippet.ts`.)

> const snippetContent = sanitizeString(input.content.trim(), MAX_SNIPPET_LENGTH);
> --- `src/core/operations/snippet.ts`

#### MEM-OBJ-snippet-metadata
Label: Snippet provenance and tags

Fields alongside content in the same JSON: software-issued `timestamp`, supplied or environment/default `source`, caller tags normalized by the write path, and optional CLI-supplied URL validated for format/scheme, not dereferenced as evidence. Formal-symbolic tags control exact case-insensitive tag selection; timestamps order export timelines; source and URL are descriptive labels/pointers for readers. MCP show/explain expose source and tags but not snippet timestamps or URLs. Distinct from the reason text and from the act of capture in [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet). (SRC-1 `src/core/types.ts`, `src/core/operations/snippet.ts`, `src/core/utils.ts`, `src/core/operations/show.ts`, `src/core/operations/export.ts`, `src/mcp/server.ts`.)

> source: args.source || 'claude-code',
> --- `src/mcp/server.ts`

#### MEM-OBJ-thread-summary
Label: Thread summary

Natural-language description in per-thread JSON, either supplied, set to a default at explicit creation, or excerpted from initial snippet text on auto-create. CLI update can replace it independently of the snippets. It is not periodically synthesized from the thread. It supplies displays and a lexical search field; explicit rebuild embeds it. The summary value copied to the metadata index has separate refresh and failure behavior. Distinct result of [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet) and [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads). The same thread file holds its dates and optional chat URL: timestamps are code-generated bookkeeping, and the URL is caller-supplied metadata presented by selected CLI/export routes, not loaded conversation state. (SRC-1 `src/core/operations/create.ts`, `src/core/operations/snippet.ts`, `src/commands/update.ts`, `src/core/types.ts`, `src/core/operations/semantic.ts`, `src/core/operations/export.ts`.)

> const firstLine = snippetContent.split('\n')[0].slice(0, 80);
> --- `src/core/operations/snippet.ts`

#### MEM-OBJ-linked-files
Label: Linked files

Formal-symbolic resolved path strings in the thread JSON. Caller chooses the association; attach stores neither current file contents nor a revision or a per-snippet edge. The strings govern explain membership, session project selection and pending suppression in track/list. Audit checks present filesystem existence, not rationale relevance. Distinct result of [RT-RTE-file-association](runtime.md#rt-rte-file-association). (SRC-1 `src/core/types.ts`, `src/core/operations/attach.ts`, `src/core/operations/explain.ts`, `src/commands/context.ts`, `src/core/operations/list.ts`, `src/core/operations/audit.ts`.)

> files.push(resolvedPath);
> --- `src/core/operations/attach.ts`

#### MEM-OBJ-related
Label: Related-thread IDs

Formal-symbolic IDs in the `related` array in thread JSON. CLI relate/unrelate select endpoints and perform separate writes. IDs are displayed by show and carried in whole-thread JSON; explain and search do not traverse the relation to retrieve other threads. Single-delete reads the departing thread's own list to find neighbors to clean up. One-sided or dangling entries can survive: a repeat relate can see the first side already present and skip repairing the second. Rename does not repair other records. Distinct state changed by [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads), not file links. (SRC-1 `src/core/types.ts`, `src/core/operations/relate.ts`, `src/core/operations/delete.ts`, `src/commands/rename.ts`, `src/commands/show.ts`, `src/mcp/server.ts`.)

> if (!alreadyRelated) {
> updateThread(secondId, (thread) => {
> --- `src/core/operations/relate.ts`

#### MEM-OBJ-meta-index
Label: Metadata index

Filesystem JSON at `~/.threadlinking/index.json`: version, ID keys, dates and counts are formal-symbolic; copied summary text remains natural language to the list reader. Storage builds entries from thread files on save/update and migration. This derivative has operational authority: admission checks use ID presence, and semantic recall gates current thread loads on it. It is not only a display cache. A direct show loads one thread file, and full-store readers enumerate files, so visibility can diverge from list and semantic recall. Distinct stored input/output of [RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store) and [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads). (SRC-1 `src/core/storage.ts`, `src/core/operations/snippet.ts`, `src/core/operations/list.ts`, `src/core/operations/show.ts`, `src/core/operations/semantic.ts`.)

> snippetCount: (thread.snippets || []).length,
> fileCount: (thread.linked_files || []).length,
> --- `src/core/storage.ts`

#### MEM-OBJ-pending-file
Label: Pending-file entry

Formal-symbolic path, first-seen time, last-modified time and count in `~/.threadlinking/pending.json`. The raw hook input is a host event path, not text, diff or success evaluation; direct `track` supplies the same path argument and need not follow an edit. Filtered path observations are accumulated into entries, not retained as a per-event log. Subsequent track consults the entry to increment it; context/list select entries for possible caller action. This derived result of [RT-RTE-track-pending](runtime.md#rt-rte-track-pending) has no recorded rationale for an edit and cannot authorize attachment. (SRC-1 `src/commands/init.ts`, `src/commands/track.ts`, `src/core/storage.ts`, `src/commands/context.ts`, `src/core/operations/list.ts`.)

> existing.last_modified = now;
> existing.count += 1;
> --- `src/commands/track.ts`

#### MEM-OBJ-ignore-patterns
Label: Pending ignore patterns

Formal-symbolic patterns in the built-in array and the home and detected project `.threadlinkingignore` text files. Setup can seed the home file from fixed defaults, not from observed edits. Existing contents can be manually maintained; the actual file author and contents are not supplied. The `ignore` matcher consumes a combined set, with process caching keyed by project and mtimes, for track, list, context and prune. It does not govern attach or direct thread recall. Distinct mutable selector input of [RT-RTE-track-pending](runtime.md#rt-rte-track-pending) and a retained setup result of [RT-RTE-install-integration](runtime.md#rt-rte-install-integration). (SRC-1 `src/core/ignore.ts`, `src/commands/init.ts`, `src/core/operations/attach.ts`, `src/core/operations/prune.ts`.)

> const projectIgnorePath = projectRoot ? join(projectRoot, '.threadlinkingignore') : null;
> --- `src/core/ignore.ts`

#### MEM-OBJ-semantic-vector
Label: Semantic item vector

A distributed-parametric representation of a snippet body or summary for similarity, stored as numbers through Vectra's local index under `~/.threadlinking/semantic-index/`. Meaning for ranking is in the values taken together, not individually addressable reasons. Each vector is derived by inference from retained text or the newly saved text, not an update to model weights. Vectra uses it at query time; callers do not receive it. Distinct from [RT-CMP-all-minilm-l6v2](runtime.md#rt-cmp-all-minilm-l6v2) and the indexing route [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh). Artifact identity, tokenizer limits and dependency storage internals remain uninspected. (SRC-1 `src/core/operations/semantic.ts`, `src/embeddings/index.ts`, `src/embeddings/embedder.ts`.)

> const vector = await embedder.embedOne(content);
> --- `src/core/operations/semantic.ts`

#### MEM-OBJ-semantic-locator
Label: Semantic item locator and timestamp

The local Vectra item carries formal-symbolic thread ID, type and position; absence of a snippet position is encoded as `-1` for summaries. They are assigned at indexing from source thread identity/type/array position; this is not a stable snippet ID. Query uses ID/type/position to group and present results, and delete queries by ID. The stored source timestamp accompanies the item, but query does not use it to verify the current snippet. Distinct from the vector and from [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query) that reads it. (SRC-1 `src/embeddings/index.ts`, `src/core/operations/semantic.ts`, `src/mcp/server.ts`.)

> snippetIndex: meta.snippetIndex ?? -1,
> --- `src/embeddings/index.ts`

#### MEM-OBJ-semantic-preview
Label: Indexed text preview

Natural-language prefix (first 200 characters) in the Vectra item metadata, derived by code from indexed content. The wrapper returns it internally, but the shipped semantic adapters do not deliver it as the matching excerpt. MCP instead slices the live snippet at the saved position. Thus the index can retain readable text even where no shipped recall result displays that copy. Distinct stored part checked against [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh) and [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query). (SRC-1 `src/core/operations/semantic.ts`, `src/embeddings/index.ts`, `src/mcp/server.ts`.)

> text: content.slice(0, 200),
> --- `src/core/operations/semantic.ts`

#### MEM-OBJ-last-updated
Label: Semantic index update time

Formal-symbolic timestamp in `.last-updated` under the local index directory, written best-effort after item batches, inserts or removals. The query compares it to metadata file mtime to reload and possibly warn. It certifies neither coverage nor item freshness; a later single-item operation can advance it while other stale vectors remain. Distinct file-level selector input of [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query), not the per-item timestamp. (SRC-1 `src/embeddings/index.ts`, `src/core/operations/semantic.ts`.)

> return threadIndexMtime > indexDate;
> --- `src/embeddings/index.ts`

#### MEM-OBJ-thread-index-backup
Label: Legacy monolith and migration backup

`thread_index.json` is a filesystem JSON map containing the old mixed thread content and metadata. Its initial authorship/admission history is unknown. The migration code reads it and copies entries into files plus metadata; the same original file is renamed to `.backup`, also on selected invalid-input paths, so the backup need not be a valid index. No automatic backup reload in the inspected readers. This is retained input/recovery material distinct from [RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store); later primary reads use the migrated copies. (SRC-1 `src/core/storage.ts`.)

> // Backup old file
> renameSync(OLD_INDEX_PATH, OLD_INDEX_PATH + '.backup');
> --- `src/core/storage.ts`

### Routes

#### MEM-RTE-analytics-read
Label: Analytics read

Part of: [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall)

This read branch has a distinct selector and consumer product: an MCP requester asks for a current roll-up, core computes it from thread records, and the server presents selected aggregates. A reader can inspect store activity; the counts do not measure prior retrieval, use of reasons or decision quality. (SRC-1 `src/core/operations/analytics.ts`, `src/mcp/server.ts`, `README.md`.)

> - Most active: ${data.activity.mostActiveThread.id} (${data.activity.mostActiveThread.snippetCount} snippets)
> --- `src/mcp/server.ts`

- Immediate return: Counts and averages, recent thread creation counts, most active thread by snippet count, and up to five tags. Core also computes source frequencies and oldest/newest threads, which this adapter omits.
- Later read-back: Reads retained thread files on request; the aggregate is not persisted for a subsequent decision route.
- Delegated visibility: MCP returns text; underlying records do not all cross back.
- Selection predicate: Whole readable store, 7/30-day creation windows, maximum snippet count and tag frequency, not query relevance or use logs.
- Invalidation or expiry: Recalculated on each invocation; underlying edits and dates govern the result.
- Activation or effect: Supplies a diagnostic display, not automated ranking changes or maintenance.
- Evidence limits: Caller behavior and outcome evaluation uninspected.
- implementation conclusion status: wired
- operation conclusion status: uninspected

#### MEM-RTE-export-read
Label: Export read

Part of: [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall)

Distinct read branch for an MCP client requesting a render of one or all threads. The operation has no destination-write argument. The resulting copy can be used outside the process; a specific storage or re-admission chain is not wired by export. (SRC-1 `src/core/operations/export.ts`, `src/mcp/server.ts`, `README.md`.)

> case 'json':
> return JSON.stringify({ [id]: thread }, null, 2);
> case 'timeline':
> --- `src/core/operations/export.ts`

- Immediate return: Fenced MCP text with JSON thread objects, Markdown with snippet bodies and provenance cues, or chronological timeline with abbreviated snippet text.
- Later read-back: Export itself reads prior retained state; no consumer of a saved export is established by this route.
- Delegated visibility: The requested projection reaches the MCP client; JSON can disclose all selected thread fields.
- Selection predicate: Exact ID or all readable threads, plus requested format. Timeline sorts creation/snippet events by date and previews snippets at 100 characters for one thread or 60 for all threads; no aggregate cap shown.
- Invalidation or expiry: New calls reflect current state; nothing retracts copies already returned.
- Activation or effect: Delivers a representation, without installing it as guidance or re-importing it.
- Evidence limits: No observed export, downstream import or deletion of copies.
- implementation conclusion status: wired
- operation conclusion status: uninspected

### Claims

none declared in this member

### Evidenced absences

#### MEM-ABS-window-compaction
Label: No Threadlinking conversation compaction

- implementation conclusion status: absent

At SRC-1 commit `7ebdea7cb25f650f0a2970a7cc89275bf265d1a9`, searched `src`, `skills`, `commands` and `.claude-plugin` for `compact|checkpoint|transcript|subagent|context: fork|SessionStart|PostToolUse`. Cross-checked the positive hook registrations, CLI dispatch, MCP tools and skill I/O (SRC-1 `src/commands/init.ts`, `src/index.ts`, `src/mcp/server.ts`, `skills/threadlinking/SKILL.md`, `skills/thread-review/SKILL.md`). The surfaced thread/summary/index mechanisms take explicit text, paths or retained store records, not an accumulated turn list to evict, checkpoint or restore. There is no Threadlinking-owned reasoning frame or conversation compaction in those shipped surfaces. This does not establish anything about host compaction, skill isolation supplied by a host, or host tool-output truncation.

### Behavioral-authority paths

#### MEM-BAP-decision-recall
Label: Decision text reaches later readers

Consumer: human or enclosing assistant requesting details. Channel: CLI stdout or MCP tool text/JSON representation, by [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall) or [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query). Force: advisory facts, reasons or constraints as written by the caller, not enforced instructions. Horizon: later invocations while primary data and route remain available; already delivered copies are outside store control. Distinct from [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance), which advises the reader how and when to call the tools. (SRC-1 `src/mcp/server.ts`, `src/commands/show.ts`, `skills/threadlinking/SKILL.md`.)

> parts.push(s.content);
> --- `src/mcp/server.ts:279-285`

#### MEM-BAP-pending-triage
Label: Pending cues support later attachment

Consumer: later caller, potentially a host assistant. Channel: pending names in Startup/list text and fuller path information on some CLI routes. Force: suggestions for triage only; the caller must choose a path and thread and invoke attachment. The age and ignore rules themselves are executed by code, not advice to this reader. Horizon: subsequent invocations within the eligibility window or until removed. Distinct from [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance): the pending data changes with prior calls; the rubric does not. (SRC-1 `src/commands/context.ts`, `src/commands/list.ts`, `src/core/storage.ts`, `src/core/operations/attach.ts`.)

> const showCount = Math.min(3, relevantPending.length);
> --- `src/commands/context.ts`

## Annotations

#### On [RT-RTE-session-context](runtime.md#rt-rte-session-context)

The ordinary generated hook supplies no user query or ID. Code takes working-directory project detection, age-filtered pending state, thread path prefixes and ignore matching as inputs. It prints every selected thread ID, a pending count and up to three pending basenames in retained order; it neither sorts for relevance nor sets a token cap. JSON is a requested alternate projection carrying full selected path entries and thread summaries/counts, not an automatic injection format. Global counts can be shown if a detected project has no matches; counts are computed before ignore filtering. Output is independently triggered at session start, but the shipped boundary ends at stdout. Host consumption remains uninspected. (SRC-1 `src/commands/context.ts`, `src/commands/init.ts`.)

#### On [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall)

- **Show:** Requested ID and optional case-insensitive exact tag select the thread and snippet subset. CLI JSON returns that object; CLI text includes timestamps and URLs but uses only each snippet's first line, capped at 70 characters. MCP returns selected snippet bodies, tags/source, linked paths and related IDs in stored order, with no total cap, but not dates or URLs. (SRC-1 `src/core/operations/show.ts`, `src/commands/show.ts`, `src/mcp/server.ts`, `skills/thread-review/SKILL.md`.)
- **Explain:** Requested path selects exact resolved-path membership, then every snippet of each matching thread. JSON returns the explain projection, not full thread objects: dates and chat URL are included, but linked-file and related arrays are not. CLI text is either brief summaries (60 characters) or up to three 80-character lines per snippet plus selected provenance. MCP includes bodies and tags/source, not dates/URLs. (SRC-1 `src/core/operations/explain.ts`, `src/commands/explain.ts`, `src/mcp/server.ts`.)
- **Keyword search:** Sanitized query capped at 100 characters selects threads by case-insensitive substring on ID, summary or any snippet. CLI text gives IDs/summaries; JSON sends the whole matched threads, not just hits. MCP gives IDs/summaries and matching field names; it does not deliver the matching snippets. (SRC-1 `src/core/operations/search.ts`, `src/commands/search.ts`, `src/mcp/server.ts`.)
- **List:** Optional ID prefix, plus CLI age filter for threads, do not scope the pending list. Core sorts non-expired, unlinked, non-ignored pending entries by last-modified and computes full paths, counts and times. CLI displays up to eight paths and counts, MCP up to ten basenames and no per-file counts/times; threads are not capped by those budgets. (SRC-1 `src/core/operations/list.ts`, `src/commands/list.ts`, `src/mcp/server.ts`.)

#### On [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query)

The default limit is ten threads (candidate request three times the limit), not a token budget or an enforced positive bound in core. Group score starts at zero and takes the maximum hit score. MCP takes the first three distinct **positions in ascending array order**, not the three highest-scoring snippets, and rereads those positions in current data. A summary-only hit need not render any snippet, and the selected current snippet may differ from the indexed payload. CLI JSON includes current full thread records; CLI text includes counts, not snippets. Only CLI delivers the stale warning. A later unrelated insert can move the index timestamp beyond an older summary edit without re-embedding that summary. No deployment use or quality result follows. (SRC-1 `src/core/operations/semantic.ts`, `src/commands/semantic-search.ts`, `src/mcp/server.ts`.)

> matchedSnippets: [...new Set(data.matchedSnippets)].sort(
> (a, b) => a - b
> ),
> --- `src/core/operations/semantic.ts`

#### On [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance)

Distinguish static repository guidance, plugin and server instruction text from the installed home `CLAUDE.md` block. The latter is persisted natural language authored by the shipped template, and an operator can decline installing it or later replace it; its version marker controls setup replacement, not model compliance. The JSON hook and MCP settings are formal-symbolic controls for a host, not decision text. A reported installed hook can be a substring match on existing settings rather than the generated command; a configured MCP entry is not a live check. The chosen session thread ID is a requested host convention, not a Threadlinking session variable or a restore checkpoint. (SRC-1 `src/commands/init.ts`, `src/mcp/server.ts`, `CLAUDE.md`, `skills/threadlinking/SKILL.md`.)

## Write side

- **Acquire reasons, not conversations.** In a direct request, a human may write the text or choose a file; a host may author/select it from its working context. The skill's first-thread approval is a policy on the host. A caller can start with `create`, which software rejects for an existing metadata ID; no reason is needed. The shared `snippet` operation admits by argument checks and compares normalized contents against the last ten snippets of an existing thread. A duplicate does not append or index, but the update path can still rewrite JSON/metadata, and MCP adds success wording. Ordinary adapters do not offer per-snippet edits or reversal; correction by new text need not withdraw the old reason. See [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet) and [MEM-OBJ-snippet-content](#mem-obj-snippet-content). (SRC-1 `src/core/operations/create.ts`, `src/core/operations/snippet.ts`, `src/core/storage.ts`, `src/mcp/server.ts`.)
- **Derive selectors automatically.** Event path → existence/ignore/link checks → pending upsert → later session/list triage is automatic bookkeeping, not a trace of reasoning. Caller-chosen attach separately removes the pending entry on the new-link branch. Load-only expiry is by first seen, so later activity need not extend eligibility; a subsequent mutating load/save can drop expired entries. Prune applies current ignore rules to the loaded list; clear-pending empties it. Code admits each affected path, even if a human initiated the command. Tracking failure can append error/time diagnostics to `debug.log`; no shipped decision read of that log was established. See [RT-RTE-track-pending](runtime.md#rt-rte-track-pending), [MEM-OBJ-pending-file](#mem-obj-pending-file), [MEM-BAP-pending-triage](#mem-bap-pending-triage). (SRC-1 `src/commands/track.ts`, `src/core/storage.ts`, `src/core/operations/attach.ts`, `src/core/operations/list.ts`, `src/core/operations/prune.ts`.)
- **Derive search data, not stronger reasons.** New nonduplicate text → best-effort single snippet vector; explicit rebuild → whole-store summary/snippet vectors and previews. These results shape later retrieval without evaluating the reasons or modifying the embedding model; the automatic path is fed by admitted reason text of mixed/unresolved origin, not recorded outcomes. Inferred vectors do not retain readable reasons; preview and primary text do. Semantic output reloads primary text instead of reading the retained preview as the reason. No comparable automatic transcript-to-knowledge or compaction write is shown. See [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh), [MEM-OBJ-semantic-vector](#mem-obj-semantic-vector), [MEM-OBJ-semantic-preview](#mem-obj-semantic-preview). (SRC-1 `src/core/operations/snippet.ts`, `src/core/operations/semantic.ts`, `src/mcp/server.ts`.)
- **Maintain associations and withdraw by path.** The CLI caller chooses replacement summary/URL, a new ID, or neighbors. Updating a summary changes lexical search and display on successful persistence, but does not refresh its semantic vector. Software checks inputs and writes the result, not a new warrant for the decision. Audit computes broken paths using filesystem existence, stale IDs by age (default 90 days), orphan flags and shared-path counts; only dead paths are candidates for the implemented apply. CLI flags admit the batch without requiring prior dry run; `dropDeadLinks` rechecks existence at mutation, can skip restored paths and can fail independently for each thread. The implementation records a removal inside the callback before persistence and metadata refresh finish; a failed write can coexist with reported removal. Later explain/context consult retained links, not that report. A CLI delete prompt (unless `--yes`) can veto withdrawal; MCP single-delete has no equivalent server gate. Bulk clear, single-delete and rename have different derivative cleanup, and deletion does not retract previously returned results. No transactional multi-store rollback is shown. See [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads), [MEM-OBJ-linked-files](#mem-obj-linked-files), [MEM-OBJ-related](#mem-obj-related), [MEM-OBJ-semantic-locator](#mem-obj-semantic-locator). (SRC-1 `src/commands/audit.ts`, `src/core/operations/audit.ts`, `src/core/storage.ts`, `src/core/operations/delete.ts`, `src/commands/clear.ts`, `src/commands/delete.ts`, `src/commands/rename.ts`, `src/mcp/server.ts`.)

> removed.push({ threadId, path: f });
> --- `src/core/operations/audit.ts`

- **Other admission surfaces.** Access-triggered migration imports legacy entries by storage condition rather than caller approval or snippet validation; the backup can retain material since withdrawn from the new store. `saveIndex` and callback-based `updateIndex` can replace whole records, remove omitted files and rebuild metadata, without invoking the normal snippet or vector path. `removeFromPending` also exposes a separate load/filter/save capability. Frozen source search found test callers for these helpers, not a CLI/MCP branch; `getThread` and vector `getStats` are callable reads without a documented production consumer found. `package.json` names the CLI entry as `main`, not a separate library service. Unknown external callers do not establish another automatic writer, a human approval rule, or a read-back route. See [RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store), [MEM-OBJ-thread-index-backup](#mem-obj-thread-index-backup), [MEM-OBJ-meta-index](#mem-obj-meta-index). (SRC-1 `src/core/index.ts`, `src/core/operations/index.ts`, `src/core/storage.ts`, `src/core/operations/show.ts`, `src/embeddings/index.ts`, `tests/storage.test.ts`, `package.json`.)

## Read-back

The session hook is the independent supply path for retained data. It selects cues in code, not in a model, and no subsequent show/explain call follows mechanically. The edit hook is a write trigger, not context delivery. Requested CLI/MCP outputs can bring retained text back by value; the startup cue, `/context` listing, and even a keyword hit can instead stop at an ID or summary. A later host call by ID can reload it, not recover any omitted transcript. `thread-review` asks a host to display dates that its MCP show call cannot provide and to suggest maintenance when appropriate. It does not install an evaluator or apply edits. See [RT-RTE-session-context](runtime.md#rt-rte-session-context), [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall), and [MEM-BAP-decision-recall](#mem-bap-decision-recall). (SRC-1 `src/commands/init.ts`, `src/commands/context.ts`, `commands/context.md`, `skills/thread-review/SKILL.md`, `src/mcp/server.ts`.)

Semantic read-back has two consumers: the ranking operation reads the vectors and location metadata; the requesting person or host receives a projection of current thread data. These are different kinds of authority: the first selects and orders by code, the second leaves the next action to the caller. Reusing an old ID after `clear`, rename or failed vector cleanup can make an old hit eligible again because current metadata and a readable current thread suffice; even without reuse, rejected hits can occupy a bounded candidate pool. Reindex can repair selection when there are threads, but with zero threads returns before clearing the index. CLI semantic-search/reindex cleanup releases the in-process extractor on normal return through `finally`, not the vector store or downloaded cache. (SRC-1 `src/core/operations/semantic.ts`, `src/commands/clear.ts`, `src/commands/reindex.ts`, `src/commands/semantic-search.ts`, `src/embeddings/embedder.ts`.)

Analytics and export are requested end points, not automated feedback into admission. The README documents Claude Desktop as an alternate MCP caller, not a session-hook consumer. In-repository test expectations reload created state, request explanations and check retained links after audit including a reappearing file. These are examples of expected correctness and a code-level cleanup oracle (filesystem presence); neither supplies an observed evaluator of use or utility. See [MEM-RTE-analytics-read](#mem-rte-analytics-read), [MEM-RTE-export-read](#mem-rte-export-read). (SRC-1 `README.md`, `tests/lifecycle.test.ts`, `tests/audit.test.ts`, `.github/workflows/ci.yml`.)

## Integration issues

- **Narrow the supplied direct-recall wording.** CLI explain JSON returns a selected `ExplainResult` projection, not the complete matched `Thread` records. The review and slash-command requests for dates/URLs exceed their MCP deliveries. Pending timestamps belong to the core list projection, not the ordinary text outputs of list/context. This changes which retained provenance and targeting fields a later host receives. See [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall), [RT-RTE-track-pending](runtime.md#rt-rte-track-pending), and annotations above. (SRC-1 `src/core/operations/explain.ts`, `src/core/operations/list.ts`, `src/commands/context.ts`, `src/mcp/server.ts`.)
- **Qualify semantic ranking and withdrawal.** The supplied maximum-hit description omits the zero initializer, and a readable current record does not verify its relation to the indexed content. Do not equate percentage formatting with relevance or thread deletion with guaranteed derivative erasure. See [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query), [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh) and [MEM-OBJ-semantic-preview](#mem-obj-semantic-preview). (SRC-1 `src/core/operations/semantic.ts`, `src/mcp/server.ts`, `src/commands/clear.ts`, `src/core/operations/delete.ts`.)
- **Overlapping recall records are parts, not replacements.** [MEM-RTE-analytics-read](#mem-rte-analytics-read) and [MEM-RTE-export-read](#mem-rte-export-read) isolate two consumers of [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall). Other new objects name stored results or inputs, not the supplied routes. [MEM-BAP-decision-recall](#mem-bap-decision-recall) and [MEM-BAP-pending-triage](#mem-bap-pending-triage) convey accumulated data rather than the standing protocol in [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance).
- **Unresolved initial control and external use.** Migrated authorship, live hook injection and execution, host context budgets and permissions, external helper/export consumers, and the exact installed dependency/model artifacts remain unknown. The source order of events does not settle deployed ordering across async hooks or writers. No finding of host activation, distributed erasure, deployment guarantees or improved recall follows. See [RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store), [RT-RTE-install-integration](runtime.md#rt-rte-install-integration), [RT-RTE-session-context](runtime.md#rt-rte-session-context), [RT-CMP-all-minilm-l6v2](runtime.md#rt-cmp-all-minilm-l6v2), and [MEM-RTE-export-read](#mem-rte-export-read). (SRC-1 `src/core/storage.ts`, `src/commands/init.ts`, `src/embeddings/embedder.ts`, `src/core/operations/export.ts`.)

## Limitations and checks

The source commit resolved to `7ebdea7cb25f650f0a2970a7cc89275bf265d1a9` at the registered checkout; direct evidence came from blobs at that commit, not mutable checkout files. The supplied boundary/runtime identities agree. The supplied job, rules, contract and types, and the collection contract matched the checked method worktree HEAD `33257abac00ca0fcec2e9d7fe180d13b00492633`. No target, tests, dependencies or host were executed. Permissions and atomicity claims in SRC-1 `README.md` are not a system-wide storage or transport guarantee: the JSON helper's mode and rename steps do not cover the vector dependency, all config/diagnostic writes or a multi-file change (SRC-1 `src/core/storage.ts`, `src/embeddings/index.ts`, `src/commands/track.ts`, `src/commands/init.ts`). The code and doctrine support availability and selection findings, not an observed successful recall, reliable adherence, or causal benefit.

Validation: the memory member content check passed. It did not check invocation residue, claim support or job acceptance.
