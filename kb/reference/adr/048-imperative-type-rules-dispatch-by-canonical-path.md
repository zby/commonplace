---
description: Imperative deterministic type rules dispatch by canonical path-valued type identity, preventing same-named local types from inheriting framework rules
type: reference/types/adr.md
tags: []
status: accepted
---

# 048-Imperative type rules dispatch by canonical path

**Status:** accepted
**Date:** 2026-07-13

## Context

Commonplace type identity is path-valued: `types/tag-readme.md` and `notes/types/tag-readme.md` are different types even if both specifications declare `name: tag-readme`. The imperative type-rule registry instead keyed registrations and dispatch on that bare name. A same-named collection-local type could therefore inherit framework behavior it did not declare.

## Decision

Imperative type rules register and dispatch by canonical path-valued type identity — the spec's path under its KB root as resolved on the two-root search path ([ADR 088](./088-type-values-are-paths-on-a-two-root-search-path.md)).

- Registrations name canonical type identities such as `types/tag-readme.md`.
- Dispatch uses the resolved type profile's canonical path identity, not its display `name`.
- Global library types share one `types/<name>.md` identity in both the source checkout and installed reader repositories, so no install-path normalization is needed; collection-local paths stay `<collection>/types/<name>.md`.
- Finding labels continue to show the concise type name. Reporting vocabulary is not identity.

## Consequences

- Collection-local types may reuse a framework type's name without receiving its imperative rules.
- Framework rules behave identically in the author repository and installed reader repositories.
- Registrations are slightly longer but make applicability inspectable without resolving a global name convention.
- This fixes type applicability only. It does not introduce KB-authored imperative rules or unify schema and imperative checks behind one execution model.

## Links

- [Validation contract](../validation-contract.md) — implemented-by: type-owned rules retain their reporting source while selecting by canonical identity
- [ADR 050 — Validation runs share parsed artifacts and collection indexes](./050-validation-runs-share-parsed-artifacts-and-collection-indexes.md) — part-of: run-scoped dispatch preserves canonical type applicability
