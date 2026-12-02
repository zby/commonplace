---
description: "Generated cues, prompt files, indexes, and assistant-specific views need lineage and authority rules so they do not drift into independent behavior-shaping force"
type: types/note.md
brief: keep-compiled-views-aligned.brief.md
traits: [has-external-sources]
tags: [agent-memory, context-engineering, artifact-analysis, learning-theory]
---

# Keep Lineage And Compiled Views From Drifting

Memory systems often create derived surfaces: a note produces a cue, a policy produces a checklist, a convention produces a lint rule, a guide produces an `AGENTS.md` excerpt, or a trace-extracted observation produces a generated reminder. These surfaces put knowledge where it can act, but they become dangerous when they turn into independent sources of truth.

The system should distinguish retained surfaces by lineage and behavioral authority: what is authoritative versus derived, and what merely summarizes versus what shapes behavior. A rebuildable index should not become a policy, and a ticket, report, dashboard, or source file may remain the true authority even when the memory system keeps a condensed view of it.

## Source-Of-Truth Rules

Every behavior-changing derivative needs source-of-truth rules. A cue derived from authored notes should be treated as a compiled view, not as a separate policy. It should carry provenance, source version or hash, generation time, owner, and regeneration rules. If the source changes, the cue must regenerate or be marked stale. Direct edits to a compiled view should either flow back to the authoritative source or remain unactivated as proposed changes until reconciled; if an urgent edit must take effect immediately, mark the view visibly stale with a bounded reconciliation step so it does not silently become an independent policy.

Ordinary summaries that serve only as reference can carry lightweight provenance, whereas behavior-changing derivatives require the full lineage metadata and staleness tracking above. Within behavior-changing derivatives, surfaces that load automatically or enforce rules—such as assistant instruction files, hooks, or linters—need stricter staleness enforcement (failing checks or blocking stale loads) than views consulted only on demand. [Always-loaded context mechanisms in agent harnesses](../always-loaded-context-mechanisms-in-agent-harnesses.md) shows that behavior-shaping context can live in many places: prompts, files, tool descriptions, capabilities, configs, skills, and memory. The more derived surfaces duplicate or project shared knowledge, the more explicit the lineage and authority model must be.

[Synapptic](../../agentic-system-analyses/retained/appcuarium--synapptic/runtime.md#rt-clm-target-filtering)—a CLI tool that turns coding-assistant session transcripts into published instruction files—illustrates how a compiled view can drift. It synthesizes instruction narratives from a weighted profile of observations and guards, then publishes the saved narratives to assistant files. Its publication step counts how many profile guards a target-model filter would exclude based on per-model verdicts (such as redundant or backfire marks), but writes the already-saved narratives without regenerating them. Changing a per-model verdict in the profile therefore need not change what the assistant reads.

## Evaluation Questions

- Can every generated or compiled surface name its authoritative source and derivation path?
- Does the system detect stale compiled views after source changes?
- Do behavior-changing derivatives carry mandatory lineage metadata, with stricter staleness enforcement for automatically loaded or enforcing surfaces than for ordinary summaries?
- Do direct edits to compiled views either flow back to the source or stay unactivated (or visibly marked stale with a bounded reconciliation step) rather than becoming silent policy?

---

Relevant Notes:

- [Always-loaded context mechanisms in agent harnesses](../always-loaded-context-mechanisms-in-agent-harnesses.md) — grounds: maps the many harness surfaces where behavior-shaping derivatives can live and drift
- [Designing a Memory System for LLM-Based Agents](../designing-agent-memory-systems.md) — extends: places compiled-view drift inside the broader memory-system architecture and boundary
