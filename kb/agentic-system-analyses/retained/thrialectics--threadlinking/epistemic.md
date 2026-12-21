---
type: agentic-system-analyses/types/agentic-system-epistemic-report.md
description: "Which decision claims Threadlinking acquires, checks and licenses for later use, and what its maintenance checks actually establish."
run-id: AAS-2026-12-21-threadlinking-0f07283476dd-01
reviewed-boundary: "7ebdea7cb25f650f0a2970a7cc89275bf265d1a9"
---

# Threadlinking epistemic report

## Source-and-claim boundary

Can Threadlinking produce or warrant reasons for code decisions, or does it primarily make supplied reasons available? What checks actually change later reliance or operation? See the [frozen boundary](boundary.md#boundary-and-evidence) and [Source register](boundary.md#source-register). The scope is the shipped CLI, MCP server, shared operations, installer, hooks, host instructions and evaluation source; not the host runtime, dependencies or deployed artifacts. The registered implementation supports conditional deductions, not observed operation. No supplied execution, CI results or comparison establish exercise, host reliance, recall quality or benefit. No provider internals, pinned weight artifacts or installed host context establish what a particular embedding or assistant state represents; truth-apt content inside either is **not determinable**. Roadmap, refactor plans and licensing do not establish shipped behavior.

I compared the runtime routes with the frozen registrations and traced the following material paths directly. The links distinguish supplied records from new findings; no entry in this table is a run result. The public claims assessed below are [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions), [EPI-CLM-complete-history](#epi-clm-complete-history), [EPI-CLM-hook-coverage](#epi-clm-hook-coverage), [EPI-CLM-explain-reasons](#epi-clm-explain-reasons), [EPI-CLM-history-fields](#epi-clm-history-fields), [EPI-CLM-semantic-meaning](#epi-clm-semantic-meaning), [EPI-CLM-index-status](#epi-clm-index-status) and [EPI-CLM-delete-cleanup](#epi-clm-delete-cleanup).

| Entry point or operation | Directly checked SRC-1 anchors | Supplied record or added coverage |
|---|---|---|
| CLI dispatch and MCP registrations | `src/index.ts`, `src/mcp/server.ts` | Surface inventory for the following rows; dependency dispatch and installed resolution not assessed. |
| `init` and `init --status`; installed PostToolUse and SessionStart; direct `track` and `context` | `src/commands/init.ts` plus context/pending limitations in the supplied runtime trace | See [RT-RTE-install-integration](runtime.md#rt-rte-install-integration), [RT-RTE-track-pending](runtime.md#rt-rte-track-pending), [RT-RTE-session-context](runtime.md#rt-rte-session-context); setup presence is not live activation. |
| Capture guidance, `/threadlink`, `/context`, `/explain`, thread review | `skills/threadlinking/SKILL.md`, `skills/thread-review/SKILL.md`, `commands/threadlink.md`, `commands/context.md`, `commands/explain.md` | See [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance), [EPI-RTE-review-history](#epi-rte-review-history); no host decisions observed. |
| CLI and MCP snippet/create; CLI update and rename | `src/commands/snippet.ts`, `src/core/operations/snippet.ts`, `src/core/operations/create.ts`, `src/commands/update.ts`, `src/commands/rename.ts`, `src/core/utils.ts` | See [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet), [EPI-RTE-sanitize-snippet](#epi-rte-sanitize-snippet), [EPI-RTE-derive-summary](#epi-rte-derive-summary), [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads). |
| CLI and MCP attach/detach; CLI relate/unrelate | `src/core/operations/attach.ts`, `src/core/operations/relate.ts`, `src/mcp/server.ts` | See [RT-RTE-file-association](runtime.md#rt-rte-file-association), [EPI-RTE-relate-threads](#epi-rte-relate-threads); human/caller assertion, not inferred relation. |
| CLI and MCP show, explain, list, search; MCP export and analytics | `src/commands/show.ts`, `src/commands/explain.ts`, `src/commands/list.ts`, `src/core/operations/explain.ts`, `src/core/operations/list.ts`, `src/core/operations/search.ts`, `src/core/operations/export.ts`, `src/core/operations/analytics.ts`, `src/mcp/server.ts` | See [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall), [EPI-RTE-list-pending](#epi-rte-list-pending), [EPI-RTE-export-history](#epi-rte-export-history), [EPI-RTE-count-usage](#epi-rte-count-usage). |
| CLI and MCP status, semantic search and reindex; automatic indexing | `src/commands/status.ts`, `src/mcp/server.ts`, `src/core/operations/semantic.ts`, `src/embeddings/embedder.ts` | See [EPI-RTE-list-features](#epi-rte-list-features), [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query), [EPI-RTE-check-index-age](#epi-rte-check-index-age), [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh); wrapper/query disclosure details also from runtime. |
| CLI audit, prune, list clear-pending, clear and delete; MCP delete; legacy read-triggered migration | `src/commands/audit.ts`, `src/core/operations/audit.ts`, `src/core/operations/prune.ts`, `src/commands/prune.ts`, `src/commands/list.ts`, `src/commands/clear.ts`, `src/core/operations/delete.ts`, `src/core/storage.ts` | See [EPI-RTE-audit-dead-paths](#epi-rte-audit-dead-paths), [EPI-RTE-audit-store-shape](#epi-rte-audit-store-shape), [EPI-RTE-apply-dead-removals](#epi-rte-apply-dead-removals), [EPI-RTE-prune-pending](#epi-rte-prune-pending), [EPI-RTE-clear-pending](#epi-rte-clear-pending), [EPI-RTE-delete-primary](#epi-rte-delete-primary), [EPI-RTE-clean-delete-derivatives](#epi-rte-clean-delete-derivatives), [RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store); migration trigger and backup limits from supplied trace. |
| Shipped tests and CI | `tests/audit.test.ts`, `tests/lifecycle.test.ts`, `.github/workflows/ci.yml` | See [EPI-RTE-test-local-contracts](#epi-rte-test-local-contracts); selective test-source assessment, not all tests audited and no execution. |

## Epistemic-object inventory

| Object ID | Candidate truth-apt content or none | Claimed role | Evidence source ID and local anchor | Gap/limit |
|---|---|---|---|---|
| [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | Caller-supplied why, alternatives or constraints when the text states them | Decision record | SRC-1 `src/core/operations/snippet.ts` | Content may instead be routine or empty after sanitation. |
| [EPI-OBJ-snippet-provenance](#epi-obj-snippet-provenance) | Claimed source, recorded time, optional evidence pointer | Attribution and organization; tags are caller categories | SRC-1 `src/core/operations/snippet.ts` | Time is recording time; no source authentication or URL dereference. |
| [EPI-OBJ-thread-summary](#epi-obj-thread-summary) | Caller description or clipped first snippet | Thread description and retrieval cue | SRC-1 `src/core/operations/snippet.ts` | Excerpt may lose scope; metadata is another copy. |
| [EPI-OBJ-linked-files](#epi-obj-linked-files) | This stored path is associated with this thread | File-to-thread lookup | SRC-1 `src/core/operations/explain.ts` | Not a per-snippet attribution or proof the path exists. |
| [EPI-OBJ-thread-related](#epi-obj-thread-related) | Caller selects two threads as related | Navigation | SRC-1 `src/core/operations/relate.ts` | No logical relation or guaranteed symmetry. |
| [EPI-OBJ-thread-metadata](#epi-obj-thread-metadata) | IDs, dates, counts and summary projection | List, gate and refresh input | SRC-1 `src/core/storage.ts` | Can diverge across the separate thread and metadata writes. |
| [EPI-OBJ-pending-tracked](#epi-obj-pending-tracked) | Path passed applicable tracking checks; count and times of accepted upserts | Candidate for later attachment | SRC-1 `src/commands/track.ts` | Not a record of edit contents, a verified edit count or a guarantee of current unlinkedness. |
| [EPI-OBJ-semantic-entries](#epi-obj-semantic-entries) | Position, ID and other lineage metadata; truth-apt content in vectors not determinable | Similarity ranking | SRC-1 `src/core/operations/semantic.ts` | Preview is not a binding to the current text served. |
| [RT-CMP-all-minilm-l6v2](runtime.md#rt-cmp-all-minilm-l6v2) | Individuated propositions in weights not determinable | Feature extraction | SRC-1 `src/embeddings/embedder.ts` | See supplied component for version and mutability. |
| [EPI-OBJ-audit-data](#epi-obj-audit-data) | Path check outcomes, structural/age/repetition classifications and removal report | Diagnosis and cleanup | SRC-1 `src/core/operations/audit.ts` | Reported removed entries need not be committed. |
| [EPI-OBJ-analytics-result](#epi-obj-analytics-result) | Store counts, age buckets and occurrence summaries | Usage insights | SRC-1 `src/core/operations/analytics.ts` | No evidence of actual reading, usefulness or later change. |
| [EPI-OBJ-feature-status](#epi-obj-feature-status) | Static feature/version text | Capability discovery | SRC-1 `src/commands/status.ts`, `src/mcp/server.ts` | Not index health. |
| [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance) | None necessary: capture, review and reuse instructions | Guide external host decisions | SRC-1 `skills/threadlinking/SKILL.md` | Advice, not a predicate on a Node write. |

## Authority-route ledger

Implementation status here is not an observation. Unless shown otherwise, results concern the current request or later reads of persisted state, not observed host use. Open requests are caller-selected; confirmation or a choice to invoke is not an independent evaluator of the content.

| Route ID | Route function | Architectural status | Object/candidate ID | Content/update relation | Transition or check target | Evaluator/condition and domain | Activation and timing | Possible or observed result | Implemented force | Epistemic authority and scope | Operational authority | Behavioral-authority path | Evidence source ID and local anchor | Claim IDs or none | Mismatch marker or none | Gap/limit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [EPI-RTE-review-history](#epi-rte-review-history) | other — describe | doctrine only | [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance) | no content change | Prospective usefulness or fidelity of a presented history | Host/human judgment if exercised; no reference answer | Capture or review request | Ask, skip, present or suggest follow-up | Advisory only | No established warrant | May guide what is proposed or asked next | Host, skills and MCP instructions, advisory, current session | SRC-1 `skills/threadlinking/SKILL.md` | [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions) | none | Host action not observed; dates absent from review's prescribed show result |
| [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet) | content transformation | implemented | [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | truth-apt transformation: acquisition/import | Caller text or CLI file becomes input | Explicit arguments or file read; not code inspection | Capture request before sanitation | Text or input error | File read failure blocks capture | Source warrant unknown; caller or file identity alone is not verification | Supplies candidate | addSnippet, arguments, permissive, current call | SRC-1 `src/commands/snippet.ts` | [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions) | none | No transcript or code validation |
| [EPI-RTE-sanitize-snippet](#epi-rte-sanitize-snippet) | content transformation | implemented | [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | truth-apt transformation: indeterminate | Input string to bounded stored string | Control stripping, trim and cap | After raw nonblank guard | Loss of characters or changed meaning | Output replaces raw text for admission | Semantic preservation not guaranteed | Changes comparison and later exposed evidence | Core, string value, enforcing, capture and later reads | SRC-1 `src/core/operations/snippet.ts` | [EPI-CLM-complete-history](#epi-clm-complete-history) | scoped mismatch; see comparison | No semantic equivalence check; see concrete trace |
| [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet) | check/evidence production | implemented | [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | no content change | Raw nonblank input and recent stored text equality | String trim, ID/optional URL syntax and equality against last ten in existing thread | Before write or inside append update | Error or duplicate flag | Core result consumed at admission | Only string/syntax facts; not relevance, full-history equality or source truth | Enables rejection or no-append | Core guard, enforcing, current call | SRC-1 `src/core/operations/snippet.ts` | [EPI-CLM-complete-history](#epi-clm-complete-history) | scoped mismatch; see comparison | Same text with changed metadata may be dropped |
| [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet) | disposition/acceptance | implemented | [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | no content change | Append or auto-create vs reject or skip | Caller proposes; core guards decide; host confirmation optional to the implementation | Open capture request | New instance, error, or duplicate success without append | Enforces storage admission, not epistemic acceptance | None on decision content | Enables append and indexing; duplicate suppresses both | Core branch, enforcing, current call; status advisory to caller | SRC-1 `src/core/operations/snippet.ts` | [EPI-CLM-complete-history](#epi-clm-complete-history) | scoped mismatch; see comparison | MCP can say saved after duplicate; supplied runtime evidence |
| [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet) | retention | implemented | [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | no content change | Admitted text and metadata to JSON | Successful save or update | After admission | Thread file then metadata update | Read-back survives successful write | No added warrant | Makes retained material selectable later | Show, explain, search and export, JSON read, permissive, later calls | SRC-1 `src/core/operations/snippet.ts` | [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions) | none | No per-snippet withdrawal API in dispatch |
| [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet) | content transformation | implemented | [EPI-OBJ-snippet-provenance](#epi-obj-snippet-provenance) | truth-apt transformation: indeterminate | Source label, URL, tags and recording time | Supplied/default source; clock; optional CLI URL parsing; string normalization | At capture | Metadata stored beside snippet | Changes lineage exposed to consumers | Clock stamp or URL syntax only, not attribution identity | Tag and metadata consumers can select or present fields | Show, export and analytics, fields, ranking or advisory, later calls | SRC-1 `src/core/operations/snippet.ts` | [EPI-CLM-history-fields](#epi-clm-history-fields) | scoped mismatch; see comparison | MCP show/explain omit time and URL |
| [EPI-RTE-derive-summary](#epi-rte-derive-summary) | content transformation | implemented | [EPI-OBJ-thread-summary](#epi-obj-thread-summary) | truth-apt transformation: indeterminate | Snippet to summary on implicit create | First line or initial 80 code units; length-dependent ellipsis | New ID, no explicit summary | Literal excerpt | Automatically becomes a separate field | Input does not warrant every standalone reading of the excerpt | Supplies list and search cues | List/search and rebuild, summary field, advisory or ranking, later calls | SRC-1 `src/core/operations/snippet.ts` | [EPI-CLM-complete-history](#epi-clm-complete-history) | scoped mismatch; see comparison | No preservation guarantee; see concrete trace |
| [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads) | disposition/acceptance | implemented | [EPI-OBJ-thread-summary](#epi-obj-thread-summary) | truth-apt transformation: acquisition/import | Explicit create/update of summary and chat pointer | Caller chooses; code checks IDs and transforms fields; update parses URL, create does not | Open create/update | Success or error | Enforces request and storage shape | Source warrant unknown; no semantic acceptance | Creates or replaces description; later search consumes it | Writer, enforcing, current call; readers advisory later | SRC-1 `src/commands/update.ts` | [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions) | none | No summary re-embedding in update; no retained critique or undo |
| [RT-RTE-file-association](runtime.md#rt-rte-file-association) | check/evidence production | implemented | [EPI-OBJ-linked-files](#epi-obj-linked-files) | no content change | Resolved path exists at attach check | Filesystem existence; separate exact membership check | Attach before mutation / in thread update | Missing-path warning or already-linked result | Existence advisory, membership operative | Momentary path condition only | Missing path does not veto attach | CLI/MCP result to caller, advisory, current call | SRC-1 `src/core/operations/attach.ts` | [EPI-CLM-explain-reasons](#epi-clm-explain-reasons) | scoped mismatch; see comparison | Not a test of evidential relevance |
| [RT-RTE-file-association](runtime.md#rt-rte-file-association) | operational admission/selection/consumption | implemented | [EPI-OBJ-linked-files](#epi-obj-linked-files) | no content change | Add/remove link and remove pending on new attach | Explicit caller path plus ID/membership checks | Open attach/detach | Write, already-linked, or fail | Enforces link membership; pending write separate | Only the stored relation | Changes exact-path recall; detach does not restore pending | Explain/context, thread fields, enforcing selection, later reads | SRC-1 `src/core/operations/attach.ts` | [EPI-CLM-explain-reasons](#epi-clm-explain-reasons) | scoped mismatch; see comparison | Independent from correctness of explanation |
| [EPI-RTE-relate-threads](#epi-rte-relate-threads) | operational admission/selection/consumption | implemented | [EPI-OBJ-thread-related](#epi-obj-thread-related) | no content change | Add/remove caller-selected thread relation | IDs, non-self on relate, endpoints and stored membership | Open CLI request | Changed, existing or error | Enforces mutations separately | Only asserted navigation edge | Changes related IDs served by show | Show text/JSON, advisory, later calls | SRC-1 `src/core/operations/relate.ts` | none | none | First-side already-related branch can leave asymmetric state unrepaired |
| [RT-RTE-track-pending](runtime.md#rt-rte-track-pending) | check/evidence production | implemented | [EPI-OBJ-pending-tracked](#epi-obj-pending-tracked) | no content change | Eligibility of path at tracking time | Exists, ignore and linked-path checks | Host Edit/Write callback or direct call | Skip or eligible | Enforces upsert admission | Facts about inspected path/state, not occurrence of code edit | Eligible path can be counted | Tracker, booleans, enforcing, current call | SRC-1 `src/commands/track.ts` | [EPI-CLM-hook-coverage](#epi-clm-hook-coverage) | scoped mismatch; see comparison | Direct call need not correspond to any edit |
| [RT-RTE-track-pending](runtime.md#rt-rte-track-pending) | retention | implemented | [EPI-OBJ-pending-tracked](#epi-obj-pending-tracked) | no content change | Upsert candidate and times/count | Pending write after checks | Each eligible track request | New entry or increment | Persists candidate if write succeeds | No warrant for decision text or current unlinkedness | Makes later discovery possible | Context/list, pending JSON, permissive, later calls | SRC-1 `src/commands/track.ts` | [EPI-CLM-hook-coverage](#epi-clm-hook-coverage) | scoped mismatch; see comparison | Quiet or swallowed errors; expiry uses first seen |
| [RT-RTE-session-context](runtime.md#rt-rte-session-context) | operational admission/selection/consumption | implemented | [EPI-OBJ-pending-tracked](#epi-obj-pending-tracked) | no content change | Select threads and pending paths for discovery | Project path-string prefix, or global view; pending load applies age and view applies ignore rules, with no linked-path exclusion | Installed SessionStart callback or explicit CLI `context` | Names and pending cues or silence; direct JSON exposes more fields, not bodies | Enforces view selection, not project access | Displayed pending path need not be currently unlinked | Offers cues; no detail fetch is forced | Hook stdout to host if delivered, or direct CLI stdout, advisory, current session/request | SRC-1 `src/commands/context.ts` | [EPI-CLM-hook-coverage](#epi-clm-hook-coverage) | scoped mismatch; see comparison | No replay or observed host delivery; prefix siblings qualify |
| [EPI-RTE-list-pending](#epi-rte-list-pending) | operational admission/selection/consumption | implemented | [EPI-OBJ-pending-tracked](#epi-obj-pending-tracked), [EPI-OBJ-thread-metadata](#epi-obj-thread-metadata) | no content change | Select thread entries and pending candidates for requested inventory | Optional metadata ID prefix and age predicates on threads; pending excludes ignored paths and exact paths linked in any loaded thread, then sorts by last modification | Explicit CLI `list` without `--clear-pending` | Thread IDs and clipped summaries; pending count and up to eight paths | Enforces output membership and display cap, not access | Not linked in threads loaded for this check, not a guarantee beyond that snapshot | Lets caller choose a thread or attachment; no subsequent call forced | CLI stdout to requesting caller, advisory, current request | SRC-1 `src/core/operations/list.ts` | none | none | No project path filter or hook delivery; summary previews can lose qualifiers |
| [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall) | operational admission/selection/consumption | implemented | [EPI-OBJ-linked-files](#epi-obj-linked-files) | no content change | Exact path to thread candidates | Resolved-path membership in readable thread JSON | Explain call | All snippets for each matching thread, none or error | Enforces file-to-thread selection | Only stored match | Allows caller to view threaded reasons | Explain result, permissive, current call | SRC-1 `src/core/operations/explain.ts` | [EPI-CLM-explain-reasons](#epi-clm-explain-reasons) | scoped mismatch; see comparison | No check that file or each snippet supports the why |
| [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall) | operational admission/selection/consumption | implemented | [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | no content change | Stored texts to selected threads or snippet subset | ID/tag or normalized substring in ID, summary or text | Show/search call | Match/nonmatch or read error | Enforces selection, does not validate reasons | Store-relative match only | Surfaces selected material | CLI/MCP return, permissive, current call | SRC-1 `src/core/operations/search.ts` | [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions) | none | Keyword hit is no rationale test |
| [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall) | content transformation | implemented | [EPI-OBJ-snippet-provenance](#epi-obj-snippet-provenance), [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | truth-apt transformation: non-ampliative reshaping | Project fields or serialize selected values without clipping them | CLI JSON on match and MCP show/explain body and field selection; MCP omits stored time and URL | After recall selection, on these branches only | Selected values, not the whole stored record in every adapter | Determines which intact values reach caller | Only preserved fields are conveyed; neither omitted lineage nor origin is warranted | Prescribed host chronology lacks saved times in MCP show/explain | Host or CLI caller, projected return, advisory, current call | SRC-1 `src/mcp/server.ts` | [EPI-CLM-history-fields](#epi-clm-history-fields) | scoped mismatch; see comparison | CLI explain and keyword search print prose on no match, even with JSON requested |
| [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall) | content transformation | implemented | [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | truth-apt transformation: indeterminate | Stored reason to CLI show/explain text preview | Show selects and truncates first line; explain text limits lines and width | After successful selection on CLI preview branches | Text fragment can omit scope or conditions | Renderer determines visible excerpt | Cannot assume the excerpt conveys the same claim; no semantic comparison or warranted new inference | Caller receives less than the stored reason and must request a fuller view to recover missing text | CLI stdout, advisory, current call | SRC-1 `src/commands/show.ts` | [EPI-CLM-history-fields](#epi-clm-history-fields) | scoped mismatch; see comparison | A later line may qualify the first; not faithful reshaping over arbitrary text |
| [EPI-RTE-export-history](#epi-rte-export-history) | content transformation | implemented | [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | truth-apt transformation: non-ampliative reshaping | Selected stored values to JSON or unclipped Markdown snippet bodies | Explicit/default-all selection and serialization or formatting; classification limited to values carried intact | MCP export in JSON or Markdown | JSON data or Markdown history | No admission or write by formatter | Reports carried values only; Markdown is not a full field projection | Caller can copy output elsewhere | MCP text, advisory, request; copies not tracked | SRC-1 `src/core/operations/export.ts` | [EPI-CLM-complete-history](#epi-clm-complete-history) | scoped mismatch; see comparison | No guarantee that the stored history is complete |
| [EPI-RTE-export-history](#epi-rte-export-history) | content transformation | implemented | [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | truth-apt transformation: indeterminate | Timeline reason text to preview | Select events with timestamps and sort by recorded time; clip snippet text at 100 code units for one thread or 60 for all | MCP export in timeline format | Ordered dated events with potentially scope-stripped previews | Formatter controls delivered text; no write | Ordering is store-relative; arbitrary clipped text is not guaranteed to convey the stored claim | Caller may use or copy a partial reason | MCP text, advisory, request; copies not tracked | SRC-1 `src/core/operations/export.ts` | [EPI-CLM-complete-history](#epi-clm-complete-history) | scoped mismatch; see comparison | Undated events omitted; a cutoff may hide a qualification despite ellipsis |
| [EPI-RTE-count-usage](#epi-rte-count-usage) | content transformation | implemented | [EPI-OBJ-analytics-result](#epi-obj-analytics-result) | truth-apt transformation: entailed derivation | Loaded records to counts and rankings by occurrence | Deterministic arithmetic/comparison over read records and clock | Analytics request | Aggregate and projected MCP text | Advisory; no result-fed mutation | Only store-relative counts; active means most snippets, not usage | Can inform caller, not policy itself | MCP formatter, advisory, current call | SRC-1 `src/core/operations/analytics.ts` | none | none | MCP omits source counts and oldest/newest; unparseable records can be skipped upstream |
| [EPI-RTE-list-features](#epi-rte-list-features) | other — describe | implemented | [EPI-OBJ-feature-status](#epi-obj-feature-status) | no content change | Static feature/version description | Literal arrays/text, no index probe | Status call | Catalogue | Advisory | Version label and listed feature names only | No health gate; cannot establish missing/stale data | CLI/MCP stdout/result, advisory, current call | SRC-1 `src/commands/status.ts` | [EPI-CLM-index-status](#epi-clm-index-status) | scoped mismatch; see comparison | Unlike init --status, no setup probe |
| [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh) | content transformation | implemented | [EPI-OBJ-semantic-entries](#epi-obj-semantic-entries) | non-truth-apt policy/content update: search representation and lineage metadata | Texts to vectors, IDs, positions, timestamps and previews | Feature extractor and indexing code, no answer labels | Async accepted append or explicit reindex | Derived ranking data or failure | Determines input available to later search | No content truth or retained proof | Candidate ranking set changes if write succeeds | Semantic query, local vector records, ranking, later calls | SRC-1 `src/core/operations/semantic.ts` | [EPI-CLM-semantic-meaning](#epi-clm-semantic-meaning) | none | Truth-apt representation not determinable; no weight update |
| [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh) | retention | implemented | [EPI-OBJ-semantic-entries](#epi-obj-semantic-entries) | no content change | Store derivative records | Async add or rebuild subset after clear; zero-thread early return | After embedding/maintenance | Persisted vectors, empty/partial state or old entries | Best effort on append; rebuild is not rollback | No consistency certificate | Later query can rank on old or new vectors | Vectra query via wrapper, ranking, later calls | SRC-1 `src/core/operations/semantic.ts` | [EPI-CLM-semantic-meaning](#epi-clm-semantic-meaning) | none | No transactional restore |
| [EPI-RTE-check-index-age](#epi-rte-check-index-age) | lineage/freshness/recovery | implemented | [EPI-OBJ-semantic-entries](#epi-obj-semantic-entries) | no content change | Index presence and metadata-vs-vector timestamps | Accessor, filesystem stats and wrapper stale test | Before query | Possible missing error, reload and/or warning | Reload changes wrapper; warning does not veto returned hits | Timestamp comparison, not item identity | CLI can see warning; MCP gets results without it | CLI display advisory; semantic accessor enforcing reload, query horizon | SRC-1 `src/core/operations/semantic.ts` | [EPI-CLM-semantic-meaning](#epi-clm-semantic-meaning) | none | Accessor can initialize empty index before existence check |
| [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query) | operational admission/selection/consumption | implemented | [EPI-OBJ-semantic-entries](#epi-obj-semantic-entries) | no content change | Query to ranked current threads and snippet-position previews | Vector search, grouped scores, current metadata/load requirement | Explicit query | Ranked results/no hits/error | Ranking and readability condition operative | Similarity score, not calibrated probability or content verdict | Can change which threads/positions reach caller | Search consumer, ranked CLI/MCP result, current call | SRC-1 `src/core/operations/semantic.ts` | [EPI-CLM-semantic-meaning](#epi-clm-semantic-meaning) | none | MCP can show changed text at same slot; max has zero floor |
| [EPI-RTE-audit-dead-paths](#epi-rte-audit-dead-paths) | check/evidence production | implemented | [EPI-OBJ-audit-data](#epi-obj-audit-data) | truth-apt transformation: entailed derivation | Candidate broken association at audit time | Node filesystem existence over loaded link strings | CLI audit, before possible fix | Broken set or error | Advisory dry run; supplies apply candidates | Absence as reported by existsSync at check, not permanent or topical | Enables fix proposal only | CLI preview and dropDeadLinks input, advisory/permissive, same invocation | SRC-1 `src/core/operations/audit.ts` | none | none | Unreadable/unparseable thread files may not be audited |
| [EPI-RTE-audit-store-shape](#epi-rte-audit-store-shape) | check/evidence production | implemented | [EPI-OBJ-audit-data](#epi-obj-audit-data) | truth-apt transformation: entailed derivation | Orphan, stale and duplicate classifications | Shape/no-summary-no-files, floored day age, path string repeats | Audit scan | Counts in CLI | Advisory only, no fixes for these labels | Store-relative definitions, not irrelevance or counterevidence | No enforcement | CLI output to caller, advisory, current call | SRC-1 `src/commands/audit.ts` | none | none | Metadata/date quality matters; repeated path may be legitimate |
| [EPI-RTE-apply-dead-removals](#epi-rte-apply-dead-removals) | disposition/acceptance | implemented | [EPI-OBJ-linked-files](#epi-obj-linked-files) | no content change | Withdraw candidate links | CLI flags plus still-linked exact path and fresh existsSync veto | Apply only with both flags and candidates | Keep/skip, remove or fail per thread | Enforces conditional removal | Acceptance only of cleanup for current path availability, not retraction of reason | Later explain/context lose that link if committed | Persistent association to selectors, enforcing, later reads | SRC-1 `src/core/operations/audit.ts` | none | none | No cross-thread rollback; removed count can precede commit |
| [EPI-RTE-prune-pending](#epi-rte-prune-pending) | disposition/acceptance | implemented | [EPI-OBJ-pending-tracked](#epi-obj-pending-tracked) | no content change | Filter pending candidates; not reasons | Age-filtered load then current ignore policy | CLI prune | Overwrite, count and optional ignored paths or error | Enforces pending rewrite | Only policy match plus expiry, not a judgment of relevance | Later pending views omit entries | Pending JSON to list/context, enforcing, later calls | SRC-1 `src/core/operations/prune.ts` | none | none | Expired entries can disappear uncounted; no lock spanning read/filter/write |
| [EPI-RTE-clear-pending](#epi-rte-clear-pending) | disposition/acceptance | implemented | [EPI-OBJ-pending-tracked](#epi-obj-pending-tracked) | no content change | Drop entire pending set | Explicit switch, no per-path review | CLI list --clear-pending | Success or error text | Enforces reset on success | No verdict on files or reasons | Later lists lose candidates | Pending JSON, enforcing, later reads | SRC-1 `src/commands/list.ts` | none | none | CLI prints message but no explicit failure exit on this branch |
| [EPI-RTE-delete-primary](#epi-rte-delete-primary) | disposition/acceptance | implemented | [EPI-OBJ-snippet-content](#epi-obj-snippet-content) | no content change | Remove thread and primary reasons | Caller target; CLI delete/clear prompts unless yes; MCP no server prompt | Explicit delete or bulk clear | Aborted, deleted, partial bulk failure or error | Enforces primary removal | No content refutation | Removes from primary retrieval on success | Local store to recall selectors, enforcing, later calls | SRC-1 `src/commands/clear.ts` | [EPI-CLM-delete-cleanup](#epi-clm-delete-cleanup) | scoped mismatch; see comparison | No built-in undo or revocation of copies |
| [EPI-RTE-clean-delete-derivatives](#epi-rte-clean-delete-derivatives) | lineage/freshness/recovery | implemented | [EPI-OBJ-semantic-entries](#epi-obj-semantic-entries) | no content change | Withdraw references and indexed data for deleted ID | Best-effort edits of listed neighbors and delete-by-ID on single delete; bulk bypasses both | Around primary delete | Some cleanup, success despite cleanup failure or residual | No invariant for residual references/vectors | Absence from normal result is not erasure | Normal semantic results still require current metadata and thread | Neighbor show and vector query, advisory/ranking, later calls | SRC-1 `src/core/operations/delete.ts` | [EPI-CLM-delete-cleanup](#epi-clm-delete-cleanup) | scoped mismatch; see comparison | Same ID reused can reconnect stale vector to current content |
| [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads) | lineage/freshness/recovery | implemented | [EPI-OBJ-thread-metadata](#epi-obj-thread-metadata) | no content change | Rekey retained thread | Validate old/new IDs, then save-new/delete-old | CLI rename | New ID or possible partial effect | Rekeys primary retrieval; does not rewrite related IDs or vectors | Copy, not verified correction | Old ID stops selecting a primary record on success | Readers, IDs, enforcing, later calls | SRC-1 `src/commands/rename.ts` | none | none | Reindex is separate; no atomic move across representations |
| [RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store) | lineage/freshness/recovery | implemented | [EPI-OBJ-thread-metadata](#epi-obj-thread-metadata) | truth-apt transformation: acquisition/import | Legacy records into current layout | Legacy exists, metadata absent, JSON/top-level checks | Applicable storage access | Migration or backup/start fresh | New files determine subsequent reads | Source warrant unknown; no snippet checks | Enables read-back of old candidates, or omits invalid legacy state | Local store, enforcing, later calls | SRC-1 `src/core/storage.ts` | [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions) | none | No automatic restore from backup |
| [RT-RTE-install-integration](runtime.md#rt-rte-install-integration) | behavior/policy adaptation | implemented | [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance) | non-truth-apt policy/content update: install fixed host instructions, callbacks and defaults | Config presence/version and caller choices to scaffold writes | Installer checks and operator/default authorization, not outcome feedback | Explicit init, status-only branch read-only | Present/skipped/configured or error | Files afford later use; not a host guarantee | No decision-content warrant | May change host tool/callback availability upon reload | Host settings/instructions, permissive/advisory, later sessions | SRC-1 `src/commands/init.ts` | [EPI-CLM-hook-coverage](#epi-clm-hook-coverage) | scoped mismatch; see comparison | No observed activation or evidence-directed self-revision |
| [EPI-RTE-test-local-contracts](#epi-rte-test-local-contracts) | check/evidence production | implemented | Test fixture and verdict, not [EPI-OBJ-audit-data](#epi-obj-audit-data) itself | no content change | Expected software behavior on fixtures | Vitest assertions and CI OS/Node matrix | Test/CI invocation | Would pass/fail; no supplied result | CI job can fail; store does not consume results | Fixture contract only | No automatic product or knowledge admission shown | CI job, pass/fail, enforcing at job horizon | SRC-1 `.github/workflows/ci.yml` | none | none | No test run or deployment/quality evidence |

Supporting implementation anchors for the route comparisons. For example, a stored reason with first line “We require Redis” and second line “only in tests” displays only “We require Redis” in CLI `show` text; the JSON branch carries both lines of the selected snippet. This is a deduction from the rendering code, not an observed misreading.

> const lines = content.split('\n');
>         const preview = truncate(lines[0], 70);
> --- `src/commands/show.ts`

> if (!input.content?.trim()) {
> --- `src/core/operations/snippet.ts`

> const snippetContent = sanitizeString(input.content.trim(), MAX_SNIPPET_LENGTH);
> --- `src/core/operations/snippet.ts`

> message: 'Duplicate snippet detected — this content matches a recent snippet. Not added.',
> --- `src/core/operations/snippet.ts`

> existing.score = Math.max(existing.score, result.score);
> --- `src/core/operations/semantic.ts`

> thread.summary = sanitizeString(options.summary, MAX_SUMMARY_LENGTH);
> --- `src/commands/update.ts`

> updated = fn(thread);
> 
>     // Save thread file atomically
>     atomicWrite(threadPath, JSON.stringify(updated, null, 2));
> --- `src/core/storage.ts`

> const fixResult = dropDeadLinks(broken);
> --- `src/commands/audit.ts`

> const { results } = result.data!;
> 
>       if (results.length === 0) {
>         return {
>           content: [{ type: 'text', text: 'No semantically similar threads found.' }],
> --- `src/mcp/server.ts`

> parts.push(`**[${i + 1}]** ${s.source || 'unknown'}${tags}`);
>             parts.push(s.content);
> --- `src/mcp/server.ts`

## System-claim versus route comparison

| Claim ID | Claimed operation or warrant | Claim source ID/anchor and evidence layer | Doctrine/design support | Implemented route IDs | Observed-run support | Causal support and design limits | Supported conclusion | Mismatch/unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions) | Save decision rationale for future users or sessions | SRC-1 `skills/threadlinking/SKILL.md`; doctrine/design | Capture and retrieval guidance | [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet), [RT-RTE-file-association](runtime.md#rt-rte-file-association), [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall) | None supplied | No contrast on recall or decisions | Wired caller capture and recall; host decides when to use | No in-boundary detection of code reasons; actual host detection, reliance and benefit uninspected |
| [EPI-CLM-complete-history](#epi-clm-complete-history) | Complete cross-session decision history | SRC-1 `README.md`; doctrine/design | Persistent project threads across sessions | [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet), [EPI-RTE-sanitize-snippet](#epi-rte-sanitize-snippet), [EPI-RTE-derive-summary](#epi-rte-derive-summary), [EPI-RTE-export-history](#epi-rte-export-history) | None supplied | No intervention/comparison; implementation contrast only | Retention/reload wired; completeness is not enforced. Selective capture and clipped export previews are counterexamples, and sharing across machines/users is not wired by local JSON. | Coverage not guaranteed |
| [EPI-CLM-hook-coverage](#epi-clm-hook-coverage) | Automatic tracking and immediate context | SRC-1 `README.md`; doctrine/design | Edit and session callbacks | [RT-RTE-track-pending](runtime.md#rt-rte-track-pending), [RT-RTE-session-context](runtime.md#rt-rte-session-context), [RT-RTE-install-integration](runtime.md#rt-rte-install-integration) | None supplied | No intervention/comparison; implementation contrast only | Callbacks are scaffolded; ignored, absent and already-linked paths are skipped. Session output is filtered cues, not all unlinked paths or saved reasoning. | Universal tracking and full context not guaranteed |
| [EPI-CLM-explain-reasons](#epi-clm-explain-reasons) | Explain why a file exists | SRC-1 `src/mcp/server.ts`; doctrine/design | File association as evidence pointer | [RT-RTE-file-association](runtime.md#rt-rte-file-association), [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall) | None supplied | No intervention/comparison; implementation contrast only | Only finds stored thread membership and returns thread-level content. A match can concern another file or a missing path. | Not reason derivation |
| [EPI-CLM-history-fields](#epi-clm-history-fields) | Present the full history with dates | SRC-1 `skills/thread-review/SKILL.md`; doctrine/design | Host asks threadlinking_show, then presents chronology | [EPI-RTE-review-history](#epi-rte-review-history), [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall), [EPI-RTE-export-history](#epi-rte-export-history) | None supplied | No intervention/comparison; implementation contrast only | Prescribed show text omits dates and URLs; /explain asks for saved time and /context asks for timestamps and URLs. CLI JSON or MCP JSON export is a separate route; instructions do not prescribe it as fallback. | Prescribed history projection insufficient |
| [EPI-CLM-semantic-meaning](#epi-clm-semantic-meaning) | Search by meaning rather than keyword | SRC-1 `README.md`; doctrine/design | Named local embedding model | [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query), [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh), [EPI-RTE-check-index-age](#epi-rte-check-index-age) | None supplied | No intervention/comparison; implementation contrast only | Wired vector-similarity ranking; no warrant of semantic relevance, completeness or current snippet identity. | Meaning quality unknown |
| [EPI-CLM-index-status](#epi-clm-index-status) | Status checks index status | SRC-1 `README.md`; doctrine/design | Feature and health check as documented | [EPI-RTE-list-features](#epi-rte-list-features) | None supplied | No intervention/comparison; implementation contrast only | MCP status is static text. It does not inspect index presence or freshness. | Index-status mismatch |
| [EPI-CLM-delete-cleanup](#epi-clm-delete-cleanup) | Permanent deletion and reference cleanup | SRC-1 `src/mcp/server.ts`; doctrine/design | Primary removal plus derivative cleanup | [EPI-RTE-delete-primary](#epi-rte-delete-primary), [EPI-RTE-clean-delete-derivatives](#epi-rte-clean-delete-derivatives) | None supplied | No intervention/comparison; implementation contrast only | Single-delete attempts scoped cleanup without guaranteeing it. Bulk clear bypasses that code; no revocation of exports or previously delivered content. | Cleanup is best effort and path specific |

## Bounded conclusion

- **Reasons enter as candidate records.** See [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet), [EPI-RTE-sanitize-snippet](#epi-rte-sanitize-snippet), [EPI-RTE-derive-summary](#epi-rte-derive-summary) and [RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store). External callers or legacy files supply text; source warrant is unknown. A stored source name or syntactically valid URL does not authenticate it. Clipping and projection can degrade visible qualification and provenance. The two source deductions in the shared records show blank stored content after a nonblank input check and an unmarked summary missing a scope restriction; they are not observed failures. Deduplication is about recent string identity, not proof of equivalence or endorsed content. Caller-supplied summaries, file links and related IDs are separate operational assertions. Tags and stale/age checks organize availability, not truth.
- **There is a narrow positive evaluator, but it does not judge reasons.** See [EPI-RTE-audit-dead-paths](#epi-rte-audit-dead-paths), [EPI-RTE-audit-store-shape](#epi-rte-audit-store-shape), [EPI-RTE-apply-dead-removals](#epi-rte-apply-dead-removals) and [EPI-RTE-count-usage](#epi-rte-count-usage). Filesystem results support a time-local classification of paths, and structural predicates/counts are entailed only from the loaded records, clock and definitions. The apply route consumes a fresh existence result against a named cleanup criterion: remove a still-associated candidate path if existence returns false at recheck, for subsequent file discovery/recall. The operator permits the run with flags, the program can veto a candidate, and successful writes enforce loss of the link for later selectors. This is a scoped, evidence-consuming cleanup decision, not an acceptance or retraction of a decision claim. Orphan/stale/duplicate counts and usage aggregates reach people or the host as advice; they do not choose a successor explanation or automatically rewrite policy. Test oracles apply to software fixtures, not to the captured reasons. See [EPI-RTE-test-local-contracts](#epi-rte-test-local-contracts).
- **Recall makes information available without making it authoritative.** See [RT-RTE-session-context](runtime.md#rt-rte-session-context), [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall), [EPI-RTE-review-history](#epi-rte-review-history), [EPI-RTE-export-history](#epi-rte-export-history), [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query) and [EPI-RTE-check-index-age](#epi-rte-check-index-age). The hook surfaces names and candidate paths, not decision text. Requested CLI `list` is separate: it filters out paths linked in loaded threads, while session `context` need not. See [EPI-RTE-list-pending](#epi-rte-list-pending). Exact selectors enforce output membership; semantic scores rank hits. Field projections can omit provenance or a stale warning. Clipped CLI and timeline renderings can also omit qualifications within a reason; carrying intact fields and rendering a preview do not license the same reading. The host can use those cues, but neither compliance nor relevance or benefit was observed. Clearing pending only loses candidate cues. Detach, audit removal and deletion affect different later consumers; no route revokes a result already copied or delivered. See [EPI-RTE-clear-pending](#epi-rte-clear-pending), [EPI-RTE-delete-primary](#epi-rte-delete-primary) and [EPI-RTE-clean-delete-derivatives](#epi-rte-clean-delete-derivatives).
- **Indexing changes future candidate selection, not the underlying model or the warrant of a claim.** See [RT-CMP-all-minilm-l6v2](runtime.md#rt-cmp-all-minilm-l6v2) and [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh). The inspected paths infer with weights rather than modifying them. The named loader lacks a revision/digest, permits remote or cached resolution, and can resolve a different artifact across loads if the remote/default changes. Exact deployed artifact, semantic content in the weights and host model state are not determinable. One qualification to the supplied runtime account: “maximum hit score” describes its grouping except that the accumulator starts at zero (SRC-1 `src/core/operations/semantic.ts`). Thus the computation is max with a zero floor; whether the underlying index returns negative scores here is uninspected.
- **No in-scope production and acceptance of a new rationale was found** in the dispatched routes and host instructions mapped above. Rationale formulation is outside the store; a host or human can formulate or criticize it but that does not make the store a theory builder. Separately: localized rationale can be retained; code consumes text and links for retrieval, not a theory for inference; content-directed criticism of reasons is not established by audit or review; and no inspected retained criticism drives a next round of rationale revision. Persistence reaches later reads; improved capacity (learning) is not demonstrated. Store diagnostics describe selected parts of its own state and audit evidence can modify link state on apply, not general self-modeling or autonomous internal criticism. Computation handles the audit predicates and writes but not the operator's apply choice or the host's decision work. For a self-improvement reading of audit, the objective can be stated independently (avoid dead file links) and the evidence can change a relation consumed by later explain; exercised dependence and improved results across sessions are not shown. Separately, fixed setup scaffolding can change what future hosts are offered, not revise that scaffolding from evaluated outcomes. See [EPI-ABS-rationale-acceptance](#epi-abs-rationale-acceptance), [EPI-RTE-apply-dead-removals](#epi-rte-apply-dead-removals) and [RT-RTE-install-integration](runtime.md#rt-rte-install-integration).

## Shared records

### Operative objects

#### EPI-OBJ-snippet-content
Label: Snippet content

Natural-language caller text in per-thread JSON; the readers render it as a decision candidate, not an executable instruction. Closest supplied record: [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet). Separate text field, not the capture operation; checks are bounded to form and recent string identity. (SRC-1 `src/core/operations/snippet.ts`.)

> content: snippetContent,
> --- `src/core/operations/snippet.ts`

#### EPI-OBJ-snippet-provenance
Label: Snippet source, timestamp, tags and URL

Stored beside text in per-thread JSON. Source and URL act as natural-language attribution/pointers; the tag strings can be formal selectors and timestamps sort exported events. Closest supplied record: [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet). Distinct metadata fields, not the text itself or a verified origin. Core copies source and supplies a recording timestamp; MCP has no snippet URL argument. (SRC-1 `src/core/operations/snippet.ts`.)

> if (input.url) {
>   snippet.url = validateUrl(input.url);
> }
> --- `src/core/operations/snippet.ts`

#### EPI-OBJ-thread-summary
Label: Thread summary

Natural-language summary in thread JSON and its metadata projection; read by list/search and embedded on rebuild. Closest supplied record: [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet). Distinct from the input reason and from the write route; independently writable. (SRC-1 `src/core/operations/snippet.ts`.)

> const firstLine = snippetContent.split('\n')[0].slice(0, 80);
> --- `src/core/operations/snippet.ts`

#### EPI-OBJ-linked-files
Label: Linked files

Path strings in per-thread JSON, formal-symbolic operands for membership selection and natural-language reference cues when presented. Closest supplied record: [RT-RTE-file-association](runtime.md#rt-rte-file-association). Distinct retained association, not the writing operation or file contents. (SRC-1 `src/core/operations/explain.ts`.)

> .filter(([_, thread]) => thread.linked_files?.includes(resolvedPath))
> --- `src/core/operations/explain.ts`

#### EPI-OBJ-thread-related
Label: Related thread IDs

Per-thread JSON related array; formal membership and a rendered pointer, not a logical implication between claims. Closest supplied record: [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads). Distinct stored links; unlike path membership, show surfaces IDs without navigating them automatically. (SRC-1 `src/core/operations/relate.ts`.)

> related.push(otherId);
>       thread.related = related;
> --- `src/core/operations/relate.ts:58-59`

#### EPI-OBJ-thread-metadata
Label: Thread metadata index

JSON projection keyed by thread IDs; formal gate and enumeration input, with a copy of the descriptive summary. Closest supplied record: [RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store). Distinct derived artifact, not migration; compare capture and query also. (SRC-1 `src/core/storage.ts`.)

> meta.threads[id] = extractMeta(thread);
>     return meta;
> --- `src/core/storage.ts`

#### EPI-OBJ-pending-tracked
Label: Pending tracked paths

Pending JSON stores paths, first/last times and counts, used as formal selection operands and rendered cues. Closest supplied record: [RT-RTE-track-pending](runtime.md#rt-rte-track-pending). Distinct stored result, not the track operation. (SRC-1 `src/core/storage.ts`.)

> return now.getTime() - firstSeen.getTime() < expiryMs;
> --- `src/core/storage.ts`

#### EPI-OBJ-semantic-entries
Label: Semantic index entries

Stored local index vectors are distributed-parametric representations consumed by similarity search. Attached ID, positional lineage and timestamp are formal-symbolic; preview is natural-language text, not what binds a current snippet to a hit. Closest supplied record: [RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh). Distinct derived data, not the model or the refresh path. (SRC-1 `src/core/operations/semantic.ts`.)

> snippetIndex,
>       text: content.slice(0, 200),
>       timestamp,
> --- `src/core/operations/semantic.ts`

#### EPI-OBJ-audit-data
Label: Audit and removal data

Transient structured result lists for paths/classifications and removal accounting, consumed programmatically and rendered as CLI diagnostics. Closest supplied record: [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads). Distinct check/disposition data, not the cleanup call; no saved audit ledger. (SRC-1 `src/core/operations/audit.ts`.)

> data: { removed, skipped, failed },
> --- `src/core/operations/audit.ts`

#### EPI-OBJ-analytics-result
Label: Analytics result

Transient numeric fields and ranked tags in a structured return, then projected to MCP text. Closest supplied record: [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall). Distinct report data, not the call; designed for caller interpretation. (SRC-1 `src/core/operations/analytics.ts`.)

> message: 'Analytics generated.',
> --- `src/core/operations/analytics.ts`

#### EPI-OBJ-feature-status
Label: Feature status

Natural-language/static structured catalogue of feature names and version, built into command/server and emitted as text or CLI JSON. No supplied status-route counterpart; setup status is a different object from this catalogue. (SRC-1 `src/commands/status.ts`.)

> console.log(JSON.stringify({ features, version: VERSION }, null, 2));
> --- `src/commands/status.ts`

### Routes

#### EPI-RTE-review-history
Label: Request review and follow-up

See [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance) and [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall) for the overlapping but distinct guidance and data-return records.

Distinct caller-instruction step, overlapping the supplied host guidance and direct recall but not identical to either. Host asks MCP show, interprets returned history, then can offer follow-up or recommend audit/prune/reindex. Caller can decline; no threshold or oracle for the quality of a reason. (SRC-1 `skills/thread-review/SKILL.md`.)

- Immediate return: History or maintenance advice if host follows guidance.
- Later read-back: inapplicable — the instruction does not save the review.
- Delegated visibility: Only the projected MCP body reaches the host through show; dates required by the instruction are absent.
- Selection predicate: User asks for review; host picks thread and optionally suggests a next action.
- Invalidation or expiry: inapplicable — no stored review result to expire.
- Activation or effect: Advice can lead to further calls, not execute them.
- Evidence limits: Doctrine/design only for reviewing; no host decision or output supplied.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> - Stale semantic search results: suggest `threadlinking_reindex`
> --- `skills/thread-review/SKILL.md`

#### EPI-RTE-sanitize-snippet
Label: Sanitize snippet content

Part of: [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet)

The internal transformation supplies stored text and the dedup input. If a valid new ID receives an input consisting of U+0001, JavaScript trim does not strip that character, so the raw guard passes. The sanitizer then removes it; there is no second nonblank check. Assuming save succeeds, the new thread holds a blank snippet. This refutes interpreting the raw guard as a stored-content guarantee. (SRC-1 `src/core/utils.ts`.)

- Immediate return: Resulting string stays internal; capture status is not a copy of the stored string.
- Later read-back: Stored string reaches later recall if admitted.
- Delegated visibility: Same core invoked by both adapters; no separate evaluator.
- Selection predicate: Trim, strip controls except tab/LF/CR, cap at 2,000 code units, trim.
- Invalidation or expiry: No restoration of clipped text from the persisted record.
- Activation or effect: Comparison and stored content depend on this output.
- Evidence limits: Implementation deduction, not an observed input, and general semantic preservation is not established.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> let sanitized = text.replace(/[\x00-\x1f]/g, (char) =>
>     char === '\t' || char === '\n' || char === '\r' ? char : ''
>   );
> --- `src/core/utils.ts`

#### EPI-RTE-derive-summary
Label: Derive summary excerpt

Part of: [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet)

On auto-create without explicit summary, take the trimmed snippet with first line “We require Redis” and second line “only in tests.” Both survive sanitation. The first line is at least ten characters and the full text is under 80, so the summary is “We require Redis” without an ellipsis. That literal extraction is not itself a new explanation; it can invite a broader claim that the source does not warrant. Treat semantic preservation across arbitrary input as indeterminate, not as entailed paraphrase or proof of ampliative production. (SRC-1 `src/core/operations/snippet.ts`.)

- Immediate return: Summary becomes a field, not a separate result of capture.
- Later read-back: Thread and metadata summaries reach list/search; rebuild embeds the field.
- Delegated visibility: Summary text reaches the embedder only on rebuild along this route, not in immediate snippet indexing.
- Selection predicate: New ID and no explicit summary; first-line or first-80 extraction.
- Invalidation or expiry: Caller update can replace summary; vectors not automatically refreshed by that edit.
- Activation or effect: Discovery and ranking may use a scope-stripped string.
- Evidence limits: Source deduction only; no reliance on a clipped claim observed.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> const firstLine = snippetContent.split('\n')[0].slice(0, 80);
>         summary = firstLine.length < 10 ? snippetContent.slice(0, 80) : firstLine;
>         if (snippetContent.length > 80) summary += '...';
> --- `src/core/operations/snippet.ts`

#### EPI-RTE-relate-threads
Label: Relate or unrelate threads

Part of: [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads)

Caller proposes both endpoint IDs or requests withdrawal. Code checks endpoints and applies separate sorted updates; it does not judge whether the two threads share a decision. Caller may reverse via unrelate; no rollback of a one-sided change. No answer oracle. (SRC-1 `src/core/operations/relate.ts`.)

- Immediate return: Already-related, changed, not-related or error message.
- Later read-back: Show renders the current related IDs; JSON returns them.
- Delegated visibility: Explicit endpoint IDs, not underlying deliberation.
- Selection predicate: Existing IDs, non-self on relate, membership of related arrays; skip second relate update if first already has the edge.
- Invalidation or expiry: Unrelate or scoped delete cleanup; rename does not repair references.
- Activation or effect: Changes navigation; no automatic traversal or inference.
- Evidence limits: Source-deduced behavior, not an observed graph invariant.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> if (!alreadyRelated) {
>       updateThread(secondId, (thread) => {
> --- `src/core/operations/relate.ts`

#### EPI-RTE-list-pending
Label: List pending candidates

Part of: [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall)

The CLI registers `list` separately and requests `listThreads` with pending included unless the clear flag takes the write branch. The operation filters metadata thread entries by optional ID prefix/age and filters age-eligible pending paths against all readable threads' links and current ignore policy. It does not use project path prefixes and is not the SessionStart `context` call. (SRC-1 `src/index.ts`, `src/commands/list.ts`, `src/core/operations/list.ts`, `src/commands/context.ts`.)

- Immediate return: CLI thread IDs and summary previews, pending count and at most eight path entries, or an error.
- Later read-back: Reads prior thread and pending writes; no saved result.
- Delegated visibility: inapplicable — the CLI renders to its caller without delegating selection to a host assistant.
- Selection predicate: Metadata thread filters are separate from pending eligibility; pending excludes exact linked paths and ignored entries and sorts by last modified.
- Invalidation or expiry: Recomputed from loaded state; pending load applies expiry.
- Activation or effect: Supplies requested discovery cues, not hook delivery, approval or a further attachment.
- Evidence limits: Implementation only; metadata and loaded thread files can differ, and a displayed count is not evidence that edits occurred.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> const untracked = pendingState.tracked
>         .filter((f) => !allLinkedFiles.has(f.path))
>         .filter((f) => !isIgnored(f.path));
> --- `src/core/operations/list.ts`

#### EPI-RTE-export-history
Label: Export stored history

Part of: [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall)

MCP caller selects ID/all plus JSON/Markdown/timeline. JSON serializes the selected records and Markdown includes unclipped snippet bodies without preserving every field. The timeline orders dated events and clips reason text; the visible preview need not preserve the proposition or its scope. (SRC-1 `src/core/operations/export.ts`.)

- Immediate return: MCP text, or missing-thread/operation error.
- Later read-back: Reads previously persisted threads; export itself is not stored internally.
- Delegated visibility: MCP receives selector; downstream copying is at caller discretion.
- Selection predicate: Requested ID or all; timeline requires event timestamp and sorts by it.
- Invalidation or expiry: No system revocation of external copies.
- Activation or effect: Changes which lineage and reason text the caller sees. For a timestamped 61-character ASCII snippet, the all-thread timeline returns the first 60 plus ellipsis; the single-thread timeline preserves all 61 in its preview. A scope qualifier starting at character 61 would be absent from the all-thread rendering.
- Evidence limits: Implementation formatting, not evidence that the underlying history is complete.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> const preview = (s.content || '').slice(0, 100);
> --- `src/core/operations/export.ts`

> const preview = (s.content || '').slice(0, 60);
> --- `src/core/operations/export.ts`

#### EPI-RTE-count-usage
Label: Count stored usage

Part of: [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall)

Analytics reads store and computes metrics; MCP formats totals, approximate averages, date counts, most-active thread and top five tags, not every computed field. If the sole loaded thread has two snippets, zero paths and no other data, totals are 1, 2 and 0, and it wins most-active at two snippets. This follows from counts over loaded arrays, not from observing any users. (SRC-1 `src/core/operations/analytics.ts`.)

- Immediate return: Projected text, or error.
- Later read-back: Reads retained records; returned metrics are not written back.
- Delegated visibility: Server exposes only its selected fields, not source counts or oldest/newest.
- Selection predicate: All parsed records supplied by loadIndex; lexical tags by occurrence, not distinct users.
- Invalidation or expiry: Recomputed on request; date counts use current clock.
- Activation or effect: Can inform caller; no evaluator or automatic edit consumes output in Threadlinking.
- Evidence limits: Does not establish time spent or value; store and clocks may be incomplete.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> totalSnippets += snippets.length;
>       totalLinkedFiles += files.length;
> --- `src/core/operations/analytics.ts`

#### EPI-RTE-list-features
Label: List feature catalogue

Closest comparisons: [RT-RTE-install-integration](runtime.md#rt-rte-install-integration) checks setup presence; [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query) checks index conditions. Neither is the status catalogue.

Neither supplied installation-status route nor direct store recall is this static CLI/MCP feature listing. Handler renders literals and version; no semantic-index or config read. The two catalogues differ (MCP includes delete, CLI does not). (SRC-1 `src/mcp/server.ts`.)

- Immediate return: Text or CLI JSON catalogue.
- Later read-back: inapplicable — no mutated or retained result.
- Delegated visibility: MCP text to caller; no diagnostic delegated.
- Selection predicate: Explicit CLI or MCP status call.
- Invalidation or expiry: inapplicable — the catalogue is shipped text.
- Activation or effect: Advises user about features but no health-based behavior is wired.
- Evidence limits: Does not diagnose deployment or index state.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> parts.push('## Available Features');
> --- `src/mcp/server.ts`

#### EPI-RTE-check-index-age
Label: Check semantic freshness

Part of: [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query)

Core compares metadata mtime with vector index timestamp; reset/reload then compare again. This check can force wrapper reload and issue a warning, not reject stale hits. CLI consumes warning; the MCP handler destructures results only. (SRC-1 `src/core/operations/semantic.ts`.)

- Immediate return: Missing error when the existence branch fires, or normal result with optional warning.
- Later read-back: Uses existing vector metadata/time, not a retained judgment.
- Delegated visibility: CLI conveys the warning, MCP loses it.
- Selection predicate: Index accessor, existence check, then timestamp comparison when metadata file exists.
- Invalidation or expiry: Reindex or later writes change the input timestamps; no item-level invalidation here.
- Activation or effect: Same call may proceed with stale rankings; warning only advisory.
- Evidence limits: Implementation proxy for freshness, not evidence vectors match current text.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> if (semanticIndex.isStale(stats.mtime)) {
>         // Reset and reload the index to pick up disk changes
>         resetSemanticIndex();
> --- `src/core/operations/semantic.ts`

#### EPI-RTE-audit-dead-paths
Label: Check dead paths

Part of: [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads)

Audit runs the local filesystem reference test over stored paths to propose cleanup. Caller triggers and controls apply; program decides candidate set, with no epistemic oracle beyond the path check domain. (SRC-1 `src/core/operations/audit.ts`.)

- Immediate return: Broken list, with CLI first five normally or all in fix preview; audit error uses exit code 1.
- Later read-back: Reads stored links; no persisted report.
- Delegated visibility: No separate agent; caller sees the CLI projection.
- Selection predicate: Every link in loaded threads for which existsSync returns false.
- Invalidation or expiry: Candidate validity can change before apply; apply rechecks.
- Activation or effect: Findings only become operative via the separate apply route.
- Evidence limits: Does not inspect code, reasons or unreadable thread files.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> if (!existsSync(filePath)) {
>           broken.push({ threadId, path: filePath });
>         }
> --- `src/core/operations/audit.ts`

#### EPI-RTE-audit-store-shape
Label: Check store shape and age

Part of: [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads)

Orphan means non-object/null or falsy summary and zero links, not no snippets; stale means floored date difference strictly greater than threshold; duplicate means multiple recorded occurrences of the same path string, not duplicate decisions. CLI prints counts, and its only apply input is the broken list. (SRC-1 `src/commands/audit.ts`.)

- Immediate return: Three diagnostic counts through CLI, or error.
- Later read-back: Reads thread records; no diagnosis persisted.
- Delegated visibility: CLI caller does not get these lists item-by-item.
- Selection predicate: Structural, timestamp and path-string predicates, not truth tests.
- Invalidation or expiry: Recomputed from current loaded records and time.
- Activation or effect: Advisory only. A 90.9-day date floors to 90 and is not stale at default 90.
- Evidence limits: Dates and input shapes can be incomplete or malformed.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> console.log(`Orphan threads: ${orphans.length}`);
>     console.log(`Stale threads (> ${options.stale}d): ${stale.length}`);
>     console.log(`Duplicates: ${duplicates.length}`);
> --- `src/commands/audit.ts`

#### EPI-RTE-apply-dead-removals
Label: Apply dead link removal

Part of: [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads)

Caller sets both flags; checker supplies candidates, and per-thread mutation rechecks presence. A restored file vetoes removal at check. If a candidate association no longer exists it is neither removed nor necessarily counted skipped. If a write throws after the callback appended a removed entry, that entry can coexist with a failed-thread report. Thus the reported number is not a commit count. Detach is a separate caller-directed withdrawal. No transactional rollback; caller may reattach. (SRC-1 `src/core/operations/audit.ts`.)

- Immediate return: Removed/skipped/failed report; failure sets CLI exit 1 even if some removals succeeded.
- Later read-back: Committed links feed later explain and context; failed/proposed counts are not persisted acceptance.
- Delegated visibility: Local process only; CLI passes report to caller.
- Selection predicate: Both CLI flags, nonempty candidates and still-linked nonexistent path at recheck.
- Invalidation or expiry: File can change after check; later attachment can reinstate link.
- Activation or effect: Enforces unavailability of removed links to future selectors if committed; text remains.
- Evidence limits: Not a refutation of rationale or guarantee across a filesystem race.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> removed.push({ threadId, path: f });
> --- `src/core/operations/audit.ts`

#### EPI-RTE-prune-pending
Label: Prune ignored pending

Part of: [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads)

Caller requests prune, code uses current ignore rules over age-filtered pending snapshot and writes remaining entries. No per-path user decision, oracle or recovery of overwritten candidates. (SRC-1 `src/core/operations/prune.ts`.)

- Immediate return: Counts and optional ignored path details; CLI signals error.
- Later read-back: Later pending readers observe replacement.
- Delegated visibility: No delegated evaluator; local rule files feed matching.
- Selection predicate: Age-filtered load then ignore predicate.
- Invalidation or expiry: Pruned paths can be tracked again if eligible.
- Activation or effect: Removal affects pending discovery only. Expired records may be dropped by rewrite without appearing in ignored-removal count.
- Evidence limits: No cross-update lock/rollback here; not rejection of a rationale.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> savePending({ tracked: filtered });
> --- `src/core/operations/prune.ts`

#### EPI-RTE-clear-pending
Label: Clear pending list

Part of: [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads)

CLI flag directly calls clearPending, replacing pending with empty under updatePending; no prompt, oracle or per-record review. The branch logs result.message and returns, even if core reports failure. (SRC-1 `src/core/operations/list.ts`.)

- Immediate return: Message, with no explicit failure exit set in this branch.
- Later read-back: Later pending lists see empty state on success.
- Delegated visibility: No delegated evaluator.
- Selection predicate: Explicit list flag.
- Invalidation or expiry: New eligible track requests may repopulate; no undo.
- Activation or effect: Suppresses all candidate paths, not stored links or decisions.
- Evidence limits: No observed clear or confirmation.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> updatePending(() => ({ tracked: [] }));
> --- `src/core/operations/list.ts`

#### EPI-RTE-delete-primary
Label: Delete primary records

Part of: [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads)

Caller supplies ID or bulk intent. CLI delete asks one confirmation, bulk clear two, unless --yes; MCP tool directly calls single delete with no Threadlinking prompt. No tests of reason truth or addressable per-snippet undo. Bulk loops over metadata IDs, so a thread file without a metadata entry can survive; it may stop on failure without restoring earlier deletes. (SRC-1 `src/commands/clear.ts`.)

- Immediate return: Abort, status or error; single MCP response can report cleanup counts.
- Later read-back: Later recall can no longer read deleted primary records on success.
- Delegated visibility: MCP server receives ID, not user approval evidence.
- Selection predicate: Caller request plus path-specific CLI gate or direct tool, then primary file/index updates.
- Invalidation or expiry: No built-in undo; prior returns and exports are not revoked.
- Activation or effect: Enforcing primary-store withdrawal; vector and graph cleanup separate.
- Evidence limits: Does not guarantee all copies are erased or every path removes derivatives.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> for (const id of threadIds) {
>         deleteThreadFile(id);
>       }
> --- `src/commands/clear.ts`

#### EPI-RTE-clean-delete-derivatives
Label: Clean derivative references

Part of: [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads)

Single delete attempts edits only for neighbors listed on the target, then primary deletion then vector cleanup. Both derivative failures can be nonfatal. Bulk clear skips this procedure; rename likewise does not transfer vectors or fix references. A surviving vector is filtered while ID is absent, but recreating that ID with a different positional snippet can admit it and display other text. Reindex after repopulation is separate recovery; rebuilding an empty store returns before clear. (SRC-1 `src/core/operations/delete.ts`.)

- Immediate return: Single-delete cleanup counts where available, not an erasure certificate.
- Later read-back: Neighbor show and vector query can read residuals.
- Delegated visibility: Local operation; no separate maintenance decision.
- Selection predicate: Explicit single deletion, target-listed neighbors and ID of vector entries.
- Invalidation or expiry: Later reindex can replace vectors; explicit unrelate can remove extant associations.
- Activation or effect: Influences later related-ID presentation and candidate ranking; no propagated retraction.
- Evidence limits: No run showing stale hit; deduction depends on residual, same ID and matching query hit.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> semanticEntriesRemoved = await semanticIndex.deleteThread(validatedId);
> --- `src/core/operations/delete.ts`

#### EPI-RTE-test-local-contracts
Label: Test local contracts

No supplied test route counterpart; [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads) is an application route targeted by fixture assertions, not a test evaluator.

No supplied runtime route covers CI assertions. Shipped audit tests specify expected dead/live decisions and isolation; lifecycle source specifies expected capture to cleanup operations. Test authors supply fixture conditions and expected results, runner compares them and CI runs tests on an OS/Node matrix. No evidence that this judges snippets or auto-admits a product change. (SRC-1 `tests/audit.test.ts`.)

- Immediate return: Test/CI pass-fail if run; no result supplied.
- Later read-back: inapplicable — no test result is consumed by the application.
- Delegated visibility: CI runner runs suite, not a host-assistant evaluator.
- Selection predicate: Test invocation or declared GitHub triggers.
- Invalidation or expiry: inapplicable — no product result installed by this route.
- Activation or effect: CI job verdict only, not a live check on the knowledge store.
- Evidence limits: Inspected source and test names, no execution or causal experiment.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> it('skips links whose files reappeared between audit and fix', async () => {
> --- `tests/audit.test.ts`

### Claims

#### EPI-CLM-complete-history
Label: Complete cross-session decision history

Claim source: SRC-1 `README.md` (doctrine/design). Overlaps [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions) but is a distinct, stronger claim about completeness or file-specific explanation.

> One thread, many sessions, complete decision history. Works across repos too — the thread lives in `~/.threadlinking/`, not in your project.
> --- `README.md`

#### EPI-CLM-hook-coverage
Label: Automatic tracking and immediate context

Claim source: SRC-1 `README.md` (doctrine/design). Distinct from [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions); this claim covers a specific delivery, discovery or maintenance operation.

> - **PostToolUse** — When Claude creates or edits a file, the hook automatically adds it to the pending files list so nothing slips through untracked.
> --- `README.md`

#### EPI-CLM-explain-reasons
Label: Explain why a file exists

Claim source: SRC-1 `src/mcp/server.ts` (doctrine/design). Overlaps [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions) but is a distinct, stronger claim about completeness or file-specific explanation.

> 'Show why a file exists — the decisions and reasoning that led to it.',
> --- `src/mcp/server.ts`

#### EPI-CLM-history-fields
Label: Present the full history with dates

Claim source: SRC-1 `skills/thread-review/SKILL.md`, `commands/context.md`, `commands/explain.md` (doctrine/design). Distinct from [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions); the narrower question is whether the tool supplies the information the instructions ask the host to present.

> - Date/time
> --- `skills/thread-review/SKILL.md`

> - All snippets with timestamps
> --- `commands/context.md`

> - When the context was saved
> --- `commands/explain.md`

#### EPI-CLM-semantic-meaning
Label: Search by meaning rather than keyword

Claim source: SRC-1 `README.md` (doctrine/design). Distinct from [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions); this claim covers a specific delivery, discovery or maintenance operation.

> Search your threads by meaning, not just keywords:
> --- `README.md`

#### EPI-CLM-index-status
Label: Status checks index status

Claim source: SRC-1 `README.md` (doctrine/design). Distinct from [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions); this claim covers a specific delivery, discovery or maintenance operation.

> | `threadlinking_status` | Check available features and index status |
> --- `README.md`

#### EPI-CLM-delete-cleanup
Label: Permanent deletion and reference cleanup

Claim source: SRC-1 `src/mcp/server.ts` (doctrine/design). Distinct from [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions); this claim covers a specific delivery, discovery or maintenance operation.

> 'Permanently delete a thread and all its snippets. Also cleans up related-thread references and semantic index entries. This cannot be undone.',
> --- `src/mcp/server.ts`

### Evidenced absences

#### EPI-ABS-rationale-acceptance
Label: In-boundary acceptance of produced rationale

- conclusion status: absent

No shipped route was found that produces a rationale and then compares it against independent evidence before licensing use. At `7ebdea7cb25f650f0a2970a7cc89275bf265d1a9`, searched the dispatch in SRC-1 `src/index.ts` (addCommand) and SRC-1 `src/mcp/server.ts` (tool registrations), hook commands in SRC-1 `src/commands/init.ts` (Edit/Write and SessionStart), then traced text inputs, tests, shape checks, existence checks, results, consumers and mutable fields in the coverage table. Compared [RT-RTE-capture-snippet](runtime.md#rt-rte-capture-snippet), [EPI-RTE-audit-dead-paths](#epi-rte-audit-dead-paths), [EPI-RTE-count-usage](#epi-rte-count-usage), [EPI-RTE-review-history](#epi-rte-review-history) and [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query): they differ in object and evaluator; none tests an authored explanation against code, transcript or outcome and records a reliance decision. Closest supplied claim is [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions), which describes recording reasons, not verifying them. This absence is limited to shipped routes; no conclusion about uninspected host deliberation, provider state or tests not run.

> thread.snippets.push(snippet);
> --- `src/core/operations/snippet.ts`

