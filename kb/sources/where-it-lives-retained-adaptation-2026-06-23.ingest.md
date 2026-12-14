---
description: "Updated self-authored ASISAS position paper adding 141-system corpus evidence to the four-field retained-artifact vocabulary."
source: https://conf.researchr.org/track/ecsa-2026/asisas-2026
captured: "2026-06-23"
capture: local-file
doi: 10.1007/978-3-032-39143-8_24
genre: scientific-paper
snapshot_sha256: 70005a9b761dbf7fb4df70464707fe04bfa5e2a87e30aff4415eb12989005e68
original_title: 'Where It Lives Is Not What It Is: An Architectural Vocabulary for Retained Adaptation in Agentic Systems'
ingested: "2026-06-23"
type: types/ingest-report.md
tags: [learning-theory, artifact-analysis, agent-memory]
domains: [artifact-analysis, agent-memory, software-architecture]
---

# Ingest: Where It Lives Is Not What It Is (June 2026 version)

## Classification

An ASISAS 2026 position paper with citations, a worked architectural record, and a new corpus-analysis section. It is still mostly a conceptual architecture argument, but the June 23 version adds descriptive evidence from 141 code-grounded agent-memory reviews.
Published version: Zbigniew Łukasiak, ["Where It Lives Is Not What It Is: An Architectural Vocabulary for Retained Adaptation in Agentic Systems"](https://doi.org/10.1007/978-3-032-39143-8_24), in *Software Architecture. ECSA 2026 Tracks and Workshops*, Lecture Notes in Computer Science, Springer, 2026, pp. 286–295. This ingest analyses the June 23 manuscript, not the published text; differences between the two are unchecked.
Author: This is the KB owner's own paper. For Commonplace, its authority is lineage and external framing, not independent corroboration. The corpus section is grounded in this KB's review matrix and therefore inherits the matrix's strengths and biases.

## Summary

The paper argues that retained behavior-shaping artifacts in agentic systems should be classified by storage substrate, representational form, lineage, and behavioral authority, at the level of operative parts and consumption paths rather than stored objects. The June 23 revision keeps the same vocabulary but adds Section 8, applying the record to a 141-system agent-memory/context-engineering corpus reviewed from source code. Its strongest new point is empirical-descriptive: even among the 98 systems that store retained state in files or repositories, other fields still separate behavior sharply -- 53 include enforcement, 37 include distributed-parametric parts, 39 are pull-only, and 70 have trace-extracted lineage. The paper therefore upgrades the old storage-first critique from a pure construction argument to a corpus-backed claim that substrate alone cannot predict form, authority, activation, or lineage.

## Quotes

No source quotes have been retained yet.

## Connections Found

Connection discovery found that the source is still mostly **paper-from-KB**, not **KB-from-paper**. The vocabulary is distilled from [axes of artifact analysis](../theory/axes-of-artifact-analysis.md), the definition cluster, and [the efficiency/security/sovereignty risk triad](../theory/the-four-field-record-exposes-an-efficiency-security-and-sovereignty.md). The new Section 8 is distilled from the then-current memory survey: [the comparative review](../agent-memory-systems/agentic-memory-systems-comparative-review.md), [systems table](../agent-memory-systems/systems-table.md), `systems.csv`, and the [review type spec](../agent-memory-systems/types/agent-memory-system-review.md).

The May 2026 ingest of the pre-corpus draft (since removed; this report is the sole tracked ingest of the paper) had one main follow-up, and it has already been promoted: the sovereignty refinement now exists as [the risk-triad note](../theory/the-four-field-record-exposes-an-efficiency-security-and-sovereignty.md). The live connection is no longer "write the sovereignty note"; it is "make the living matrix synthesis carry the within-substrate evidence that the paper now exposes." Reverse note-to-paper links should still wait until the paper is accepted or otherwise externally citable; a self-authored draft should not be cited through an independent `evidenced-by` edge from notes it came from.

**Post-submission deltas (September 2026).** Three developments postdate the submitted paper; cite it for the four-field vocabulary and the corpus argument, not for these. First, the category the paper calls "prose" has been renamed **natural-language**, because the form's boundary is interpretive rather than editorial — fragments, facts, and structured records qualify without being expository prose. Second, the three representational forms are no longer stipulated as a list but derived from two axes — whether a defined consumer assigns the consequences, and whether a localized unit carries the content — with the fourth cell (assigned consequences, non-localized) unoccupied rather than impossible, and the read/test/probe inspection rule falling out of the axes. Both are registered in [the representational-form definition](../theory/definitions/representational-form.md), which the paper's terminology now lags. Third, the position is now introduced as a small informal ontology that classifies retained artifacts by their role in a pattern of use — a relational property of the artifact-in-use, not an intrinsic property of the stored object — with prior storage-first practice characterized as a pragmatic default inherited from the software component list (component names became concept names). Unlike the first two, this framing has no durable home yet: it lives only in the ASISAS talk preparation in the workshop layer, and if it survives the talk it is a candidate note (relational classification by consumption path).

## Extractable Value

1. **Within-substrate evidence for the non-storage taxonomy** -- The new corpus section shows that even when storage is held mostly fixed to files/repositories, enforcement, distributed-parametric parts, activation direction, and trace lineage still vary. This is the cleanest new value relative to the old ingest because it gives the storage-first critique a concrete matrix-backed example. [quick-win]
2. **System-level counts expose the operative-part boundary** -- The paper notes that natural-language and symbolic parts appear in all 141 systems, so representational form discriminates below the system, at the artifact or consumption-path level. This directly supports the review contract's requirement to classify central retained artifacts rather than whole products. [quick-win]
3. **Frozen publication corpus versus living survey distinction** -- Use the paper for its frozen ASISAS population. The [legacy survey](../agent-memory-systems/README.md) is now frozen too; it is not the source of current counts. The [current memory comparison](../agentic-systems/comparisons/memory/README.md) uses a different population of retained analyses. [just-a-reference]
4. **Old sovereignty follow-up is closed** -- The removed May 2026 ingest's recommended action was to mine the sovereignty axis back into notes. That has happened in [the risk-triad note](../theory/the-four-field-record-exposes-an-efficiency-security-and-sovereignty.md), so any current action should not repeat it. [quick-win]
5. **Validation agenda is sharper but still future work** -- The revision names the missing validation more concretely: per-artifact rather than system-level statistics, a representative sampling frame, reviewer-consistency checks, and design-review or incident-analysis trials. This is useful if the KB later turns the vocabulary into an evaluated method. [deep-dive]
6. **External-facing citation package remains useful but circular** -- The paper packages the vocabulary for software-architecture readers and supplies citations for architecture, prompt-injection, digital sovereignty, and agent-memory surveys. It is useful as presentation and source-lineage material, but not as independent evidence for the KB's own notes. [just-a-reference]

## Limitations (our opinion)

This is a self-authored position paper, so it should not be treated as outside corroboration of Commonplace's artifact-analysis vocabulary. The honest relationship is lineage and publication framing: the paper distills notes and review data into an external argument, then some refinements flow back into notes.

The new corpus section is useful but not a controlled validation. The corpus is opportunistically assembled and seeded by a file/wiki-heavy Karpathy thread, so the 98-of-141 file/repo count describes this collection rather than the whole field. The counts are system-level presence fields, while the vocabulary's real unit is the operative part. The classifications were produced under one saved review contract rather than independent multi-annotator coding. Those limits do not undermine the storage-first critique, but they do constrain how strongly to state any empirical claim.

## Recommended Next Action

If a current comparison tests whether storage predicts enforcement, form, read-back, or lineage, recompute the breakdown for its own population. The paper’s breakdown belongs to its 98 file/repo systems: 53 enforce, 37 include distributed-parametric parts, 39 are pull-only, and 70 have trace-extracted lineage. Do not copy those counts into the current matrix or revise the [frozen comparison](../agent-memory-systems/agentic-memory-systems-comparative-review.md) as if it were still growing.
