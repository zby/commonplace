---
type: agentic-system-analyses/types/agentic-system-runtime-report.md
description: "Threadlinking runtime baseline for decision capture, retrieval, maintenance and host setup at Git commit 7ebdea7cb25f650f0a2970a7cc89275bf265d1a9."
run-id: AAS-2026-12-21-threadlinking-0f07283476dd-01
reviewed-boundary: "7ebdea7cb25f650f0a2970a7cc89275bf265d1a9"
---

# Threadlinking runtime report

## Runtime account

Threadlinking records caller-supplied reasons for code decisions and recalls them by thread, file or query. It does not derive the reasons from the edited code. The ordinary Claude Code route depends on the host choosing what to record, what to retrieve and what to do with the result. The CLI also works as a directly invoked process. This report traces the implementation and shipped guidance at the [frozen boundary](boundary.md#boundary-and-evidence); it does not establish an observed invocation, host compliance, retrieval quality or an improvement in decisions. (SRC-1 `src/core/operations/snippet.ts`, `src/commands/track.ts`, `skills/threadlinking/SKILL.md`.)

### Entry paths and an ordinary invocation

`threadlinking` launches the Commander CLI; `threadlinking-mcp` launches a stdio MCP server. The server registers named tools with argument schemas and sends text results; CLI commands parse arguments and options, then call shared operations or implement CLI-only maintenance. The installer configures the edit and session callbacks and the MCP launch; it does not install the optional plugin itself. The plugin's Markdown commands and skills ask the host to make calls rather than executing them. `/context` uses MCP list or show, whereas the session callback uses CLI `context`. These are different selectors and output paths. (SRC-1 `package.json`, `bin/threadlinking`, `bin/threadlinking-mcp`, `src/index.ts`, `src/mcp/index.ts`, `src/mcp/server.ts`, `src/commands/init.ts`, `commands/context.md`.)

For a source-traced example, a user invokes `/threadlink` with a project thread, reason and file. The host interprets the command text and supplies the ID and reason to the snippet handler. The handler forwards them with parsed tags if supplied and a caller-provided or default source label. The source label is attribution text, not an authenticated principal. `addSnippet` validates the ID, checks that the input has non-whitespace content, sanitizes and caps the stored text at 2,000 characters, stamps the snippet, then uses the metadata index to choose append or creation. On creation it uses an explicit summary if available (CLI) or a short excerpt. The operation persists the thread and metadata, then starts best-effort semantic indexing without awaiting it. MCP sends status text, not the persisted snippet; CLI returns a message and a preview of the input, or reports an error. (SRC-1 `commands/threadlink.md`, `src/mcp/server.ts`, `src/core/operations/snippet.ts`, `src/core/utils.ts`, `src/core/storage.ts`, `src/commands/snippet.ts`.)

The host owns the next call: attachment resolves the path relative to the executing process (or expands `~`), checks for an existing thread and stores the path, not the file contents. The just-added link and pending-list cleanup are separate writes. A missing file produces a warning, not a rejection. The slash command asks for a confirmation message after the calls, not a storage transaction spanning them. In another session, `/explain` asks the server for that file; the shared operation loads threads and selects exact stored-path matches, returning each matching thread's snippets, not a selection attributed to that individual file. The server renders summary, source, tags and content, not the dates/URLs the command asks the host to present. Direct CLI `explain --json` exposes the core file-match projection, not the whole thread returned by `show --json`. The host decides whether to use that output. No automatic retry of this chain is shown; the caller can inspect with `show`, then retry the missing step. See [RT-RTE-capture-snippet](#rt-rte-capture-snippet), [RT-RTE-file-association](#rt-rte-file-association) and [RT-RTE-direct-recall](#rt-rte-direct-recall). (SRC-1 `commands/threadlink.md`, `commands/explain.md`, `src/core/utils.ts`, `src/core/operations/attach.ts`, `src/core/operations/explain.ts`, `src/commands/explain.ts`, `src/commands/show.ts`, `src/mcp/server.ts`.)

### Controls and forcing cases

**1. Capture approval and result.** The skill asks for approval when no thread exists and then reuses the confirmed name. The MCP and CLI entry points accept a thread ID and content without a previous confirmation record; both reach the same auto-create branch. The rubric is host guidance, not a write gate. Existing-thread deduplication is an implementation rule inside `updateThread`: it compares normalized content with the last ten snippets only. It does not compare the claimed meaning, provenance or tags. Its success result means no append on that branch, but the MCP success formatter also says “Snippet saved”; CLI retains the duplicate message without adding that success sentence. A snippet and its file link can succeed independently. (SRC-1 `skills/threadlinking/SKILL.md`, `src/commands/snippet.ts`, `src/mcp/server.ts`, `src/core/operations/snippet.ts`, `src/core/operations/attach.ts`.)

> const recentSnippets = thread.snippets.slice(-10);
> --- `src/core/operations/snippet.ts`

> ? `${result.message}\n\nSnippet saved to thread "${args.thread_id}".`
> --- `src/mcp/server.ts`

- Guarantee strength: policy
- implementation conclusion status: wired
- operation conclusion status: uninspected

The host owns rubric compliance; core owns the bounded duplicate rule for shared appends, not creation, imported legacy records or independent file writes. This distinction depends on the host honoring the skill and the storage dependency coordinating the particular per-thread update, respectively. No exercise of either control was supplied.

**2. Pending paths are not project isolation.** The edit callback normally supplies a file path to `track`; CLI callers can also invoke `track`. It skips nonexistent, ignored and currently linked paths; it does not analyze an edit or create a decision snippet. Session `context` checks the ignore rules again for pending paths, omits snippets, and by default narrows candidate paths using string prefix against the detected project root. That is not path-component containment (a sibling directory sharing the prefix qualifies). No detected project or `--global` selects the global view. `context` does not repeat `list`'s already-linked filter, so it does not establish that every displayed pending path is still unlinked. MCP `list` is not scoped to the current project; direct attach and explain, thread lookup, and export do not use the project view as an access gate. In particular, the ignore check over pending paths is not a ban on manually attaching such a path. See [RT-RTE-track-pending](#rt-rte-track-pending) and [RT-RTE-session-context](#rt-rte-session-context). (SRC-1 `src/commands/init.ts`, `src/commands/track.ts`, `src/core/ignore.ts`, `src/commands/context.ts`, `src/core/operations/list.ts`, `src/core/operations/attach.ts`, `src/core/operations/explain.ts`, `src/core/operations/show.ts`, `src/core/operations/export.ts`.)

> const hasRelevantFile = thread.linked_files?.some((f) => f.startsWith(projectRoot));
> --- `src/commands/context.ts`

> .filter((f) => !allLinkedFiles.has(f.path))
> --- `src/core/operations/list.ts`

- Guarantee strength: policy
- implementation conclusion status: wired
- operation conclusion status: uninspected

The CLI owns presentation filtering in those two commands. Project detection requires process working-directory context and uses Git or marker fallback; the ignore decision uses built-ins plus global and project ignore files and the `ignore` dependency. These rules do not supply a project-level authorization boundary. (SRC-1 `src/core/utils.ts`, `src/core/ignore.ts`, `src/commands/context.ts`.)

**3. Successful storage is not fresh semantic recall.** Insertion follows a successful append or creation, not the duplicate return; it runs separately and can fail silently. The semantic index accessor attempts initialization before the caller's `exists()` check, so a successful initialization can leave an empty index rather than triggering the documented missing-index recovery message. Reindex repopulates from thread summaries and snippets; it is not transactional with thread edits or even with its own clear. With zero threads it returns before clearing the old index. Search compares metadata-index mtime with the vector index timestamp and may reload the wrapper and set a warning; the CLI renders it or includes it in JSON, while the MCP formatter ignores it. The comparison is not item-level verification. Core ranks surviving threads by the maximum of zero and their returned hit scores. If a group's hits were all negative, its score would be zero; the inspected wrapper forwards scores but does not establish whether Vectra returns negative hits on supported calls. Results require current metadata and a readable current thread file. An MCP excerpt for a snippet hit is read by stored position from that current file, not taken from the indexed text preview or verified against the indexed timestamp. CLI JSON includes complete matched thread objects, not just matching snippets. The owner is the semantic operation for ranking and stale detection, each adapter for disclosure, and Vectra plus the embedding dependency for the underlying vector operations. See [RT-RTE-semantic-query](#rt-rte-semantic-query) and [RT-RTE-index-refresh](#rt-rte-index-refresh). (SRC-1 `src/core/operations/snippet.ts`, `src/core/operations/semantic.ts`, `src/embeddings/index.ts`, `src/embeddings/embedder.ts`, `src/commands/semantic-search.ts`, `src/mcp/server.ts`.)

> const { results, staleWarning } = result.data!;
> --- `src/commands/semantic-search.ts`

> const snippet = snippets[idx];
> --- `src/mcp/server.ts`

- Guarantee strength: best effort
- implementation conclusion status: wired
- operation conclusion status: uninspected

**4. Mutation confirmation and coordination are path-specific.** CLI single-thread deletion prompts unless `--yes`; MCP invokes the same delete operation with no Threadlinking confirmation argument. CLI `clear` has its own two prompts unless `--yes`, and loops over metadata IDs using `deleteThreadFile`, not the single-delete cleanup operation. Audit needs both `--fix` and `--confirm` to remove dead associations; on application it rechecks existence inside the thread mutation. Explicit detach is a separate operation and does not require the file to be dead. The CLI owns its prompts and flag gates; any MCP approval is a host decision, not a server guarantee. The audit's filesystem test warrants absence at the check, not throughout the write. (SRC-1 `src/commands/delete.ts`, `src/commands/clear.ts`, `src/mcp/server.ts`, `src/commands/audit.ts`, `src/core/operations/audit.ts`, `src/core/operations/attach.ts`.)

> if (!options.yes) {
> const answer = await prompt(
> --- `src/commands/delete.ts`

> const result = await deleteThread({ threadId: args.thread_id });
> --- `src/mcp/server.ts`

> if (paths.has(f) && !existsSync(f)) {
> --- `src/core/operations/audit.ts`

- Guarantee strength: policy
- implementation conclusion status: wired
- operation conclusion status: uninspected

Storage uses lock-protected read/modify/write for existing threads and some pending updates, and temp-write/rename for JSON replacement. A thread write and metadata refresh have separate phases; metadata is involved in admission and search, not just display. A newly written thread file with no metadata entry after a failed or interrupted refresh can still be read by full-store readers such as `explain`; metadata-based `list` and bulk `clear` do not enumerate that file. This is a source condition, not an observed failure. New-thread save and delete do not take the same thread update lock, and pending prune uses load/filter/save rather than `updatePending`. Rename saves the new ID then deletes the old one without updating related-thread references or vectors. Single-delete tries related-thread and vector cleanup but treats those failures as nonfatal; bulk clear does not attempt that cleanup. Neither ordered separate writes nor one-file replacement gives multi-object rollback. Migration runs on first applicable storage access, not only a maintenance command, and can write thread files and back up the legacy source on a nominal read. Dependence on `proper-lockfile`, filesystem rename semantics and sequential success limits what the storage protocol can promise; installed permissions and crash behavior were not observed. (SRC-1 `src/core/storage.ts`, `src/commands/rename.ts`, `src/commands/clear.ts`, `src/core/operations/delete.ts`, `src/core/operations/prune.ts`, `src/core/operations/snippet.ts`, `src/core/operations/semantic.ts`, `src/core/operations/explain.ts`, `src/core/operations/list.ts`.)

> // Phase 2: Update meta index (outside thread lock — no nested locks)
> --- `src/core/storage.ts`

> savePending({ tracked: filtered });
> --- `src/core/operations/prune.ts`

- Guarantee strength: protocol
- implementation conclusion status: wired
- operation conclusion status: uninspected

### Authority and evidence limits

The shipped capability surface comprises CLI commands, stdio tools, and host-triggered callbacks plus instructions. The core types and exports describe internal interfaces, not an independent deployed grant set. The traced host delegation is to a local stdio server or to shell callbacks; project detection uses a fixed Git subprocess. The embedding operation invokes feature extraction, not a chat model or provider-native tool dispatcher. No separate remote worker or runtime extension loader is needed by these routes; the plugin-facing instructions act in the enclosing host. The server source supplies no per-project principal policy for these registrations. A live grant set (which tools and shell calls the host permits), the binary resolved by unversioned `npx`, and the deployed isolation envelope (process identity, OS controls, network/cache configuration and host sandbox) remain uninspected. Local JSON is not by itself a sandbox. (SRC-1 `src/mcp/index.ts`, `src/mcp/server.ts`, `src/index.ts`, `src/core/index.ts`, `src/core/utils.ts`, `src/commands/init.ts`, `src/embeddings/embedder.ts`, `.claude-plugin/plugin.json`.)

The change routes below separate caller edits to retained records, automated pending/vector writes, and operator setup of hooks and instructions. They do not establish that Threadlinking revises its own source, prompts or model from outcomes. External package/plugin releases and model artifact resolution are dependencies, not an inspected runtime product-admission loop. No target, fixtures or tests were executed. Added source coverage beyond the boundary's initial call sites includes implementation in `src/core/utils.ts`, `src/core/ignore.ts`, `src/core/types.ts`, `src/core/index.ts`, `src/core/operations/create.ts`, `src/core/operations/list.ts`, `src/core/operations/delete.ts`, `src/core/operations/relate.ts` and the CLI adapters cited below; the same SRC-1 Git commit supplies it. No execution or causal evidence was added.

## Shared records

### Components

#### RT-CMP-all-minilm-l6v2
Label: Xenova/all-MiniLM-L6-v2 feature extractor

Distributed-parametric weights served as downloaded or cached model artifacts and held via an in-process Transformers.js extractor; the formal-symbolic caller requests mean pooling and normalization. Query, append-index and reindex routes run inference; none updates weights. The identifier is a model name without a revision or digest in the loader. Remote resolution is not fixed by this repository, so a later download can in principle resolve to changed artifacts under the same name; an already loaded instance is reused until stopped. Exact loaded weights, cache identity, model-source mutability in a deployed environment and dependency internals are uninspected. No chat model is instantiated by this component. (SRC-1 `src/embeddings/embedder.ts`, `src/core/operations/semantic.ts`.)

> 'feature-extraction',
> 'Xenova/all-MiniLM-L6-v2',
> --- `src/embeddings/embedder.ts`

### Operative objects

none declared in this member

### Routes

#### RT-RTE-capture-snippet
Label: Capture a snippet

An ordinary open request passes the thread ID and reason from the user or host to CLI or MCP and then `addSnippet`. The caller proposes the text; the host skill can ask the user to veto first-thread use, but the runtime has no such confirmation gate. Core decides on input checks, bounded duplicate detection and append versus auto-create, not the truth or importance of the reason. No answer oracle; the six-month usefulness question is guidance, not a test result. There is no per-snippet undo endpoint among these entry points; deleting a thread is broader than undoing one append. (SRC-1 `skills/threadlinking/SKILL.md`, `src/commands/snippet.ts`, `src/mcp/server.ts`, `src/index.ts`, `src/core/operations/snippet.ts`.)

> Snippet content cannot be empty
> --- `src/core/operations/snippet.ts`

- Immediate return: CLI message and preview or error; MCP text plus error flag on operation failure, with the duplicate-success caveat above.
- Later read-back: Per-thread JSON feeds show, explain, search and export; the derived vector route is separate.
- Delegated visibility: The server receives explicit arguments, not the whole host transcript; CLI can additionally read a caller-designated file for content.
- Selection predicate: ID in metadata chooses append or creation; append compares content against the last ten under the thread update lock.
- Invalidation or expiry: No timed deletion of snippets shown in these operations; thread deletion removes them from the primary store.
- Activation or effect: Stores sanitized caller text, optionally tags/source and, through CLI, a validated supplied snippet URL; downstream model use unobserved.
- Evidence limits: Implementation and shipped guidance; not evidence of deliberation quality, attribution identity or a successful write in deployment.
- implementation conclusion status: wired
- operation conclusion status: uninspected

#### RT-RTE-file-association
Label: Attach or detach a file

A caller supplies a thread ID and a path via CLI or MCP; core decides admission by ID/path checks and thread existence, not whether the file embodies the snippet. An already-linked attach succeeds without inserting another link and returns before pending cleanup. A detach of a file not linked reports failure. The filesystem presence check is diagnostic on attach, not an answer oracle for the association. Open requests let the caller decline or explicitly reverse an association; reversing it does not restore prior pending state. (SRC-1 `src/index.ts`, `src/mcp/server.ts`, `src/core/operations/attach.ts`.)

> thread.linked_files = files.filter((f) => f !== resolvedPath);
> --- `src/core/operations/attach.ts`

- Immediate return: Operation message indicating addition, existing link, removal or error; missing target file can generate a warning on addition.
- Later read-back: Links drive file explanation and session thread selection; detach changes those later inputs.
- Delegated visibility: Explicit ID and path reach the called process, without the file's contents.
- Selection predicate: Exact resolved-path membership on the addressed thread; pending cleanup after a new link filters by the same path.
- Invalidation or expiry: Detach, thread deletion or dead-link cleanup; file disappearance alone does not remove a link.
- Activation or effect: Writes a thread-level association and, on new attach, separately removes a pending entry if present.
- Evidence limits: Source-derived state changes subject to successful writes; no evidence of improved decision attribution.
- implementation conclusion status: wired
- operation conclusion status: uninspected

#### RT-RTE-track-pending
Label: Track pending files

After a host Edit or Write callback (or a direct `track` invocation), the generated shell command reads the input file path and forwards it to the CLI. Code chooses whether to upsert a pending candidate under the pending lock. The editor action supplies a path, not a proposed decision; no human admission step or answer oracle for the upsert. Installer and mutable ignore files shape candidate selection; attach, prune and clear can remove candidates. (SRC-1 `src/commands/init.ts`, `src/commands/track.ts`, `src/core/ignore.ts`, `src/core/storage.ts`.)

> if (isIgnored(resolvedPath)) {
> --- `src/commands/track.ts`

- Immediate return: Silent when skipped or quiet; otherwise a tracked-path message. Handler errors are swallowed with a best-effort debug log.
- Later read-back: Pending paths, counts and times enter later `context` and `list` reads after filtering.
- Delegated visibility: Hook forwards the path, not the edit diff or conversation.
- Selection predicate: Resolved path must exist, not be ignored and not be found among currently linked paths; matching pending path increments its count.
- Invalidation or expiry: Read filters by first seen, not last modified, at 30 days; new attachment, prune or clear can remove entries physically.
- Activation or effect: Pending bookkeeping is durable if the write succeeds; no snippet is produced and no subsequent attachment is forced.
- Evidence limits: No callback execution supplied; the link check occurs outside the pending update.
- implementation conclusion status: wired
- operation conclusion status: uninspected

#### RT-RTE-session-context
Label: Produce session context

The installed callback asks the shell to invoke `context` at session start. The CLI independently loads retained state and decides the view, then exits. The host owns delivery to a model and whether it asks for details. (SRC-1 `src/commands/init.ts`, `src/commands/context.ts`, `src/core/storage.ts`.)

> const threadNames = relevantThreads.map((t) => t.id).join(', ');
> --- `src/commands/context.ts`

- Immediate return: Standard text gives names and up to three pending basenames, or silence/global counts depending on state; direct `--json` also has summaries/counts and path fields, not complete snippet records.
- Later read-back: Session listing reloads thread and pending state from previous calls; explicit show or explain can request full context through a different route.
- Delegated visibility: Shell child uses its working directory and local store; host injection of stdout is outside the pin.
- Selection predicate: Project path prefix in ordinary project mode; global otherwise; ignore predicate on pending paths only.
- Invalidation or expiry: Rerendered per invocation; pending read filters expiry, and updated or deleted links change project selection.
- Activation or effect: Produces discovery cues, not automatic replay of snippet bodies. A displayed ID does not cause a follow-up call.
- Evidence limits: Wiring and emitted fields inspected; no host context window or observed downstream use supplied.
- implementation conclusion status: wired
- operation conclusion status: uninspected

#### RT-RTE-direct-recall
Label: Direct thread and file recall

A caller requests a thread, file, list, keyword search or export. Formal selectors and adapter formatters determine what returns; there is no generative synthesis in those operations. For example, CLI show text previews the first line but JSON returns the selected thread; the optional tag filter applies before either. MCP show/explain emit snippet bodies but omit saved timestamps and URLs. On a match, CLI `explain --json` serializes the core's array of projected objects: `thread_id` from the matched key, `summary`, the full `snippets` array (including stored timestamps and optional URLs), `date_created`, `date_modified` and optional `chat_url`. It does not emit `linked_files` or `related`, unlike CLI show JSON, or the outer resolved `filePath`. Explain text can be brief or limit snippet previews. Keyword search returns whole matched threads in CLI JSON but IDs, summaries and match fields in MCP. CLI explain and keyword search print prose for no matches even with `--json`. Export by ID or all threads formats the returned data without writing it to a destination. Analytics is an MCP read branch returning aggregates, not an automatic assessment-and-edit loop. (SRC-1 `src/core/operations/show.ts`, `src/core/operations/explain.ts`, `src/core/operations/search.ts`, `src/core/operations/list.ts`, `src/core/operations/export.ts`, `src/core/operations/analytics.ts`, `src/commands/show.ts`, `src/commands/explain.ts`, `src/commands/search.ts`, `src/commands/list.ts`, `src/mcp/server.ts`, `skills/thread-review/SKILL.md`.)

> .filter(([_, thread]) => thread.linked_files?.includes(resolvedPath))
> .map(([id, thread]) => ({
>   thread_id: id,
>   summary: thread.summary,
>   snippets: thread.snippets || [],
>   date_created: thread.date_created,
>   date_modified: thread.date_modified,
>   chat_url: thread.chat_url,
> }));
> --- `src/core/operations/explain.ts`

> console.log(JSON.stringify(threads, null, 2));
> --- `src/commands/explain.ts`

- Immediate return: Adapter-specific text or JSON with selected details, summaries, export data or analytics, or a no-match/error response.
- Later read-back: Reads retained text and links from earlier writes; no follow-up storage by the renderer.
- Delegated visibility: Explicit selectors reach the process; the result text, not an internal thread handle, goes back to the caller.
- Selection predicate: Thread ID and optional tag, exact resolved file path, case-insensitive substring in ID/summary/snippet, metadata/pending list predicates, exact/default-all export, or store-wide analytics.
- Invalidation or expiry: Uses available current state; corrupted thread files can read as missing or be skipped; pending age restriction belongs to the underlying load.
- Activation or effect: Returns requested material; the caller owns interpretation or a follow-up edit. Review guidance asks for fields not all delivered by MCP show.
- Evidence limits: Formatting and selection inspected, not effectiveness or host review behavior.
- implementation conclusion status: wired
- operation conclusion status: uninspected

#### RT-RTE-semantic-query
Label: Query the semantic index

Caller supplies a query and optional limit to CLI or MCP; [RT-CMP-all-minilm-l6v2](#rt-cmp-all-minilm-l6v2) embeds it. Vectra receives the vector and an empty lexical query, requesting three times the result limit. Core starts each thread's score at zero and takes the maximum of the running score and each returned hit's score. It deduplicates and sorts positions, loads surviving threads, sorts them by descending aggregate score and then truncates the list. All-negative groups would tie at zero, not rank by their original maxima. The wrapper forwards dependency scores unchanged; the frozen source does not establish whether supported calls can return negative hits. The code, not the embedding model, decides grouping and return. A score is not a verified answer or probability of relevance. (SRC-1 `src/core/operations/semantic.ts`, `src/embeddings/index.ts`, `src/commands/semantic-search.ts`, `src/mcp/server.ts`.)

> const results = await this.index.queryItems(queryVector, '', limit);
> --- `src/embeddings/index.ts`

> const existing = threadScores.get(threadId) || {
>   score: 0,
>   matchedSnippets: [],
> };
> 
> // Use max score for the thread
> existing.score = Math.max(existing.score, result.score);
> --- `src/core/operations/semantic.ts`

- Immediate return: Ranked summaries/counts in CLI text, full matched objects in CLI JSON, or MCP summaries and up to three current snippet-position previews per thread, each capped at 200 characters before any ellipsis; errors or no hits have separate outputs.
- Later read-back: Uses stored vectors and reloads current thread data selected by their metadata.
- Delegated visibility: Query reaches the local feature extractor; Vectra gets its vector. Output projection depends on the adapter.
- Selection predicate: Top vector hits, existing metadata and readable thread, descending score aggregated as the maximum of zero and the returned hits for each thread, and caller/default limit.
- Invalidation or expiry: Timestamp comparison can reload and warn; no item-by-item freshness veto. Reindex or single-delete cleanup changes the stored index.
- Activation or effect: Scores select thread output in code; no evidence of behavioral activation of those results in the host.
- Evidence limits: Model artifact and dependency internals not frozen; no observed score range, ranking difference or quality comparison.
- implementation conclusion status: wired
- operation conclusion status: uninspected

#### RT-RTE-index-refresh
Label: Refresh the semantic index

Successful nonduplicate writes start a best-effort per-snippet update; CLI or MCP `reindex` requests replacement from thread summaries and snippets. Code selects nonempty content and turns it into vectors via [RT-CMP-all-minilm-l6v2](#rt-cmp-all-minilm-l6v2), keeping a thread ID, type, optional snippet position, timestamp and preview as metadata. Caller may choose whether to request rebuild; there is no quality oracle, candidate comparison or approval of each vector. Full rebuild clears before batch insertion and has no restore of the previous vector state on failure; repeat rebuild is recovery from retained source, not a rollback. (SRC-1 `src/core/operations/snippet.ts`, `src/core/operations/semantic.ts`, `src/embeddings/index.ts`, `src/commands/reindex.ts`, `src/mcp/server.ts`.)

> await semanticIndex.clear();
> --- `src/core/operations/semantic.ts`

- Immediate return: Append need not wait for indexing. Explicit reindex reports counts, a no-threads/no-content message, or error; CLI can show progress.
- Later read-back: Vector records under `~/.threadlinking/semantic-index` are read by later semantic queries.
- Delegated visibility: Content text reaches the local extractor; vectors and metadata reach the index wrapper.
- Selection predicate: New snippet after nonduplicate admission, or stored nonempty summaries/snippets on an explicit rebuild; zero threads return before clear.
- Invalidation or expiry: Rebuild clears the index on its nonempty-thread branch; single-thread delete attempts removal by ID. No general expiry.
- Activation or effect: Derives search data, not a change to model parameters or the reasons themselves.
- Evidence limits: Best-effort asynchronous insertion, no observed completion or demonstrated search improvement.
- implementation conclusion status: wired
- operation conclusion status: uninspected

#### RT-RTE-maintain-threads
Label: Maintain threads and pending state

In open maintenance requests, a caller supplies summary/URL edits, new IDs, relationship endpoints, deletion targets or cleanup commands; code checks the stated conditions and performs local writes. Explicit create is also caller-driven: CLI and MCP take an optional chat URL which `createThread` sanitizes and caps, unlike update's URL validation. Relate/unrelate apply separate thread writes; no all-or-nothing graph update is shown. CLI audit proposes broken-link removals using filesystem existence as the reference for that finding, not for snippet validity; the apply flag pair admits them and filesystem recheck can veto individual removals. Review guidance suggests audit, prune or reindex; it neither grants write permission nor executes them. CLI delete/clear can be declined at prompts or started with `--yes`; MCP delete starts without a Threadlinking prompt. Prune and clear-pending follow the invoked command, not per-path human approval. There is no automatic rollback across these changes; partial effects and caller-directed repair are possible. (SRC-1 `src/commands/update.ts`, `src/commands/rename.ts`, `src/commands/create.ts`, `src/core/operations/create.ts`, `src/core/operations/relate.ts`, `src/core/operations/delete.ts`, `src/commands/delete.ts`, `src/commands/clear.ts`, `src/commands/audit.ts`, `src/core/operations/audit.ts`, `src/core/operations/prune.ts`, `src/commands/list.ts`, `src/core/operations/list.ts`, `src/mcp/server.ts`, `skills/thread-review/SKILL.md`.)

> Dry run: ${broken.length} dead link(s) would be removed.
> --- `src/commands/audit.ts`

> saveThread(validatedNew, thread);
> deleteThreadFile(validatedOld);
> --- `src/commands/rename.ts`

- Immediate return: Status/errors; audit counts and preview or applied/skipped/failed report; MCP delete counts and completed cleanup where available.
- Later read-back: Later enumeration, explanation, show and search consume changed local state, not the console report.
- Delegated visibility: Arguments and local state reach the command/server, not an independent maintenance agent.
- Selection predicate: Explicit targets and edits, current metadata/thread existence, existence checks for audit, ignore rules for prune, metadata IDs for bulk clear.
- Invalidation or expiry: Edits and unlinking replace relations/fields; delete removes primary thread records; derivative cleanup is path-specific.
- Activation or effect: Changes what's available for retrieval; audit itself is read-only unless apply is requested, apart from possible storage initialization/migration on access.
- Evidence limits: No observed maintenance session, host approval record, or cross-file recovery result.
- implementation conclusion status: wired
- operation conclusion status: uninspected

#### RT-RTE-migrate-store
Label: Migrate legacy thread storage

A normal storage access can start migration. Storage code decides from presence of the legacy JSON and absence of the new metadata file, once per process. It copies legacy entries into separate thread files, generates metadata, and renames the old file to `.backup`; no content approval or answer oracle. Invalid top-level non-object data or JSON syntax failure takes a backup/start-fresh path. The backup is a recovery artifact, not an automated undo. (SRC-1 `src/core/storage.ts`.)

> if (existsSync(OLD_INDEX_PATH) && !existsSync(META_INDEX_PATH)) {
> --- `src/core/storage.ts`

- Immediate return: The triggering call proceeds on successful migration or handled fallback; other errors can propagate.
- Later read-back: Later readers load the new thread files and metadata; there is no automatic restore from backup shown.
- Delegated visibility: inapplicable — the storage function reads local files in the executing process.
- Selection predicate: Legacy-present and metadata-absent condition; code iterates parsed entries rather than applying the snippet admission rubric.
- Invalidation or expiry: The new metadata and process flag inhibit subsequent migration; no timed backup expiry shown.
- Activation or effect: Admits preexisting records into the current layout without changing their intended decision content.
- Evidence limits: No observed migration, crash recovery or concurrent-run trace.
- implementation conclusion status: wired
- operation conclusion status: uninspected

#### RT-RTE-install-integration
Label: Install host integration

The CLI caller starts `init`; fixed scaffolding proposes hooks, MCP launch, natural-language instructions and global ignore defaults. Interactive responses can decline individual steps; `--no-interactive` accepts the defaults, and `--status` writes none of these. Code checks presence and preserves existing hook/server entries it identifies; it replaces older marked instructions but leaves current and legacy content. Invalid settings/MCP JSON can be backed up and reset; prompt choices and error handling differ between the two files. No live host test or answer oracle gates the writes. Existing ignore files are left in place; later edits to global/project ignore rules can change tracking and pending views. Plugin installation is a separate host action suggested in the output, not performed by `init`. Persistence and later loading are separate; undo requires caller-managed config repair or restoration, not a transactional installer rollback. (SRC-1 `src/commands/init.ts`, `src/core/ignore.ts`.)

> .option('--no-interactive', 'Skip prompts, install everything')
> .option('--status', 'Show current setup status without making changes')
> --- `src/commands/init.ts`

- Immediate return: Setup status, progress/errors and next-session/plugin instructions; the closing success text is not proof every optional step ran.
- Later read-back: Host can load the generated settings, MCP configuration and instructions; ignore rules are read by later Threadlinking calls.
- Delegated visibility: No inference call in install; later host processes can invoke the generated commands.
- Selection predicate: Presence/version checks, interactive responses or noninteractive defaults, and config parse status.
- Invalidation or expiry: Files persist until edited, replaced or removed; marked instructions can be upgraded. No timed expiry.
- Activation or effect: Writes integration capability and guidance, not a live grant or observed host behavior change.
- Evidence limits: No observed install, host config merge, plugin acquisition or live command resolution.
- implementation conclusion status: wired
- operation conclusion status: uninspected

### Claims

#### RT-CLM-preserve-decisions
Label: Preserve reasons behind code decisions

The shipped host guidance claims that persisting reasons and linking them to files lets a later session understand earlier decisions. This is the intended operation, not evidence that reasons are complete, verified, or acted on. (SRC-1 `skills/threadlinking/SKILL.md`.)

> It captures the decisions behind code so anyone returning to it — you, a teammate, a future session — can understand the reasoning.
> --- `skills/threadlinking/SKILL.md`

### Evidenced absences

none declared in this member

### Behavioral-authority paths

#### RT-BAP-host-guidance
Label: Host capture and retrieval guidance

Consumer: the enclosing host assistant. Channel: natural-language MCP server instructions, installed global instructions and plugin skill/command bodies, not the Node operation guard. Force: guidance to select a project thread, capture the why, link files and ask for details before edits; it can influence tool selection if the host loads and follows it, but cannot reject a direct CLI or MCP call. Horizon: setup text persists across sessions while installed; the skill asks the host to retain the selected thread name for the current session. Neither actual delivery nor compliance was observed. (SRC-1 `src/commands/init.ts`, `src/mcp/server.ts`, `skills/threadlinking/SKILL.md`.)

> Once confirmed, remember the thread name for the session and use it without asking again.
> --- `skills/threadlinking/SKILL.md`

## Annotations

none
