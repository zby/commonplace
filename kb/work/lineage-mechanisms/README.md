# Lineage mechanisms workshop

## Purpose

Design the general lineage mechanism for Commonplace's growing set of derived materials: source ingests, connect reports, critique reports, review outputs, generated indexes, compiled views, skills, cue surfaces, source-to-source comparisons, agent-memory-system reviews over external repositories, adapted-from artifacts, merge-back edits, and future automatic derivations.

The critical requirement is automation. Commonplace should become more bitter-lesson-compatible by letting agents generate, check, refresh, route, and merge more derived material automatically. The lineage mechanism is the substrate that makes that safe: it records what a retained artifact depends on, what role it plays, when it is stale, whether it can be regenerated, whether it belongs in git, and why source material remains necessary even when a derivative is more useful for a specific consumer.

## Scope After Cleanup

This workshop now owns the **general derived-artifact lineage model**, not the current review-system migration.

In scope:

- a shared vocabulary for derivation events, inputs, producer/model provenance, freshness, merge-back, retirement, and promotion;
- storage-weight rules for lineage state: frontmatter/prose, commit history or a shared event surface, edge files, generated indexes, or database;
- git-retention rules for sources, report contracts, cheap generated reports, durable analyses, deterministic views, high-churn state, and merge-back provenance;
- model-provenance policy for one-shot derivatives, generated reports, reviews, durable source analyses, and canonical notes revised through many events;
- adapted-from source shaping and source-preservation rules;
- source/linking policy follow-up for contrast, parallel-mechanism, inverse-lineage, and source-to-source comparison cases.

Out of scope:

- current review Git decoupling, DB snapshots, selector-vs-runner boundary, current-state acceptance, and `model_partition` decision — accepted in [ADR 032](../../reference/adr/superseded/032-review-freshness-uses-db-snapshots-not-git.md), refined through [ADR 035](../../reference/adr/superseded/035-review-jobs-finalize-all-or-nothing-with-derived-artifacts.md), and described in the [review system](../../reference/README-REVIEW-SYSTEM.md);
- review store source-of-truth alternatives, append-only review logs, and pure file review stores — owned by [src-architecture-alternatives](../src-architecture-alternatives/README.md);
- local connect-report cleanup queues — owned by [connect-maintenance-observations](../connect-maintenance-observations/README.md);
- generic code architecture cleanup outside lineage.

## Current Position

The review system supplied the first concrete witness, but the review details should no longer dominate this workshop. The reusable lesson is narrower:

> Static dependency edges can stay as links or frontmatter. Dynamic, churning edge-state with no natural owner file needs relational structure; a real database is earned when keyed lookup, churn, and consistency outgrow a filesystem-backed relation.

The extracted note [many-to-many-edge-state-is-where-files-yield-to-a-database](../../theory/many-to-many-edge-state-is-where-files-yield-to-a-database.md) is the storage predicate for future investigations. Review remains the current example of the heavy tier, but the general mechanism should not copy review tables or review execution concepts into every derivative class.

The likely architecture is **one lineage vocabulary, multiple storage weights**:

| weight | carrier | use when |
|---|---|---|
| In-artifact | frontmatter pointers and prose | lineage is low-churn and read on demand |
| Shared event surface | commit message convention, JSONL, or small ledger | events must be auditable independently of one artifact file but do not need a swept selector |
| Operational edge store | edge-file tree, generated index, or SQLite | automation repeatedly queries mutable current state over many-to-many edges |

Files remain the primary API for authored and readable artifacts. The lineage layer should be a freshness and provenance substrate, not a batch processor: it records accepted dependency baselines, resolves current versions, and emits refresh targets. Review sweeps, connect jobs, source processors, and agents decide how to perform refreshes.

