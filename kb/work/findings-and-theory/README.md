# What should we keep when findings outpace theory development?

**Posed by the operator on 2026-12-13.** One discussion of Agno produced more promising lines of inquiry than we could pursue. The operator reports that Astra 6.3 can readily produce findings as developed as many earlier theory notes. Current notes often receive substantially more development, but the collection mixes both. Meanwhile, connection discovery already struggles at its present size. These are the motivating observations, not a measured model comparison, collection audit or diagnosis of missed links.

Keep the [conversation findings](findings.md) available for later development. Use them to investigate how to retain a high volume of ideas cheaply, recover the right ones later and decide which deserve more work. The operator rejects treating findings and knowledge as separate substances. Do not assume that a new document type, an exhaustive classification or one note per finding is needed.

Raw trial directories (`field-trial/`, `theory-trial/`, `direction-trial/`, `conversation-trial/`) and the absorbed guard draft (`when-can-we-learn-whether-a-guard-was-needed.md`) are gitignored as local-only data. Tracked files here keep the commissions, analyses and summaries.

## Candidate dispositions (assessed 2026-12-13 to 2026-12-16)

| Candidate / trial thread | Disposition | Result / reason |
|---|---|---|
| Guard evidence, replay distortion & rescue-on-demand (`direction-trial` 2 → guard draft) | **Landed** | Incorporated into [the revised guard note](../../theory/a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md) |
| Fixed per-item ranking for pairs (`theory-trial` C) | **Folded in** | Too narrow as a standalone note; exposed the single-note assumption in [how-do-we-value-notes.md](../../theory/questions/how-do-we-value-notes.md) (added set-level valuation under `## Unsettled`) |
| Live withdrawal / audit disturbance (`direction-trial` 1 & 2, `theory-trial` D) | **Dropped** | Mostly avoidable bundling plus standard off-policy divergence; lesson recorded in [contrived-examples-and-avoidable-bundling.md](contrived-examples-and-avoidable-bundling.md) |
| Blind second review cost (`theory-trial` A) | **Dropped** | Too specialized |
| Decision-settling vs. verification facts (`theory-trial` B + F) | **Dropped** | Contrived queue puzzle around a familiar minimal-reproducer point |
| Conversational inquiry on better divisions of work (`conversation-trial`) | **Dropped** | Guardrails stopped contrived puzzles and the premise-killing critic worked, but all threads stayed in hindsight commit archaeology and produced ordinary refactoring heuristics rather than transferable theory |

## Current development

- [Contrived examples and avoidable bundling](contrived-examples-and-avoidable-bundling.md) diagnoses why most `theory-trial` and `direction-trial` drafts drifted into toy puzzles and records four guardrails for future trials.
- [Clarifying co-evolution](clarifying-co-evolution.md) preserves six leads on how human-designed machinery could help invent its successors, including the first trial and pre-write orientation as cases of rethinking the division of work.
- [How do we discover a better division of work?](how-do-we-discover-a-better-division-of-work.md) — Codex conversational inquiry commission (completed in local `conversation-trial/`; assessed above).

## Trials (summaries tracked; raw trees gitignored)

- **Closed (first two hours):** [Conclusions from the first two hours](two-hour-conclusions.md) (raw records in local `field-trial/`).
- **Completed (third trial):** [One hour to develop an idea](one-hour-theory-trial.md) (four contributions in local `theory-trial/`).
- **Analysis:** [What Git history suggests for the next trial](what-git-history-suggests-for-the-next-trial.md) compares the drafts with four weeks of revisions and recorded operator decisions.
- **Completed (fourth trial):** [One hour to decide what to develop](one-hour-to-decide-what-to-develop.md) (two independent investigations in local `direction-trial/`, both choosing the audit example).
- **Completed (fifth trial):** [How do we discover a better division of work?](how-do-we-discover-a-better-division-of-work.md) (pair, solo and fresh-critic run in local `conversation-trial/`).

## Questions the case should settle

- **What changes between a finding and a theory note?** Start with [reflection under weak feedback](findings.md#reflection-under-weak-feedback). Compare what the finding already claims with what a reader would still have to reconstruct or test. Check actual older and newer notes against the [theory contract](../../theory/COLLECTION.md), not their age, length or polish. Distinguish a new explanation from a new application, an objection, a duplicate and a useful observation with no theoretical claim.
- **What needs to be independently retrievable?** Can a later agent find a relevant idea without knowing its original vocabulary or rereading every conversation? Can it recover why the idea mattered, the evidence against it and its relation to existing work? Which decisions require inspecting the original reasoning?
- **Which costs can we defer?** Compare cheap capture followed by selective development with immediate note writing and connection discovery. Count missed useful ideas, mistaken reliance on preliminary claims, duplicate work and operator effort as well as search cost. Include cases where the best outcome is to amend an existing argument or do nothing.

## Boundaries and closure

The [conjecture-store plan](../conjecture-store/README.md) already proposes selection by evidential threshold. Check whether a finding is even formulated well enough to enter that process and what development changes its content rather than its standing. The [missed-links investigation](https://github.com/zby/commonplace-state/blob/2f670b62b68f630d49577a1fdc1d3978586b7540/current/discovery-benchmark/closure/README.md) examined retrieval and reporting within connection discovery; neither collection size nor a proposed second store by itself explains or fixes a miss. [Goals and work discovery](../goals-and-work-discovery/README.md) owns how combined evidence changes what work is actionable.

Keep case evidence here. For a finding taken up later, record what was developed, merged, rejected or left open and why, with a pointer to any result. This investigation does not authorize bulk promotion, reclassification of the existing library or production workflow changes. Close when worked cases support a recommendation on capture, recovery and development, including where existing mechanisms suffice, and the remaining leads have a deliberate disposition. Preserve still-useful material before [retiring the workshop](../COLLECTION.md#closing-a-workshop).
