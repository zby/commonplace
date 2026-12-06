---
description: Directories buy one–two orders of magnitude of human-navigable scale over flat files, and enable local conventions per subsystem — but each new directory taxes routing, search config, skills, and cross-directory linking
type: types/note.md
traits: []
tags: [document-system]
---

# Why directories despite their costs

The KB keeps [authored files canonical while meanings and write rules remain unsettled](./files-defer-centralized-schema-commitment-until-invariants-stabilize.md), which also keeps the content directly navigable by humans. But a flat directory with hundreds of files isn't really navigable — you're back to needing tooling (search, indexes) to find anything, which is what a database gives you. Directories preserve the human-navigability guarantee at scale. Not at every scale — but for one or two orders of magnitude more files before the same problem recurs.

## What directories give us

**Scale without tooling.** A `notes/` directory with 30 files is browsable. With 300, it isn't. Splitting into `theory/`, `notes/`, `sources/`, `adr/` keeps each directory in the browsable range. This isn't infinite — at thousands of notes you'd need deeper nesting or actual search infrastructure — but it extends the file-substrate sweet spot considerably.

**Local conventions per subsystem.** A task queue can use folders for pending and completed tasks without imposing those states on every document. A working folder can also [keep temporary files out of suggestions for lasting references](./a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md). In both cases the path tells a reader or tool where the local rule applies.

**Different metabolic rates.** Sources churn fast (new ones arrive, get ingested, some get pruned). ADRs are nearly permanent. Notes are somewhere in between. Separating by metabolic rate lets you apply different lifecycle expectations — a 200-file `sources/` directory is normal; 200 files in `adr/` would signal something wrong.

## Types and directories are orthogonal

Types assert structural properties of individual documents — what sections are expected, what metadata is required, what's checkable. Directories group documents by topic, lifecycle, provenance, or whatever convention the user finds useful. These are independent axes.

A proposal in `kb/reference/proposals/archive/` keeps the same `design-proposal` type it had in the frontier; its directory carries a separate lifecycle signal.

A collection-local type works throughout its owning collection, not in arbitrary peer collections. For example, `type: theory/types/structured-claim.md` has the same contract at the root of `kb/theory/` and in its subdirectories. The type path carries structural expectations; subdirectories may carry another organization axis.

If types depended on arbitrary content directories, you'd need to redefine types whenever someone creates a new subdirectory. If those directories encoded type information, you'd lose the freedom to organise by whatever dimension matters — topic, lifecycle, provenance, project area. In Commonplace's [type system](../reference/collections-and-types.md), an artifact points to its contract directly; subdirectories inside the owning collection do not determine its type.

## Operational costs of directories

Each new top-level directory or collection imposes a registration tax across multiple surfaces:

1. **Control-plane routing** — an always-loaded routing table maps content kinds to directories. Each new top-level directory adds a row plus boundary prose explaining when to choose it over its neighbours.
2. **Search and index configuration** — search tools, site generators, and collection indexes must register each top-level directory or be invoked across it explicitly.
3. **Skills and validation tooling** — skills and validators that enumerate target directories (for discovery, validation, or link checking) must be audited whenever a top-level directory is added unless they read from a shared registry.
4. **Local contracts and navigation** — a distinct top-level directory with its own rules needs a contract, landing index, and placement guidance; without a single source of truth, routing prose drifts across docs.

Softer costs:

5. **Cross-directory links** — relative path depth varies with nesting (`notes/foo.md` links to `../theory/bar.md`, while `notes/subdir/foo.md` needs `../../theory/bar.md`). More directories and nesting levels mean more relative-path arithmetic.
6. **Agent routing decisions** — every new directory adds a classification boundary an agent must apply on write. Fine-grained distinctions between sibling directories increase misrouting and grow the always-loaded guidance needed to prevent it.

## Design stance

The registration tax is real, and its burden grows linearly with the number of top-level directories: each individual addition looks small, while the cumulative load on routing tables, skills, tooling, and search configuration compounds. At moderate counts, the benefits — human navigability, local conventions, and metabolic separation — outweigh the tax.

Three mitigations keep the tax bounded as a KB grows:

- Derive skill, validation, and index lists from a single collection registry or directory-local contract rather than maintaining N hardcoded lists.
- Keep registration at the top-level collection boundary so subdirectories within an existing collection (such as `theory/definitions/` or `theory/questions/`) inherit its contract without separate registration.
- Validate that every registered collection stays consistent across routing, navigation, and tooling.

The resulting default is asymmetric: be reluctant to create new top-level collections, because they pay the full registration, navigation, and contract tax. Subdirectories within an existing collection are cheap when separated by role or metabolic rate.

---

Relevant Notes:

- [Canonical files may defer a shared schema while database authority remains a separate commitment](./files-defer-centralized-schema-commitment-until-invariants-stabilize.md) — grounds: supplies the local canonical-file premise whose human navigation directories extend; it does not settle the substrate comparison
- [collections and types](../reference/collections-and-types.md) — see-also: the path-valued type system that operates independently of arbitrary content subdirectories
- [instruction specificity should match loading frequency](./instruction-specificity-should-match-loading-frequency.md) — grounds: explains why growing an always-loaded routing table taxes every session
