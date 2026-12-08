---
description: The loading hierarchy (CLAUDE.md → skill descriptions → skill bodies → task docs) should match instruction specificity to loading frequency — always-loaded context competes for attention every session
type: types/note.md
traits: [has-external-sources, title-as-claim]
tags: [architecture, context-engineering]
---

# Instruction specificity should match loading frequency

Every line in always-loaded context competes for attention with the actual task. The design response is progressive disclosure: match how specific an instruction is to how often it needs to be present.

## The loading hierarchy

In Commonplace, a note-writing task can encounter instructions on four surfaces:

1. **Repository instructions.** When the harness loads `AGENTS.md` (also available as `CLAUDE.md`), every task receives the shared rules and the route for writing a note.
2. **Skill descriptions.** A harness that lists available skills can show when to use a writing skill before loading its procedure. A short description makes the skill [discoverable](./always-loaded-context-mechanisms-in-agent-harnesses.md).
3. **Skill bodies.** When note creation is requested, the agent loads the [writing procedure](../instructions/cp-skill-write/SKILL.md).
4. **Task documents.** Once the destination and document type are known, the writer reads the applicable collection contract and type specification.

[Lopopolo reports a similar routing choice](../sources/harness-engineering-leveraging-codex-agent-first-world.ingest.md) in a Codex project: a short `AGENTS.md` points agents to detailed repository documentation.

Put the route where the agent can find it before choosing how to act. Keeping the detailed authoring rules behind that route spares unrelated tasks the cost of loading them.

---

Sources:

- Anthropic (2025). [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — describes Claude Code following this exact pattern: a CLAUDE.md file as a slim router with grep/glob for just-in-time retrieval of everything else.

Relevant Notes:

- [Always-loaded context has two surfaces with different affordances](./always-loaded-context-mechanisms-in-agent-harnesses.md) — extends: distinguishes the two always-loaded surfaces (CLAUDE.md vs skill descriptions) and their design tradeoffs
