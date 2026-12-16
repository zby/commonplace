---
description: "Concept reports how company agents share instructions while keeping team rules distinct. Its handling of edited messages illustrates how source changes can trigger review of dependent skills."
source: https://x.com/ConceptHQ/status/2131450862342173006
captured: "2026-12-13T10:33:55.521648+00:00"
capture: xdk
status_id: 2131450862342173006
conversation_id: 2131450862342173006
post_count: 1
genre: practitioner-report
snapshot_sha256: e5cf1c1868b3e184a2f83586d226149d46f6e393a5fe9da121439180c10a68da
ingested: "2026-12-13"
type: types/ingest-report.md
domains: [multiplayer memory, Concept Operator, scoped skills, source withdrawal]
learning_claims: true
---

# Ingest: Multiplayer memory for company agents

## Classification

[Concept’s launch post](https://x.com/ConceptHQ/status/2131450862342173006) credits researchers @joshzqin and @philhchen. The team reports production counts from its own seven-person company while promoting its product.

## Summary

Concept’s Operators turn Slack conversations and records of their own work into skills, short instructions for recurring work. Of 1,488 entries Concept classified, only a third came from direct instruction and 6% described preferences. Operators share company and person-specific task instructions and profiles across agents. Feedback about an individual Operator’s conduct stays with that agent. Each entry links to its evidence, and nightly reviews merge overlapping skills and retire stale ones. After Concept combined separate stores and reviewed skills across Operators, it reports that 82% of skills saw use by multiple Operators, up from zero.

## Quotes

No source quotes have been retained yet.

## Connections Found

Concept supplies a concrete example of [surfacing downstream review targets when a source changes](../theory/artifacts-produced-from-sources-need-lineage-recorded-at-the-source.md). When someone edits or deletes a message, the system withdraws that evidence and rereads every dependent skill. A merged skill may still have other support, so the change identifies what needs review without settling what to discard.

## Learning Claims (our opinion)

Concept says a third of messages that changed memory corrected previous work. When a correction concerns an existing entry, the system rewrites it. It can retain different report orders for different teams and gives more explicit evidence precedence when instructions conflict.

Against the [theory builder](../theory/definitions/theory-builder.md) criteria, consider the Operators, memory pipeline and people supplying corrections together.

- **Localized content.** The team example shows [addressable](../theory/definitions/addressable-theory.md) instructions at the entry level. Each team’s rule can change separately.
- **Consumption.** Concept reports retrieval and use across agents. It gives no decision trace showing that changing a rule changed the resulting report.
- **Criticism.** A correction can identify what an instruction gets wrong. The counts concern corrections to work and leave open how often anyone challenged the stored instruction itself.
- **Iteration.** Rewrites persist in a store used across tasks and agents. The post follows no particular correction through to its application on a later task.

The account makes selective revision plausible. It leaves improved future performance open. Entry revisions also leave [the choice of memory categories untested](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md).

## Extractable Value

1. **Separate who can reuse a rule from whom it applies to.** A second agent may need both teams’ instructions to serve either team. Test whether it preserves both after a correction for just one team. [experiment]
2. **Check dependencies after merging.** A skill assembled from several conversations offers a test of whether withdrawing one message still reaches the merged instruction while preserving independently supported parts. [experiment]

## Limitations (our opinion)

Sharing the store made cross-agent use possible and consolidation changed which skills were counted. The before-and-after figures cannot isolate the effect of nightly merging. Concept reports that 30% of retrievals came from Operators that had seen none of the skill’s evidence. It gives no error rate for applying instructions outside their intended scope or for retaining unsupported instructions after review. The post alone cannot establish how reliably the design transfers to larger organizations.

## Recommended Next Action

Add a worked review case to [Source changes should surface downstream review targets](../theory/artifacts-produced-from-sources-need-lineage-recorded-at-the-source.md) in which one team withdraws a message after two teams’ instructions have been merged.
