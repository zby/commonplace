---
description: Definition - lineage records the source dependencies needed to invalidate, regenerate, retire, or review retained behavior-shaping artifacts
type: types/definition.md
tags: [learning-theory, artifact-analysis]
---

# Lineage

Lineage records the review-relevant source dependencies and derivation status of a [retained artifact](./retained-artifact.md). It answers whether an artifact is source material, canonical source, derived view, generated index, compiled artifact, assembled package, learned update, or archival evidence, and what must be invalidated, regenerated, or retired when a source changes.

## Scope

Use the term lineage when retained behavior can drift from its sources. Stale derivatives matter especially when their [behavioral authority](./behavioral-authority.md) lets them direct later actions. Generated directory indexes, prompt summaries, skill bundles, compiled validators, route entries, retrieval indexes, and learned updates all have lineage concerns because their behavioral effect can survive after the apparent source has changed.

Lineage is deliberately narrower than full provenance. It records the dependency information needed for review, invalidation, regeneration, retirement, and rollback. [PROV-Overview](https://www.w3.org/TR/prov-overview/) is the external standard reference for the larger provenance surface this definition trims down from: attribution, access, retrieval, provenance-of-provenance, reproducibility, versioning, procedures, and derivation.

## Exclusions

Do not use lineage as a synonym for storage history. Git history can help reconstruct lineage, but the architectural field is about source dependencies and refresh obligations, not every edit event.

## Misuse Cases

- Treating generated views as harmless because they share a repository with their source notes. The lineage risk is stale derived behavior, not different storage.
- Calling a model checkpoint "current" without recording which traces, feedback, or source artifacts would invalidate the learned update.

---

Relevant Notes:

- [storage substrate](./storage-substrate.md) — contrasts: lineage records what an artifact depends on; substrate records where it persists, which may be the same for source and derivative
