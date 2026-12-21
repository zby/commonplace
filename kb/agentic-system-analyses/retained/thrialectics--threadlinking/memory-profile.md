---
type: agentic-system-analyses/types/agentic-system-memory-profile.md
description: "Threadlinking memory profile for retained decisions, pending edit paths and their local recall structures"
run-id: AAS-2026-12-21-threadlinking-0f07283476dd-01
source-identity: "https://github.com/thrialectics/threadlinking"
reviewed-boundary: "7ebdea7cb25f650f0a2970a7cc89275bf265d1a9"
memory-comparison:
  version: 2
  scope: "Threadlinking's accumulated decision snippets, summaries, metadata, thread associations and pending edit-path entries; catalog, vector index and mutable pending selectors; legacy import and recovery material; and the shipped capture, maintenance and later CLI, MCP and hook-output routes. Excludes static and installed setup scaffolding, fixed feature-extractor weights and caches, host transcripts, context assembly and permission state, and external reuse of exported copies or compatibility helpers without a shipped consumer."
  axes:
    storage_substrate:
      assessment: known
      units:
        - scope: "Thread reasons, summaries, provenance, tags, paths and related IDs"
          assessment: known
          findings:
            - value: "files"
              basis: wired
              records: [memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-snippet-metadata, memory.md#mem-obj-linked-files, memory.md#mem-obj-related]
              note: "Per-thread JSON is file-backed; the format is not a storage class."
          records: [memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-snippet-metadata, memory.md#mem-obj-linked-files, memory.md#mem-obj-related]
          note: "All parts live in the per-thread store."
        - scope: "Metadata map, pending list, legacy monolith and backup"
          assessment: known
          findings:
            - value: "files"
              basis: wired
              records: [memory.md#mem-obj-meta-index, memory.md#mem-obj-pending-file, memory.md#mem-obj-thread-index-backup]
              note: "The accepted inventory identifies separate filesystem objects."
          records: [memory.md#mem-obj-meta-index, memory.md#mem-obj-pending-file, memory.md#mem-obj-thread-index-backup]
          note: "These are independently persisted from current thread files."
        - scope: "Mutable ignore patterns and semantic refresh stamp"
          assessment: known
          findings:
            - value: "files"
              basis: wired
              records: [memory.md#mem-obj-ignore-patterns, memory.md#mem-obj-last-updated]
              note: "The matcher reads mutable ignore files and semantic query compares a freshness stamp."
          records: [memory.md#mem-obj-ignore-patterns, memory.md#mem-obj-last-updated]
          note: "Each has a file reader."
        - scope: "Semantic vectors and attached locator, timestamp and preview"
          assessment: known
          findings:
            - value: "vector"
              basis: wired
              records: [memory.md#mem-obj-semantic-vector, memory.md#mem-obj-semantic-locator, memory.md#mem-obj-semantic-preview]
              note: "The local vector index interface stores the items and their metadata."
          records: [memory.md#mem-obj-semantic-vector, memory.md#mem-obj-semantic-locator, memory.md#mem-obj-semantic-preview]
          note: "Parts of Vectra items, not separately persisted previews."
      records: [memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-snippet-metadata, memory.md#mem-obj-linked-files, memory.md#mem-obj-related, memory.md#mem-obj-meta-index, memory.md#mem-obj-pending-file, memory.md#mem-obj-thread-index-backup, memory.md#mem-obj-ignore-patterns, memory.md#mem-obj-last-updated, memory.md#mem-obj-semantic-vector, memory.md#mem-obj-semantic-locator, memory.md#mem-obj-semantic-preview]
      note: "The records inventory primary, derivative, recovery and selector stores. Classification is at the shipped interface, not the dependency's internal layout."
    representational_form:
      assessment: partial
      units:
        - scope: "Reasons and summaries in primary and projected displays"
          assessment: known
          findings:
            - value: "natural-language"
              basis: wired
              records: [memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-meta-index, memory.md#mem-bap-decision-recall]
              note: "Show, explanation and list expose claims or descriptions, not executable rules."
          records: [memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-meta-index, memory.md#mem-bap-decision-recall]
          note: "Caller interprets the returned text."
        - scope: "Provenance labels and URL cues on delivering branches"
          assessment: known
          findings:
            - value: "natural-language"
              basis: wired
              records: [memory.md#mem-obj-snippet-metadata, memory.md#mem-obj-thread-summary, runtime.md#rt-rte-direct-recall, memory.md#mem-rte-export-read]
              note: "Readers interpret source labels and pointers as references, not verification."
          records: [memory.md#mem-obj-snippet-metadata, memory.md#mem-obj-thread-summary, runtime.md#rt-rte-direct-recall, memory.md#mem-rte-export-read]
          note: "CLI/MCP projections differ in available fields."
        - scope: "Thread IDs, tags, dates, counts, linked paths and related IDs in store operations"
          assessment: known
          findings:
            - value: "symbolic"
              basis: wired
              records: [memory.md#mem-obj-meta-index, memory.md#mem-obj-snippet-metadata, memory.md#mem-obj-linked-files, memory.md#mem-obj-related, runtime.md#rt-rte-direct-recall, memory.md#mem-rte-export-read]
              note: "Show tests tags, export sorts dates, explain matches paths and delete addresses related IDs; catalog IDs and counts are structured fields."
          records: [memory.md#mem-obj-meta-index, memory.md#mem-obj-snippet-metadata, memory.md#mem-obj-linked-files, memory.md#mem-obj-related, runtime.md#rt-rte-direct-recall, memory.md#mem-rte-export-read]
          note: "Store operations consume these fields as discrete operands."
        - scope: "Pending paths, times, counts and mutable ignore rules"
          assessment: known
          findings:
            - value: "symbolic"
              basis: wired
              records: [memory.md#mem-obj-pending-file, memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-track-pending, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-list-pending]
              note: "Upsert matches paths; views apply age, match and display rules."
          records: [memory.md#mem-obj-pending-file, memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-track-pending, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-list-pending]
          note: "The tracker and views apply recorded fields or rules mechanically."
        - scope: "Semantic vectors in similarity selection"
          assessment: known
          findings:
            - value: "parametric"
              basis: wired
              records: [memory.md#mem-obj-semantic-vector, runtime.md#rt-rte-semantic-query]
              note: "Vectra similarity uses numerical components jointly, not explicit reasons per component."
          records: [memory.md#mem-obj-semantic-vector, runtime.md#rt-rte-semantic-query]
          note: "The parts are consumed together."
        - scope: "Semantic locators and freshness stamp in query and cleanup"
          assessment: known
          findings:
            - value: "symbolic"
              basis: wired
              records: [memory.md#mem-obj-semantic-locator, memory.md#mem-obj-last-updated, epistemic.md#epi-rte-check-index-age, runtime.md#rt-rte-semantic-query, epistemic.md#epi-rte-clean-delete-derivatives]
              note: "The consumers apply explicit grouping, address and mtime rules."
          records: [memory.md#mem-obj-semantic-locator, memory.md#mem-obj-last-updated, epistemic.md#epi-rte-check-index-age, runtime.md#rt-rte-semantic-query, epistemic.md#epi-rte-clean-delete-derivatives]
          note: "Positions/IDs address items or live thread parts; the independent timestamp supplies a comparison."
        - scope: "Indexed preview and item timestamp on any downstream delivery path"
          assessment: inapplicable
          findings: []
          records: [memory.md#mem-obj-semantic-preview, memory.md#mem-obj-semantic-locator, runtime.md#rt-rte-semantic-query]
          note: "The wrapper retains literal preview text and a timestamp, but no adapter renders that copy as the reason or checks item identity using that timestamp."
        - scope: "Legacy monolith map at migration"
          assessment: known
          findings:
            - value: "symbolic"
              basis: wired
              records: [memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store]
              note: "The migrator iterates parsed entries mechanically, using keys to split the old map into thread files and to build the catalog."
          records: [memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store]
          note: "Classification covers the map structure, not the contents of every field."
        - scope: "Original field-level forms in legacy entries"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store]
          note: "Copying the entries does not establish how every original field is used by a reader."
        - scope: "Recovery backup beyond the migration rename"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store]
          note: "The rename retains the original file but establishes no automatic reload or operative use of its contents by a recovery consumer. The backup may be invalid input."
      records: [memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-meta-index, memory.md#mem-bap-decision-recall, memory.md#mem-obj-snippet-metadata, runtime.md#rt-rte-direct-recall, memory.md#mem-rte-export-read, memory.md#mem-obj-linked-files, memory.md#mem-obj-related, memory.md#mem-obj-pending-file, memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-track-pending, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-list-pending, memory.md#mem-obj-semantic-vector, runtime.md#rt-rte-semantic-query, memory.md#mem-obj-semantic-locator, memory.md#mem-obj-last-updated, epistemic.md#epi-rte-check-index-age, epistemic.md#epi-rte-clean-delete-derivatives, memory.md#mem-obj-semantic-preview, memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store]
      note: "Live consumption distinguishes interpreted prose, mechanical selectors and distributed similarity inputs. The legacy input is not resolved field by field."
    lineage:
      assessment: partial
      units:
        - scope: "Reasons composed by the human or host caller; supplied thread descriptions and asserted links"
          assessment: known
          findings:
            - value: "authored"
              basis: afforded
              records: [memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-linked-files, memory.md#mem-obj-related, runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-file-association, runtime.md#rt-rte-maintain-threads, epistemic.md#epi-rte-relate-threads]
              note: "Callers can formulate reasons/descriptions and assert associations; no actual author is identified by the adapter."
          records: [memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-linked-files, memory.md#mem-obj-related, runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-file-association, runtime.md#rt-rte-maintain-threads, epistemic.md#epi-rte-relate-threads]
          note: "Direct composition or selection of a relation is distinguishable from file input."
        - scope: "Snippet from a designated CLI file"
          assessment: known
          findings:
            - value: "imported"
              basis: wired
              records: [memory.md#mem-obj-snippet-content, runtime.md#rt-rte-capture-snippet]
              note: "CLI can acquire text from an existing file."
          records: [memory.md#mem-obj-snippet-content, runtime.md#rt-rte-capture-snippet]
          note: "Known immediate input, not its author."
        - scope: "Generated summary excerpt and metadata projection"
          assessment: known
          findings:
            - value: "other-compiled"
              basis: wired
              records: [memory.md#mem-obj-thread-summary, memory.md#mem-obj-meta-index, memory.md#mem-obj-snippet-metadata, epistemic.md#epi-rte-derive-summary]
              note: "Code clips the initial text, generates bookkeeping and copies fields into metadata."
          records: [memory.md#mem-obj-thread-summary, memory.md#mem-obj-meta-index, memory.md#mem-obj-snippet-metadata, epistemic.md#epi-rte-derive-summary]
          note: "The literal excerpt and catalog are derived from active material."
        - scope: "Fixed default description at explicit creation"
          assessment: known
          findings:
            - value: "authored"
              basis: wired
              records: [memory.md#mem-obj-thread-summary, runtime.md#rt-rte-maintain-threads]
              note: "Creation can use a fixed supplied default."
          records: [memory.md#mem-obj-thread-summary, runtime.md#rt-rte-maintain-threads]
          note: "Distinct from caller-supplied descriptions and compiled excerpts."
        - scope: "Upstream origin of otherwise unspecified submissions and descriptive provenance fields"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-snippet-content, memory.md#mem-obj-snippet-metadata, runtime.md#rt-rte-capture-snippet]
          note: "Arguments and attribution labels do not establish how the original reason, labels, tags or pointers were produced."
        - scope: "Pending upsert from host edit callback"
          assessment: known
          findings:
            - value: "trace-extracted"
              basis: wired
              records: [memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending]
              note: "Code retains accepted observations as entries and counts, not transcripts or edits."
          records: [memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending]
          note: "The path is a field from a runtime event."
        - scope: "Pending upsert from standalone track argument"
          assessment: known
          findings:
            - value: "other-compiled"
              basis: wired
              records: [memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending]
              note: "Code produces path/clock/count entries from direct arguments."
          records: [memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending]
          note: "Direct calls need not follow an edit."
        - scope: "Semantic vectors, item metadata, preview and freshness stamp"
          assessment: known
          findings:
            - value: "other-compiled"
              basis: wired
              records: [memory.md#mem-obj-semantic-vector, memory.md#mem-obj-semantic-locator, memory.md#mem-obj-semantic-preview, memory.md#mem-obj-last-updated, runtime.md#rt-rte-index-refresh]
              note: "Inference, positional projection, clipping and index-write stamps derive search state."
          records: [memory.md#mem-obj-semantic-vector, memory.md#mem-obj-semantic-locator, memory.md#mem-obj-semantic-preview, memory.md#mem-obj-last-updated, runtime.md#rt-rte-index-refresh]
          note: "The derivation is known independently of artifact resolution."
        - scope: "Exact artifact provenance of embeddings"
          assessment: uninspected
          findings: []
          records: [memory.md#mem-obj-semantic-vector, runtime.md#rt-cmp-all-minilm-l6v2, runtime.md#rt-rte-index-refresh]
          note: "The loader's model name lacks a revision or digest and exact deployed artifacts are not frozen."
        - scope: "Legacy material entering the active layout"
          assessment: known
          findings:
            - value: "imported"
              basis: wired
              records: [memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store]
              note: "Code copies preexisting legacy entries into the current store."
          records: [memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store, memory.md#mem-obj-meta-index]
          note: "The immediate migration does not establish initial authorship."
        - scope: "Fixed-default seed of the mutable home ignore file"
          assessment: known
          findings:
            - value: "authored"
              basis: wired
              records: [memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-install-integration]
              note: "Setup copies fixed, shipped patterns into the mutable home selector file; the seed is not derived from edit activity."
          records: [memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-install-integration]
          note: "This covers seeding a missing home ignore file, not the origin of existing overrides or subsequent edits."
        - scope: "Initial legacy contents and existing mutable ignore files"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store, memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-install-integration]
          note: "Original legacy authorship and actual origins of mutable overrides are unknown."
      records: [memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-linked-files, memory.md#mem-obj-related, runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-file-association, runtime.md#rt-rte-maintain-threads, epistemic.md#epi-rte-relate-threads, memory.md#mem-obj-meta-index, memory.md#mem-obj-snippet-metadata, epistemic.md#epi-rte-derive-summary, memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending, memory.md#mem-obj-semantic-vector, memory.md#mem-obj-semantic-locator, memory.md#mem-obj-semantic-preview, memory.md#mem-obj-last-updated, runtime.md#rt-rte-index-refresh, runtime.md#rt-cmp-all-minilm-l6v2, memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store, memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-install-integration]
      note: "The known input, derivation and import branches do not resolve original legacy content, arbitrary caller provenance or the resolved model artifact."
    behavioral_authority:
      assessment: partial
      units:
        - scope: "Decision text, summaries and provenance at requesting readers"
          assessment: known
          findings:
            - value: "knowledge"
              basis: wired
              records: [memory.md#mem-bap-decision-recall, memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-snippet-metadata, runtime.md#rt-rte-direct-recall, runtime.md#rt-rte-semantic-query]
              note: "Reasons, descriptions and provenance supply context or references, not standing directions."
          records: [memory.md#mem-bap-decision-recall, memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-snippet-metadata, runtime.md#rt-rte-direct-recall, runtime.md#rt-rte-semantic-query]
          note: "The recipient interprets the available fields."
        - scope: "Pending and thread discovery cues at caller interface"
          assessment: known
          findings:
            - value: "knowledge"
              basis: wired
              records: [memory.md#mem-obj-pending-file, memory.md#mem-bap-pending-triage, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-list-pending]
              note: "Names and candidate paths provide material for triage."
          records: [memory.md#mem-obj-pending-file, memory.md#mem-bap-pending-triage, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-list-pending]
          note: "The consumer can choose the next action; no automatic detail call or attachment follows."
        - scope: "Observed edit paths and accumulated pending state at the tracker"
          assessment: known
          findings:
            - value: "learning"
              basis: wired
              records: [memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending, runtime.md#rt-rte-session-context, memory.md#mem-bap-pending-triage]
              note: "The tracker folds experience into durable entries that change later candidate discovery, without showing improved decisions."
          records: [memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending, runtime.md#rt-rte-session-context, memory.md#mem-bap-pending-triage]
          note: "The update consumer and the later recipient of the cues have different roles."
        - scope: "Linked paths at lookup, project view and pending gates"
          assessment: known
          findings:
            - value: "routing"
              basis: wired
              records: [memory.md#mem-obj-linked-files, runtime.md#rt-rte-direct-recall, runtime.md#rt-rte-session-context]
              note: "Path membership/prefix selects threads."
            - value: "validation"
              basis: wired
              records: [memory.md#mem-obj-linked-files, runtime.md#rt-rte-track-pending]
              note: "Existing link membership is an eligibility check for pending admission."
            - value: "enforcement"
              basis: wired
              records: [memory.md#mem-obj-linked-files, runtime.md#rt-rte-track-pending, epistemic.md#epi-rte-list-pending]
              note: "Linked paths cause a skipped upsert or omission from requested list."
          records: [memory.md#mem-obj-linked-files, runtime.md#rt-rte-direct-recall, runtime.md#rt-rte-session-context, runtime.md#rt-rte-track-pending, epistemic.md#epi-rte-list-pending]
          note: "The operands select outputs and can bar pending admission."
        - scope: "IDs, tags, related IDs and semantic locators at operation selectors"
          assessment: known
          findings:
            - value: "routing"
              basis: wired
              records: [memory.md#mem-obj-meta-index, memory.md#mem-obj-snippet-metadata, memory.md#mem-obj-related, memory.md#mem-obj-semantic-locator, runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-direct-recall, runtime.md#rt-rte-semantic-query, epistemic.md#epi-rte-clean-delete-derivatives]
              note: "IDs choose append/create or accessible hits; tags subset show; related IDs address cleanup and semantic locators select current projections."
          records: [memory.md#mem-obj-meta-index, memory.md#mem-obj-snippet-metadata, memory.md#mem-obj-related, memory.md#mem-obj-semantic-locator, runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-direct-recall, runtime.md#rt-rte-semantic-query, epistemic.md#epi-rte-clean-delete-derivatives]
          note: "The recorded selectors apply to distinct operation scopes."
        - scope: "Metadata membership and existing snippet text at admission"
          assessment: known
          findings:
            - value: "validation"
              basis: wired
              records: [memory.md#mem-obj-meta-index, memory.md#mem-obj-snippet-content, runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-maintain-threads]
              note: "Creation checks ID membership and append checks recent text equality."
            - value: "enforcement"
              basis: wired
              records: [memory.md#mem-obj-meta-index, memory.md#mem-obj-snippet-content, runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-maintain-threads, runtime.md#rt-rte-semantic-query]
              note: "An existing ID bars explicit creation, a duplicate bars append, and absent metadata blocks a semantic hit."
          records: [memory.md#mem-obj-meta-index, memory.md#mem-obj-snippet-content, runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-maintain-threads, runtime.md#rt-rte-semantic-query]
          note: "These gates check stored shape or membership, not truth."
        - scope: "Mutable ignore rules at pending admission and delivery"
          assessment: known
          findings:
            - value: "validation"
              basis: wired
              records: [memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-track-pending]
              note: "Retained rules determine candidate eligibility."
            - value: "enforcement"
              basis: wired
              records: [memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-track-pending, epistemic.md#epi-rte-list-pending, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-prune-pending]
              note: "Matching rules skip admission or filter pending selection or retention."
          records: [memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-track-pending, epistemic.md#epi-rte-list-pending, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-prune-pending]
          note: "The checks do not govern direct attach or recall."
        - scope: "Pending last-modified fields at requested list"
          assessment: known
          findings:
            - value: "ranking"
              basis: wired
              records: [memory.md#mem-obj-pending-file, epistemic.md#epi-rte-list-pending]
              note: "List orders eligible pending candidates by last-modified."
          records: [memory.md#mem-obj-pending-file, epistemic.md#epi-rte-list-pending]
          note: "Applies to requested list, not startup's retained order."
        - scope: "Semantic vectors at semantic query"
          assessment: known
          findings:
            - value: "ranking"
              basis: wired
              records: [memory.md#mem-obj-semantic-vector, runtime.md#rt-rte-semantic-query]
              note: "Vector similarity and grouped scores govern returned priority."
          records: [memory.md#mem-obj-semantic-vector, runtime.md#rt-rte-semantic-query]
          note: "Ranking is separate from the current text returned."
        - scope: "Retained timestamps at the export timeline renderer"
          assessment: known
          findings:
            - value: "ranking"
              basis: wired
              records: [memory.md#mem-obj-snippet-metadata, memory.md#mem-rte-export-read]
              note: "The timeline formatter orders dated thread creation and snippet events by their stored times."
          records: [memory.md#mem-obj-snippet-metadata, memory.md#mem-rte-export-read]
          note: "Chronological ordering does not validate provenance or affect primary retrieval."
        - scope: "Retained snippets and tags at the analytics calculation"
          assessment: known
          findings:
            - value: "ranking"
              basis: wired
              records: [memory.md#mem-rte-analytics-read, memory.md#mem-obj-snippet-metadata]
              note: "Analytics uses retained snippet counts and tag occurrences to select the most-active thread and top tags for its diagnostic display."
          records: [memory.md#mem-rte-analytics-read, memory.md#mem-obj-snippet-metadata]
          note: "Ranking describes stored activity, not measured usage or a feedback-driven edit."
        - scope: "Index freshness stamp at query control"
          assessment: known
          findings:
            - value: "routing"
              basis: wired
              records: [memory.md#mem-obj-last-updated, epistemic.md#epi-rte-check-index-age, runtime.md#rt-rte-semantic-query]
              note: "Timestamp comparison can force a wrapper reload without vetoing stale hits."
          records: [memory.md#mem-obj-last-updated, epistemic.md#epi-rte-check-index-age, runtime.md#rt-rte-semantic-query]
          note: "The stamp is a coarse comparison, not item validation."
        - scope: "Legacy originals and backup beyond migration"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store]
          note: "No separate automatic read-back of the backup or force of unknown original fields is established."
      records: [memory.md#mem-bap-decision-recall, memory.md#mem-obj-snippet-content, memory.md#mem-obj-thread-summary, memory.md#mem-obj-snippet-metadata, runtime.md#rt-rte-direct-recall, runtime.md#rt-rte-semantic-query, memory.md#mem-obj-pending-file, memory.md#mem-bap-pending-triage, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-list-pending, runtime.md#rt-rte-track-pending, memory.md#mem-obj-linked-files, memory.md#mem-obj-meta-index, memory.md#mem-obj-related, memory.md#mem-obj-semantic-locator, runtime.md#rt-rte-capture-snippet, epistemic.md#epi-rte-clean-delete-derivatives, runtime.md#rt-rte-maintain-threads, memory.md#mem-obj-ignore-patterns, epistemic.md#epi-rte-prune-pending, memory.md#mem-obj-semantic-vector, memory.md#mem-obj-last-updated, epistemic.md#epi-rte-check-index-age, memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store, memory.md#mem-rte-export-read, memory.md#mem-rte-analytics-read]
      note: "Classifies force at actual store-side consumers and at the caller interface, not at an uninspected host context or unknown legacy/backup consumer."
    write_agency:
      assessment: partial
      units:
        - scope: "Explicit operator supply of reasons, summaries, path associations, relation endpoints or replacement fields"
          assessment: known
          findings:
            - value: "manual"
              basis: afforded
              records: [runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-file-association, runtime.md#rt-rte-maintain-threads, epistemic.md#epi-rte-relate-threads]
              note: "A person can supply the reason or association and choose replacement fields or IDs."
          records: [runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-file-association, runtime.md#rt-rte-maintain-threads, epistemic.md#epi-rte-relate-threads]
          note: "Human control is an available branch, not inferred for every call."
        - scope: "CLI thread delete and bulk clear confirmation"
          assessment: known
          findings:
            - value: "manual"
              basis: wired
              records: [epistemic.md#epi-rte-delete-primary, runtime.md#rt-rte-maintain-threads]
              note: "CLI allows the operator to approve or veto primary withdrawal; the yes option skips prompting."
          records: [epistemic.md#epi-rte-delete-primary, runtime.md#rt-rte-maintain-threads]
          note: "Explicit human gates on interactive paths; not the MCP server gate."
        - scope: "MCP and generic caller submissions or unprompted explicit mutations"
          assessment: not-determinable
          findings: []
          records: [runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-file-association, runtime.md#rt-rte-maintain-threads, epistemic.md#epi-rte-delete-primary]
          note: "The server receives arguments, not per-content human approval; software checks do not settle who supplied, selected or authorized the proposed content."
        - scope: "Pending tracking from edits or direct track calls"
          assessment: known
          findings:
            - value: "automatic"
              basis: wired
              records: [memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending]
              note: "Code accepts eligible paths and updates counts without case-by-case human admission."
          records: [memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending]
          note: "An edit or command is not per-entry approval."
        - scope: "Automatic summary, catalog and semantic derivatives"
          assessment: known
          findings:
            - value: "automatic"
              basis: wired
              records: [epistemic.md#epi-rte-derive-summary, memory.md#mem-obj-meta-index, runtime.md#rt-rte-index-refresh]
              note: "Code derives the excerpt, metadata projection and index items autonomously once triggered."
          records: [epistemic.md#epi-rte-derive-summary, memory.md#mem-obj-meta-index, runtime.md#rt-rte-index-refresh]
          note: "Reindex initiation does not approve each vector."
        - scope: "Pending removal on new link, expiry/prune; scoped audit and derivative cleanup"
          assessment: known
          findings:
            - value: "automatic"
              basis: wired
              records: [runtime.md#rt-rte-file-association, memory.md#mem-obj-pending-file, epistemic.md#epi-rte-prune-pending, epistemic.md#epi-rte-apply-dead-removals, epistemic.md#epi-rte-clean-delete-derivatives]
              note: "Code chooses affected derived entries under the cleanup predicates without per-entry approvals."
          records: [runtime.md#rt-rte-file-association, memory.md#mem-obj-pending-file, epistemic.md#epi-rte-prune-pending, epistemic.md#epi-rte-apply-dead-removals, epistemic.md#epi-rte-clean-delete-derivatives]
          note: "Separate from a person's trigger or approval to run a batch."
        - scope: "Explicit replacement of the whole pending set by list --clear-pending"
          assessment: not-determinable
          findings: []
          records: [epistemic.md#epi-rte-clear-pending]
          note: "The switch specifies an empty replacement, not a selection procedure. It could express an operator decision to clear the whole set, but the record does not identify who controls the generic invocation. No per-path prompt is needed for whole-set approval."
        - scope: "Legacy migration on applicable storage access"
          assessment: known
          findings:
            - value: "automatic"
              basis: wired
              records: [runtime.md#rt-rte-migrate-store, memory.md#mem-obj-thread-index-backup]
              note: "The storage condition starts migration; no entry-by-entry approval."
          records: [runtime.md#rt-rte-migrate-store, memory.md#mem-obj-thread-index-backup]
          note: "The loader, not a human, admits the copies."
        - scope: "Mutable ignore overrides edited by an operator"
          assessment: known
          findings:
            - value: "manual"
              basis: afforded
              records: [memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-install-integration]
              note: "An operator can edit retained patterns directly."
          records: [memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-install-integration]
          note: "Setup templates are excluded; the mutable-file editing path is available."
        - scope: "Original legacy admission and existing ignore-file authorship/control"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-thread-index-backup, runtime.md#rt-rte-migrate-store, memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-install-integration]
          note: "Migration automates current admission only; original decisions and actual existing file control are unrecorded."
      records: [runtime.md#rt-rte-capture-snippet, runtime.md#rt-rte-file-association, runtime.md#rt-rte-maintain-threads, epistemic.md#epi-rte-relate-threads, epistemic.md#epi-rte-delete-primary, memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending, epistemic.md#epi-rte-derive-summary, memory.md#mem-obj-meta-index, runtime.md#rt-rte-index-refresh, epistemic.md#epi-rte-prune-pending, epistemic.md#epi-rte-clear-pending, epistemic.md#epi-rte-apply-dead-removals, epistemic.md#epi-rte-clean-delete-derivatives, runtime.md#rt-rte-migrate-store, memory.md#mem-obj-thread-index-backup, memory.md#mem-obj-ignore-patterns, runtime.md#rt-rte-install-integration]
      note: "Known explicit operator decisions and software admission coexist. Control of whole-set reset and generic submissions, as well as original legacy and override admission, remains unresolved."
    curation_operations:
      assessment: known
      units:
        - scope: "Retained summary excerpt and index preview"
          assessment: known
          findings:
            - value: "consolidate"
              basis: wired
              records: [epistemic.md#epi-rte-derive-summary, memory.md#mem-obj-thread-summary, memory.md#mem-obj-semantic-preview, runtime.md#rt-rte-index-refresh]
              note: "Retains a shorter projection of the input, without warranting equivalence or establishing synthesis."
          records: [epistemic.md#epi-rte-derive-summary, memory.md#mem-obj-thread-summary, memory.md#mem-obj-semantic-preview, runtime.md#rt-rte-index-refresh]
          note: "Clipping compresses existing decision text; it can lose scope."
        - scope: "Recent snippet duplicate branch"
          assessment: known
          findings:
            - value: "dedup"
              basis: wired
              records: [runtime.md#rt-rte-capture-snippet, memory.md#mem-obj-snippet-content]
              note: "An existing match in the last ten suppresses admission of another copy."
          records: [runtime.md#rt-rte-capture-snippet, memory.md#mem-obj-snippet-content]
          note: "Equality is over normalized recent text, not semantic equivalence."
        - scope: "Summary/URL replacement and updates to retained thread associations"
          assessment: known
          findings:
            - value: "evolve"
              basis: wired
              records: [runtime.md#rt-rte-maintain-threads, runtime.md#rt-rte-file-association, epistemic.md#epi-rte-relate-threads, epistemic.md#epi-rte-apply-dead-removals, epistemic.md#epi-rte-clean-delete-derivatives]
              note: "Explicit edits and path-specific cleanup revise fields or associations on extant records."
          records: [runtime.md#rt-rte-maintain-threads, runtime.md#rt-rte-file-association, epistemic.md#epi-rte-relate-threads, epistemic.md#epi-rte-apply-dead-removals, epistemic.md#epi-rte-clean-delete-derivatives]
          note: "These operations change existing entries; they are not refutations of stored reasons."
        - scope: "Eligible repeat track of an existing pending path"
          assessment: known
          findings:
            - value: "evolve"
              basis: wired
              records: [runtime.md#rt-rte-track-pending, memory.md#mem-obj-pending-file, epistemic.md#epi-rte-list-pending]
              note: "Repeat tracking increments the count and updates last-modified. The count can appear in the CLI list, and list uses last-modified to order pending entries."
          records: [runtime.md#rt-rte-track-pending, memory.md#mem-obj-pending-file, epistemic.md#epi-rte-list-pending]
          note: "This revises an existing record, distinct from initial path acquisition, expiry and reset."
        - scope: "Pending age eligibility and cleanup"
          assessment: known
          findings:
            - value: "decay"
              basis: wired
              records: [memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending, epistemic.md#epi-rte-prune-pending]
              note: "Age since first seen limits eligibility and later rewrites can drop expired candidates."
          records: [memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending, epistemic.md#epi-rte-prune-pending, epistemic.md#epi-rte-clear-pending]
          note: "Read exclusion occurs even before physical cleanup."
      records: [epistemic.md#epi-rte-derive-summary, memory.md#mem-obj-thread-summary, memory.md#mem-obj-semantic-preview, runtime.md#rt-rte-index-refresh, runtime.md#rt-rte-capture-snippet, memory.md#mem-obj-snippet-content, runtime.md#rt-rte-maintain-threads, runtime.md#rt-rte-file-association, epistemic.md#epi-rte-relate-threads, epistemic.md#epi-rte-apply-dead-removals, epistemic.md#epi-rte-clean-delete-derivatives, memory.md#mem-obj-pending-file, runtime.md#rt-rte-track-pending, epistemic.md#epi-rte-prune-pending, epistemic.md#epi-rte-clear-pending, epistemic.md#epi-rte-list-pending]
      note: "These findings cover the recorded transformations in shipped maintenance and write routes, including revision of both thread records and existing pending entries. Acquisition, key collision, reindex by itself, diagnostic displays and physical deletion are not extra curation values."
    read_back_direction:
      assessment: known
      units:
        - scope: "Installed SessionStart callback to command stdout"
          assessment: known
          findings:
            - value: "push"
              basis: wired
              records: [runtime.md#rt-rte-session-context, memory.md#mem-obj-pending-file, memory.md#mem-obj-linked-files, memory.md#mem-bap-pending-triage]
              note: "At startup, code independently selects and prints thread IDs and limited pending paths, not reasons. Delivery beyond stdout is uninspected."
          records: [runtime.md#rt-rte-session-context, memory.md#mem-obj-pending-file, memory.md#mem-obj-linked-files, memory.md#mem-bap-pending-triage]
          note: "The callback supplies discovery cues independently of a request for prior material."
        - scope: "Direct context, show, explain, list, keyword and semantic requests"
          assessment: known
          findings:
            - value: "pull"
              basis: wired
              records: [runtime.md#rt-rte-session-context, runtime.md#rt-rte-direct-recall, epistemic.md#epi-rte-list-pending, runtime.md#rt-rte-semantic-query, memory.md#mem-bap-decision-recall]
              note: "The request can read current entries and reasons, including direct context projections; selector IDs are not independently pushed by these calls."
          records: [runtime.md#rt-rte-session-context, runtime.md#rt-rte-direct-recall, epistemic.md#epi-rte-list-pending, runtime.md#rt-rte-semantic-query, memory.md#mem-bap-decision-recall]
          note: "Selection and return fulfill the caller's request."
        - scope: "MCP export and analytics requests"
          assessment: known
          findings:
            - value: "pull"
              basis: wired
              records: [memory.md#mem-rte-export-read, memory.md#mem-rte-analytics-read]
              note: "Requested result is a history projection or store aggregate."
          records: [memory.md#mem-rte-export-read, memory.md#mem-rte-analytics-read]
          note: "These read retained threads; neither saves its result for a later consumer."
        - scope: "Requested review's intermediate lookup"
          assessment: known
          findings:
            - value: "pull"
              basis: wired
              records: [workflow.md#wf-rte-review-thread, runtime.md#rt-rte-direct-recall]
              note: "The assistant asks for one thread and receives the stored reason projection."
          records: [workflow.md#wf-rte-review-thread, runtime.md#rt-rte-direct-recall]
          note: "The wired part is MCP show; host report production is prescribed."
      records: [runtime.md#rt-rte-session-context, memory.md#mem-obj-pending-file, memory.md#mem-obj-linked-files, memory.md#mem-bap-pending-triage, runtime.md#rt-rte-direct-recall, epistemic.md#epi-rte-list-pending, runtime.md#rt-rte-semantic-query, memory.md#mem-bap-decision-recall, memory.md#mem-rte-export-read, memory.md#mem-rte-analytics-read, workflow.md#wf-rte-review-thread]
      note: "Within the shipped boundary the independent startup cue and explicit requests are separate. No downstream re-import, backup replay or host context injection is assumed."
    read_back_signal:
      assessment: known
      units:
        - scope: "Project-mode startup thread IDs and pending path cues"
          assessment: known
          findings:
            - value: "coarse"
              basis: wired
              records: [runtime.md#rt-rte-session-context, memory.md#mem-obj-linked-files, memory.md#mem-obj-pending-file, memory.md#mem-obj-ignore-patterns, memory.md#mem-bap-pending-triage]
              note: "SessionStart selects via project-path prefix, pending age and ignore rules, and caps printed pending basenames at three."
          records: [runtime.md#rt-rte-session-context, memory.md#mem-obj-linked-files, memory.md#mem-obj-pending-file, memory.md#mem-obj-ignore-patterns, memory.md#mem-bap-pending-triage]
          note: "The callback uses cwd/project prefix and eligibility rules, not a requested thread or a specific file-identity match."
        - scope: "Global startup view or fallback counts"
          assessment: known
          findings:
            - value: "coarse"
              basis: wired
              records: [runtime.md#rt-rte-session-context, memory.md#mem-obj-pending-file]
              note: "SessionStart can emit store-wide counts or a global view according to context and availability."
          records: [runtime.md#rt-rte-session-context, memory.md#mem-obj-pending-file]
          note: "No query or selected identity drives the global view."
        - scope: "Direct requests including semantic, review and export"
          assessment: inapplicable
          findings: []
          records: [runtime.md#rt-rte-session-context, runtime.md#rt-rte-direct-recall, runtime.md#rt-rte-semantic-query, workflow.md#wf-rte-review-thread, memory.md#mem-rte-export-read, memory.md#mem-rte-analytics-read, epistemic.md#epi-rte-list-pending]
          note: "These request/return operations have no independent push selector."
      records: [runtime.md#rt-rte-session-context, memory.md#mem-obj-linked-files, memory.md#mem-obj-pending-file, memory.md#mem-obj-ignore-patterns, memory.md#mem-bap-pending-triage, runtime.md#rt-rte-direct-recall, runtime.md#rt-rte-semantic-query, workflow.md#wf-rte-review-thread, memory.md#mem-rte-export-read, memory.md#mem-rte-analytics-read, epistemic.md#epi-rte-list-pending]
      note: "Only startup selects retained parts without a request for them; requested ID, lexical and vector selectors do not label push."
    trace_learning:
      assessment: partial
      units:
        - scope: "Edit callback to pending entries to later context/list triage"
          assessment: known
          findings:
            - value: "yes"
              basis: wired
              records: [runtime.md#rt-rte-track-pending, memory.md#mem-obj-pending-file, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-list-pending, memory.md#mem-bap-pending-triage]
              note: "Eligible edit events become retained path entries, counts and times used by later views and possible attachment decisions. No claim of better decisions or model change."
          records: [runtime.md#rt-rte-track-pending, memory.md#mem-obj-pending-file, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-list-pending, memory.md#mem-bap-pending-triage]
          note: "The edit path is recorded experience, the rule admits it automatically, and the durable result shapes later discovery."
        - scope: "Threadlinking-owned conversation checkpoint and compaction route"
          assessment: known
          findings:
            - value: "no"
              basis: wired
              records: [memory.md#mem-abs-window-compaction]
              note: "The searched dispatch and instructions do not implement a transcript-to-continuation write."
          records: [memory.md#mem-abs-window-compaction]
          note: "The accepted absence covers shipped conversation compaction, not the enclosing host."
        - scope: "Caller-origin reason acquisition and its summary and search derivatives"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-snippet-content, runtime.md#rt-rte-capture-snippet, epistemic.md#epi-rte-derive-summary, runtime.md#rt-rte-index-refresh, memory.md#mem-obj-semantic-vector, runtime.md#rt-cmp-all-minilm-l6v2]
          note: "Stored reasons reach later recall and select later search hits, but the original input to generic capture is unresolved. The records do not establish an automatic trace-to-reason admission path or trace provenance for those index inputs. Inference is not a weight update."
      records: [runtime.md#rt-rte-track-pending, memory.md#mem-obj-pending-file, runtime.md#rt-rte-session-context, epistemic.md#epi-rte-list-pending, memory.md#mem-bap-pending-triage, memory.md#mem-abs-window-compaction, memory.md#mem-obj-snippet-content, runtime.md#rt-rte-capture-snippet, epistemic.md#epi-rte-derive-summary, runtime.md#rt-rte-index-refresh, memory.md#mem-obj-semantic-vector, runtime.md#rt-cmp-all-minilm-l6v2]
      note: "The edit-hook update qualifies at the pending-cue boundary. Reason capture and search derivatives do not establish an additional trace-fed update of known provenance."
    trace_source:
      assessment: partial
      units:
        - scope: "Original input of edit-hook pending update"
          assessment: known
          findings:
            - value: "event-streams"
              basis: wired
              records: [runtime.md#rt-rte-track-pending, memory.md#mem-obj-pending-file, runtime.md#rt-rte-session-context]
              note: "Edit/Write callback contributes a path; it does not contribute the tool result, edit diff or conversation."
          records: [runtime.md#rt-rte-track-pending, memory.md#mem-obj-pending-file, runtime.md#rt-rte-session-context]
          note: "The callback is a discrete runtime event rather than a saved transcript or multi-step outcome sequence."
        - scope: "Standalone track and conversation compaction"
          assessment: inapplicable
          findings: []
          records: [runtime.md#rt-rte-track-pending, memory.md#mem-obj-pending-file, memory.md#mem-abs-window-compaction]
          note: "Standalone path bookkeeping does not require an event; no in-boundary conversation compaction route supplies a source."
        - scope: "Reason inputs upstream of capture, summary and index refresh"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-snippet-content, runtime.md#rt-rte-capture-snippet, epistemic.md#epi-rte-derive-summary, runtime.md#rt-rte-index-refresh, memory.md#mem-obj-semantic-vector]
          note: "The caller or selected file can supply text, but the records do not fix trace origin or establish another qualifying automatic write."
      records: [runtime.md#rt-rte-track-pending, memory.md#mem-obj-pending-file, runtime.md#rt-rte-session-context, memory.md#mem-abs-window-compaction, memory.md#mem-obj-snippet-content, runtime.md#rt-rte-capture-snippet, epistemic.md#epi-rte-derive-summary, runtime.md#rt-rte-index-refresh, memory.md#mem-obj-semantic-vector]
      note: "The hook has an identified original event source; unresolved provenance in reason capture and derivatives prevents a complete inventory."
---

# Threadlinking memory profile

## Comparison rationale

- **Startup pushes cues; callers pull reasons.** The session callback selects a project-prefix or global view without receiving a target ID ([RT-RTE-session-context](runtime.md#rt-rte-session-context)). It can print IDs, but those are output, not proof of identity-based selection. Requested direct recall, pending list and semantic query take different selectors; none is a second push ([RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall), [EPI-RTE-list-pending](epistemic.md#epi-rte-list-pending), [RT-RTE-semantic-query](runtime.md#rt-rte-semantic-query)). The shipped hook path ends at stdout. The review instructions prescribe a host response built from a requested MCP projection that omits the dates needed for the prescribed chronology ([WF-RTE-review-thread](workflow.md#wf-rte-review-thread)).
- **Edit events shape discovery, not decision text.** Tracking automatically updates pending entries that later support triage ([RT-RTE-track-pending](runtime.md#rt-rte-track-pending), [MEM-OBJ-pending-file](memory.md#mem-obj-pending-file), [MEM-BAP-pending-triage](memory.md#mem-bap-pending-triage)). That narrow chain supports trace learning from event streams. It does not show that the system derives reasons from edits or improves later work. Direct tracking has no necessary event input. Audit apply tests present filesystem availability rather than consuming recorded experience ([EPI-RTE-apply-dead-removals](epistemic.md#epi-rte-apply-dead-removals)). The local compaction absence neither cancels the positive nor resolves unknown input provenance ([MEM-ABS-window-compaction](memory.md#mem-abs-window-compaction)).
- **The representation that ranks is not the reason that readers receive.** A stored vector contributes to ranking, a locator addresses current data, and the stored preview is not the displayed snippet ([MEM-OBJ-semantic-vector](memory.md#mem-obj-semantic-vector), [MEM-OBJ-semantic-locator](memory.md#mem-obj-semantic-locator), [MEM-OBJ-semantic-preview](memory.md#mem-obj-semantic-preview)). Refresh does not update the model weights ([RT-RTE-index-refresh](runtime.md#rt-rte-index-refresh), [RT-CMP-all-minilm-l6v2](runtime.md#rt-cmp-all-minilm-l6v2)). The weights are an inference dependency, not accumulated Threadlinking memory. Unpinned artifact resolution limits embedding provenance, not the wired similarity finding. A literal summary excerpt can lose a qualification; that does not make it synthesis ([EPI-RTE-derive-summary](epistemic.md#epi-rte-derive-summary)).
- **Supersessions change citation targets, not the sets of supported values.** Use the memory declarations for snippet content and metadata, summaries, file links, related IDs, catalog metadata and pending entries instead of the seven duplicate epistemic object declarations. Export, analytics and the prescribed review likewise use their canonical declarations ([MEM-RTE-export-read](memory.md#mem-rte-export-read), [MEM-RTE-analytics-read](memory.md#mem-rte-analytics-read), [WF-RTE-review-thread](workflow.md#wf-rte-review-thread)). The superseded declarations add no instances of pull. The composite semantic item was not superseded; its independently declared parts keep their separate roles.
- **Limits.** Migration establishes import, not the legacy store's initial content control or complete provenance ([RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store)). Generic caller identity does not distinguish automatic from human content admission. No installed host trace establishes model-window delivery, later reliance or benefit. No frozen-source files were read for this profile; it uses the accepted records only.
