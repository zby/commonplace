---
description: "Proposal: when connect cannot read every plausible link target, test whether checking how other notes cite a target improves its choice at equal effort."
type: reference/types/design-proposal.md
tags: [curation, kb-maintenance]
---

# Ranking link candidates under a fixed inspection budget

Suppose an agent can open one more note and two titles look equally promising. It needs a premise for an argument. Seeing another author use one candidate to support a similar conclusion gives the agent a reason to read that candidate first. Yet the other note might supply the exact premise and have no incoming links. This proposal sets out what would justify trying that tie-breaker in Commonplace. Commissioning the comparison is a separate decision.

## Current state (as of 2026-12-07)

The [connect skill](../../instructions/cp-skill-connect/SKILL.md) already uses curated indexes, title and description scans, scoped searches and link following. The agent chooses what to open and recommends a link when it can say what a reader would gain by following it. The skill sets no fixed cap on full reads and requires no search of incoming citations to order them. How often ordinary runs leave a plausible target unread for lack of time or context remains unmeasured.

## What the tie-breaker adds

Keep the current discovery process. When the remaining budget forces a choice, have the agent identify the candidates it cannot order on relevance before it looks up their incoming citations. It can search for the target filename and read the citing passages. A passage that uses a result to support a conclusion shows what another reader could do with it. An index listing supplies weaker evidence for that particular use. Interpreting the passage costs a read and sometimes leaves the role unclear. In that case the existing judgment stands.

The [ScaleMAS ingest](../../sources/scaling-multi-agent-intelligence-substrate-centric-coordination.ingest.md) reports that adding a decaying citation weight to lexical search improved a benchmark result in a task-local message store. Commonplace would inspect *how* a note was cited in a durable library. A note’s age, type and review history are other possible signals. Age alone can miss a change in a design note’s premises after a model upgrade.

## What would justify a trial?

First check ordinary connect traces for cases where the agent had to leave plausible candidates unread. If such cases cannot be established, the practical need remains open.

For those linking tasks, freeze the checkout and candidate pool. Give the usual connect judgment and the citation-assisted judgment the same total inspection budget, charging citation searches and passage reads to the latter. Record how often a tie arose and how often the extra evidence changed which note was opened. Repeat the usual method to see how much its choices and yield vary on their own. If few reads change, the comparison says little about the value of citation evidence.

Have a maintainer judge the suggested links without seeing which method chose them. For each, ask what following it adds for the source note’s reader. Check the targets only one method opened and sample plausible targets both skipped, including new or rarely cited notes. Record which misses were checked. If citation preference improves overall yield but misses useful uncited notes, compare a variant that reserves part of the same budget for plausible, rarely cited targets. Give the control the same reservation to distinguish the benefit of exploring from the benefit of following citations.

A gain beyond ordinary run variation, at comparable cost and without a loss on the checked uncited targets, would support a reversible change to the connect instruction for similar tasks. Keep the existing procedure if it does as well. A fixed checkout cannot show whether adopting the recommendations repeatedly would send ever more links to the same notes, or whether the result would hold in a larger library. Check that concentration during any live trial. Consider building and maintaining a citation index only if on-demand inspection proves useful and repeated lookups justify its upkeep.

---

Relevant Notes:

- [Link strength is encoded in position and prose](../../theory/link-strength-is-encoded-in-position-and-prose.md) — rests-on: the citing passage can distinguish reliance on a premise from a mention.
