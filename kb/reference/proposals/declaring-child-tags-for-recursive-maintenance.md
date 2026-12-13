---
description: "Proposal: distinguish child guides from neighboring topics when planning a maintenance pass, without promising that the children cover every member."
type: reference/types/design-proposal.md
tags: [kb-maintenance, curation]
---

# Declaring child tags for recursive maintenance

When a maintainer revises a broad topic guide, which narrower guides need inspection first? Following every link to another guide includes neighbors and can lead back to the starting point. Declaring direct children could give a maintenance tool a repeatable way to plan a bottom-up review. The open question is whether that saves enough work over reading the guides to justify maintaining a second description of their relationships.

## Current state (as of 2026-12-13)

[Maintain curated indexes](../../instructions/maintain-curated-indexes.md) works on one head at a time. A head is the short, curated guide to a tag. [Learning theory](../../tags/learning-theory-README.md) names seven child areas in prose and also points to neighboring topics. A reader can distinguish those roles from the text. An ordinary link does not encode the distinction.

The [tag type](../../types/tag-readme.md#splitting-a-tag) keeps the parent tag on child members when a tag splits. The converse need not hold: some work belongs to the parent alone. [ADR 090](../adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md) retired the typed `covered_by` list in the former coverage scheme. [ADR 140](../adr/140-tag-heads-are-selective.md) retired `complete`. Neither a curated entry nor a link to another guide guarantees coverage. [Derived browsing](./tag-maintenance-and-derived-browsing.md) asks how to suggest new groups, not how to maintain existing ones.

## What the scope would mean

A recursive review would inspect a named topic and its narrower areas, not every topic a reader might visit. Review children first so the parent can point to useful routes they already provide. At the parent, check what a reader would lose by replacing a direct entry with a route through a child. Keep direct entries for parent-only problems and for questions a child route obscures.

Inspection would not authorize edits outside the commission, assign tags, or replace the exact membership query. An operator could still request just one head. A shared descendant would need only one inspection, but each parent would need its own routing judgment.

## Two ways to choose the guides

**Keep the decision in the review.** A maintainer reads the child and neighbor descriptions, records the proposed scope for that pass and resolves ambiguous cases with the operator. This works with today's files. The review brief supplies the scope; a visited set prevents repeat visits. There is no migration or standing declaration to update, but different maintainers may make different choices. A bounded review can stop with unresolved branches named.

**Declare direct children on the parent.** For example, the evaluation head could declare `children: [robust-comparison]`. A future maintenance planner would read those names, not infer them from ordinary links or overlapping memberships. It would return an inspection order and unresolved references before any edits. An absent field would leave scope unknown, not certify a leaf. Human-readable links would still explain when to take each route.

The existing tag catalog and membership collector supply the names and member sets. A planner and checks for the new field would have to be built. Missing heads and cycles in declared descent would block that plan; cycles among ordinary links would remain harmless. A check could flag child members missing the parent tag without requiring any parent member to carry a child tag. These checks can establish structural consistency, not that a subject belongs under another or that the guide helps readers. A pilot could use a temporary relation list before changing a shared schema.

## Decision to revisit

Keep single-head maintenance available. Revisit a persistent declaration when repeated reviews of overlapping areas spend material effort rediscovering scope or disagree about which guides to inspect. Compare both options on the same topics, counting missed children, unnecessary visits, disagreements requiring review and upkeep after splits or renames. Prefer prose if it gives the same usable scope more cheaply. If a declaration helps, decide whether to require a matching explanatory link and how to handle partially declared branches before making tools depend on it. Reversing a temporary plan is cheap; reversing a shipped field would require retiring its consumers and migrating the declarations. No field, recursive run or migration is authorized here.
