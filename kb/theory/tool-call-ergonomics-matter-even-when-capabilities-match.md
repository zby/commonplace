---
description: "Compare what a model must write to edit one line or read several notes, even when either interface can produce the same result."
type: types/note.md
connected: "2026-12-02"
traits: [title-as-claim, has-comparison, has-external-sources]
---

# Tool-call ergonomics matter even when capabilities match

Capability asks whether a tool can do what the model intends. Tool-call ergonomics asks how easily the model can express that intent. Both matter when designing tools for an agent-operated KB.

- **Editing one line.** A literal-text editor can take `status: "draft"` as written. To put the same text inside a double-quoted JavaScript string, the model must write `"status: \"draft\""`. The edit is the same; the extra escaping is one more thing to get right.
- **Reading three notes.** A tool that accepts one path per call makes the model request a read three times. A tool that accepts a list of paths lets it request the read once and name the same three notes. If only one call is allowed, [the call limit changes what each tool can deliver](./context-operation-interface-bounds-context-policy.md): only the list version can read all three.

## Scope

These examples identify work the interface asks of the model, not how often a particular model gets a call wrong.

[Kenton Varda’s post on code mode](../sources/as-the-person-who-coined-code-mode-i-actual-2127800394860347843.ingest.md) prompted the file-edit example.
