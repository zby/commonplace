---
description: Structural validation catches form errors; semantic review catches content errors like incomplete enumerations, grounding drift, boundary-case gaps, and internal contradictions
type: types/note.md
tags: [kb-maintenance, observability, review-system, document-system, llm-reliability, learning-theory, evaluation]
---

# Semantic review catches content errors that structural validation cannot

The validate skill checks structural properties: valid frontmatter, link health, required sections, description quality. These are the deterministic base checks in the [text testing pyramid](./automated-tests-for-text.md) — cheap and reliable. But they miss an entire class of errors: content that is structurally perfect but semantically wrong.

## The motivating case

The synthesis note on learning operations claimed "three learning operations (constraining, distillation, discovery)" as the complete set. It had valid frontmatter, healthy links, proper sections, a discriminating description. It passed every structural check. But the enumeration was incomplete — it omitted accumulation (simply adding knowledge to the store), the most basic learning operation, which doesn't fit any of the three named operations. The note's own grounding definition (Simon's "any capacity change is learning") implied a fourth operation that the enumeration silently excluded.

This isn't a structural error. It's a content error — a claimed enumeration that doesn't cover the space defined by its own premises.

## Four semantic checks structural validation cannot perform

**Enumeration completeness** — when a note claims an exhaustive set ("three operations," "two mechanisms," "the complete set"), test whether the enumeration covers the space implied by the grounding definition. Method: identify the definition the enumeration claims to derive from, generate boundary cases from that definition, check whether each maps to one of the enumerated items. If a boundary case falls outside all items, the enumeration has a gap.

**Grounding alignment** — does the note's conclusion actually follow from the evidence and definitions it cites? A note might cite Simon's definition of learning but draw conclusions that don't follow from it, or cite a source and mischaracterise its claims. Method: load the cited sources, extract the claims attributed to them, check whether the attribution is accurate and the inference valid.

**Boundary-case coverage** — does the framework handle the simplest and most extreme cases? The "three operations" framework failed the simplest case: an agent recording a user preference. That's learning (by Simon's definition), but it's not constraining, distillation, or discovery. Method: generate the simplest possible instance of the concept the note discusses, and the most extreme one, then check whether the framework accounts for both.

**Internal consistency** — does the note contradict itself? A note might claim X in one section and not-X in another, or define a term one way and use it differently. Method: extract the key claims from each section, check for pairwise contradiction. This is distinct from cross-note consistency (which checks against the broader KB) — it's within a single note.

## Where these sit in the text testing pyramid

These are Level B checks — they require LLM judgment but can be structured with rubrics. They're more expensive than structural validation (Level A) but cheaper than full cross-corpus consistency checking (Level C). They operate on a single note plus its cited sources, not the entire KB.

The [error correction framework](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md) applies: each semantic check is a weak oracle with TPR > FPR — it catches real problems more often than it false-alarms. The four checks are decorrelated (they probe different failure modes), so combining them amplifies signal. A note that passes all four has been tested on four independent axes.

## The review system as the implementation target

Structural validation belongs in `/validate` — it's schema checking. Semantic review belongs in a separate review system — it's adversarial reading. The separation matters because:

- **Different cost model** — structural checks are cheap and should run on every save; semantic review is expensive and should run before commit or on demand
- **Different failure semantics** — structural failures are always real (a broken link is broken); semantic findings are probabilistic (an LLM might flag a valid enumeration as incomplete)
- **Different scope** — validation checks form; review checks content

The current implementation target is the experimental review system documented in [`kb/reference/README-REVIEW-SYSTEM.md`](../reference/README-REVIEW-SYSTEM.md). It routes explicit review work through gate sweeps over bundles and keeps one result file per note and criterion, which records the hashes of both texts and stays fresh while they match ([ADR 127](../reference/adr/127-review-runs-as-workflows-over-result-files.md)). Until November 2026 it kept this state in SQLite instead, a scoped exception to the repo's file-first design explained in [010-review state should move to sqlite once reviews leave git and accumulate operational metadata](../reference/adr/superseded/010-review-state-should-move-to-sqlite-once-reviews-leave-git-and.md).

The review system should load the note, identify its key claims, run the relevant semantic checks, and report findings with advisory semantics rather than blocking note creation. For now it is experimental and opt-in, not an always-on part of the default write path.

---

Relevant Notes:

- [automated-tests-for-text](./automated-tests-for-text.md) — grounds: the three-level testing pyramid (deterministic / LLM rubric / corpus) that these semantic checks map to as the LLM-rubric layer
- [error-correction-works-above-chance-oracles-with-decorrelated-checks](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md) — grounds: the four semantic checks are decorrelated weak oracles; combining them amplifies discriminative power
- [quality-signals-for-kb-evaluation](./quality-signals-for-kb-evaluation.md) — extends: semantic review is the single-note complement to the corpus-level signals catalogued there
- [Document types state value invariants for procedure parameters](./document-types-state-value-invariants-for-procedure-parameters.md) — contrasts: a type contract checks conformance to the type, by schema and by natural-language clause, while semantic review tests the claims inside a conforming document
- [raw accumulation does not create usable memory](./raw-accumulation-does-not-create-usable-memory.md) — extends: applies the quality question at ingress, where admitting structurally valid material can still leave memory unusable