The current implementation posture is deliberately lighter than the earlier generic-DB sketch. Review keeps its purpose-built SQLite store because it has already earned the operational tier. No second lineage mesh currently justifies generic tables, so non-review lineage stays in artifact-local metadata, source pins, report contracts, and commit history until a concrete selector or audit query demands more. [general-lineage-refresh-state-design.md](./general-lineage-refresh-state-design.md) is therefore a deferred escalation design, not an implementation plan.

Recent review work both widened and narrowed the generalization boundary. The relation now stores a persisted `result_kind`: closed-ended gates complete with a verdict, while the open-ended critique assay completes with a decisionless report. Both use the same snapshot-backed acceptance and staleness machinery, so the heavy tier is now a **note × criterion × model-partition** relation rather than a verdict-only gate store. Schema v6 names that axis directly (`criterion_path`, `criterion_id`, `current_criterion_acceptances`, `criterion-changed`, criterion-packed jobs); gate terminology remains only for the closed-ended catalog and gate-named entry points. Type and collection dependencies still fit the two-input relation by placing the type spec or `COLLECTION.md` on the criterion side. The default for another independently judgeable dependency is another factored `(note, dependency)` pair, not a generic N-input lineage target. The rename is intentionally current-schema-only: v5 stores are recreated rather than migrated because acceptance is operational current state, while the earlier v4→v5 exception existed to preserve otherwise-lost paid review evidence.

The 2026-08 product-direction session (Commonplace as an llm-wiki for software documentation and scientific article outlines) added two external-referent grounding cases: documentation depending on code regions, and claims/outlines depending on captured literature. Both land on matrix decisions 1–3 rather than opening a new track. The docs-on-code case initially looked like the strongest candidate for the "second churning mesh" that the deferred escalations wait on. [A seven-artifact disposition sweep](../../theory/evidence/seven-documentation-cases-left-routing-and-synthesis.md) then disconfirmed that candidate in Commonplace: direct source access removed exact-fact prose, leaving routing and synthesis without a repeated doc×code staleness selector. The carrier case remains, but watched-edge storage now waits for a consuming project that actually retains positive-value exact documentation and repeatedly selects it for refresh. See [external-referent-grounding-cases.md](./external-referent-grounding-cases.md), which records the result and drafts a mutability-based carrier rule for immutable/external sources.

The full-improvement-pass closure experiment supplied a concrete weight-2 witness: its carry judgments and comparisons were non-regenerable process history, distinct from acceptance's current state. The experiment did not exercise a real carry or earn a general event ledger, so its temporary JSONL surface was retired when the durable [full-improvement-pass closure](../../reference/full-improvement-pass-closure.md) behavior was extracted. The narrower conclusion survives: current state belongs in acceptance; process history that must outlive pruning requires an append-only or committed event surface only when a real consumer justifies retaining it.

## Open Work

Close this workshop by extracting durable artifacts for these decisions:

- finish the two drafted verification-locus seedlings and write the still-missing type-spec/skill contract-migration proposal described in [verification-locus-and-provenance-theory.md](./verification-locus-and-provenance-theory.md) — the theoretical basis for assigning every derivation edge an invalidation rung (watched / recorded / untracked);
- a general lineage model for derived artifacts that distinguishes source material, generated reports, durable analysis, compiled views, canonical artifacts, merge-back events, and promoted library artifacts;
- an explicit storage-weight rule based on the many-to-many/churning-edge predicate;
- a retention policy for which automatic derivations are committed, gitignored, stored in a state store, summarized into durable artifacts, or discarded after merge-back;
- a model-provenance rule for derivative artifacts and derivation events, without turning canonical notes into "last edited by model" records;
- a merge-back lineage model for note edits driven by connect reports, reviews, critique reports, source ingests, or adapted-from source shaping;
- a source-preservation rule for snapshots, external git-backed sources, reviewed revisions, citations, and cases where the derivative cannot replace the source;
- work the external-referent grounding cases (docs-on-code, outlines-on-literature) through matrix decisions 1–3 and extract the carrier/direction contract; keep the external-referent review-pair proposal deferred until a real consumer demonstrates a watched-edge requirement — see [external-referent-grounding-cases.md](./external-referent-grounding-cases.md);
- an adapted-from rule for one-off prompts, source packets, and workshop artifacts that may later be reused, promoted, or extracted into skills;
- updates or proposals for `kb/sources/COLLECTION.md`, `kb/reference/link-vocabulary.md`, or report-type contracts if the transferred cases require new link labels or promotion expectations.

