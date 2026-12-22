---
description: "Harness session transcripts are a temporary source: no archive or longer retention setting; what must last is extracted into artifacts that stand without them, and the rest is an accepted loss"
type: reference/types/adr.md
status: accepted
---

# 149 — Session logs expire and lasting content is extracted

**Status:** accepted
**Date:** 2026-12-22

## Context

Agent sessions record most of what happens during work: conjectures, objections, commands, failures and operator decisions. The harness owns these transcripts and may delete them. Claude Code's documented default is about 30 days; no age limit was found documented for Codex.

Storage is cheap, and searching raw logs is a strong baseline for recall, so archiving every transcript is a recurring suggestion. The direction not to do so was set in November 2026 as a boundary of one workshop. When that workshop closed, no current document stated it, and an agent later recommended the opposite.

## Decision

**Session transcripts are a temporary source, not part of the project's memory.** Commonplace does not archive them and does not ask operators to lengthen the harness's retention period.

**What must last is extracted while the transcript exists.** It goes into the artifact that will use it: a note, an ADR, a commit message, a log entry or a retained report. That artifact must serve its intended use without the transcript, so it carries the reasons, evidence and qualifications that use needs. A session reference may be added as provenance, never as the only place a needed reason or observation can be found.

**The rest is an accepted loss.** That a transcript might be useful someday is not a reason to keep it.

**Extraction follows a need.** The usual occasions are recording a decision, closing or abandoning work, and investigating a question while the transcripts still exist. No routine mining or pre-expiry sweep is adopted.

## Considered alternatives

**Archive all transcripts.** This is the only option that keeps unforeseen questions answerable. Rejected: we prefer less retained state, and an archive adds storage, access-control and sensitive-data obligations. It also leaves the main work undone, since a later agent must still find the relevant records, combine them and decide which conclusion stands.

**Lengthen the harness's retention period.** Rejected as a project rule: it is the same archive with a later deadline, it is a per-user setting that can affect every project on the machine, and it does not travel with the repository.

**Sweep sessions before they expire.** This would catch work that never reached a decision or closure. Not adopted: it spends extraction and checking on material nobody has asked for, and still cannot anticipate every question. It remains the first option to reconsider if losses prove costly.

**Extract facts automatically from every session.** Not adopted: it has to guess what later work will need, and its output would still need checking before anyone relied on it.

## Consequences

Agents and maintainers apply this when they decide what to record, and when they propose retention settings or trace archives. They reach it through ADR search and the [memory coverage page](../agent-memory-coverage.md). Nothing enforces it in code.

Artifacts have to be more complete at the time of writing, because a missing reason cannot be recovered later. Some losses will hurt: the exact command that reproduced a bug is gone unless someone saved it. Questions about past sessions can be answered from transcripts only while they last, so a study that needs them must save its evidence first.

The decision covers harness session transcripts. It does not cover workflow run records, which are kept under [ADR 129](./129-workflow-run-bundles-live-under-the-state-tree-and-are-kept.md), or a bounded set of traces saved as evidence for a particular report. It is a choice for this project, not advice that every agent memory system should discard its logs; a system whose main task is recalling past conversations may need the opposite. Its cost has not been measured. Repeated cases where an expired transcript held the only copy of something needed would be grounds to revisit it.

---

Relevant Notes:

- [ADR 121 — Audit analysis traces without gating publication](./121-audit-analysis-traces-without-gating-publication.md) — see-also: an earlier case of the same preference, reading native transcripts in place rather than copying them
- [ADR 074 — Git is the change-history layer](./074-git-is-the-change-history-layer.md) — see-also: where the durable account of a change goes instead
- [Retaining episode evidence keeps a distilled rule open to re-examination](../../theory/retaining-episode-evidence-keeps-a-distilled-rule-open-to.md) — rests-on: a selected evidence packet can support re-examination without the whole transcript
