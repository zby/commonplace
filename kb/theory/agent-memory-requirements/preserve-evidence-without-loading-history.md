---
description: "Trace retention should preserve evidence for audit and extraction without making raw history the agent's default context"
type: types/note.md
brief: preserve-evidence-without-loading-history.brief.md
traits: [has-external-sources]
tags: [agent-memory, context-engineering, learning-theory]
---

# Preserve Evidence Without Making History The Next Context

A memory system needs a capture substrate that keeps enough source material for later extraction, audit, debugging, and rework of adapted artifacts. But capture is not loading: the point is to preserve evidence without making history the acting agent's next context. [Session history should not be the default next context](../session-history-should-not-be-the-default-next-context.md) grounds this split: persistence and loading are separate decisions. Ordinary execution should load only material whose use justifies the context it occupies. Raw traces should usually remain outside the acting agent's ordinary context, loading only for provenance checks, dispute resolution, debugging, rework, or evaluation.

Broad trace retention is useful because the future consumer is often unknown at capture time. Text-heavy traces are often cheap to retain: prompts, model outputs, tool calls, file diffs, command output, and small structured artifacts. Large media, datasets, telemetry firehoses, regulated material, and multi-user streams change the calculation. Payload form and volume control per-session storage cost; user scope and behavioral authority control aggregate cost and governance.

## Session Lifecycle

Session lifecycle is part of this requirement, not just an implementation detail. A realistic system needs a boundary where live work becomes durable evidence: commit, checkpoint, archive, retry, or abandon. [OpenViking](../../agentic-system-analyses/retained/volcengine--openviking/runtime.md#rt-rte-session-commit) returns a task ID and archive URI when it accepts a session commit. Extraction runs later: acceptance means the evidence was queued, not that it has already become reusable memory. [WUPHF](../../agentic-system-analyses/retained/nex-crm--wuphf/memory.md#mem-rte-memory-brief) illustrates the read side: when a new notification arrives, its code appends a brief of selected, clipped memory snippets to it; the linked record does not itself show whether the preceding conversation is also loaded.

## Methods

- Complete session traces with tool calls, timestamps, outputs, errors, and final artifacts.
- Structured event logs that capture actions, decisions, errors, approvals, and produced artifacts without preserving every token.
- Session checkpoints, commit records, retry handles, and archive directories that let follow-up work resume, audit, or rework artifacts from a bounded run.
- Artifact provenance records that link durable notes, policies, decisions, tests, scripts, or plugins back to the sessions and sources that produced them.
- Redacted trace stores where secret scrubbing and retention policy run before extraction or model inspection.
- Selective capture in high-risk domains where privacy, legal retention, media payloads, or data volume make broad logging unacceptable.

## Evaluation Questions

- Does the system separate capture from activation?
- Can the acting agent recover an omitted detail for an ordinary task without loading the full trace?
- Can retained evidence support audit, debugging, and later extraction?
- Are payload form, privacy, user scope, and behavioral authority handled before broad retention becomes the default?
- Can a failed or interrupted session be resumed, retried, or inspected?

---

Relevant Notes:

- [Session history should not be the default next context](../session-history-should-not-be-the-default-next-context.md) - grounds the capture/loading split
- [A functioning KB needs a workshop layer, not just a library](../a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md) - frames work state as a separate lifecycle layer