## Transferred Case Backlog

These cases came from `kb/work/connect-maintenance-observations/`. They are test cases for the mechanism, not the goal of the workshop.

| case | mechanism question |
|---|---|
| Claude dynamic-workflows docs vs practitioner article | Durable source-to-source `compares-with` vs synthesis-owned comparison. |
| How to build your own agent harness | Whether source-to-note contrast or parallel-mechanism labels belong in source collection policy. |
| The log is the agent | Near-duplicate ingest cross-reference and sovereignty/lock-in synthesis trigger. |
| Text optimization | How to record external-cognition lineage and future Meta-Harness cross-references. |
| Where it lives | How to represent an external paper downstream of internal vocabulary without lying about provenance. |

## Working Files

- [current-contradictions.md](./current-contradictions.md) - ledger of live conflicts among source-side lineage rules, article-side metadata, immutable snapshots, relation direction, and generic write mechanics.
- [lineage-profile-matrix.md](./lineage-profile-matrix.md) - decision surface separating semantic dependency, carrier, invalidation rung, retention, producer provenance, and refresh behavior across current artifact classes.
- [normalized-directional-lineage-relations.md](./normalized-directional-lineage-relations.md) - exhaustive normalization of every shared and collection-local lineage declaration as `(derivative, relation, source)`, independent of authored link direction or carrier.
- [verification-locus-and-provenance-theory.md](./verification-locus-and-provenance-theory.md) - theoretical spine: state vs history verification, the two reification bridges, dual invalidation semantics, the graduated invalidation ladder, and the external literature anchors (build systems, PROV, in-toto, credence goods).
- [current-practices-and-theory.md](./current-practices-and-theory.md) - descriptive inventory of current lineage mechanisms, theory, and unresolved tensions.
- [automatic-derivation-rules.md](./automatic-derivation-rules.md) - draft policy for git retention, merge-back lineage, derivative refresh, and automation boundaries.
- [storage-weight-across-cases.md](./storage-weight-across-cases.md) - comparison of derivation cases against the many-to-many/churning-edge storage predicate.
- [model-provenance.md](./model-provenance.md) - model metadata rule for derivation events, one-shot derivatives, reviews, canonical note merge-back, and deterministic generated views.
- [external-referent-grounding-cases.md](./external-referent-grounding-cases.md) - forcing witnesses from the llm-wiki product direction: docs-on-code and outlines-on-literature mapped onto matrix decisions 1–3, with a draft mutability-based carrier rule for immutable/external sources.
- [eigenius-contact-points.md](./eigenius-contact-points.md) - external whole-system witness: Eigenius mapped onto verification-locus theory with code-grounded qualifications on factivity, gate coverage, invalidation, event provenance, and host-agent enforcement.
- [scienceflow-contact-points.md](./scienceflow-contact-points.md) - contrasting external whole-system witness: recoverable work state, non-rewindable evidence and resource history, source-preserving context folding, and consumer-relative lineage closure.
- [general-lineage-refresh-state-design.md](./general-lineage-refresh-state-design.md) - deferred weight-3 design for a generic SQLite-backed freshness store, to revisit only when a second churning lineage mesh earns it.

Moved out of this workshop:

- [review-lineage-storage-case.md](../src-architecture-alternatives/review-lineage-storage-case.md) and [pure-file-review-store-design.md](../src-architecture-alternatives/pure-file-review-store-design.md) - now belong to the review-store architecture alternatives workshop.
