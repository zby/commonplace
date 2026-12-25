---
description: "Proposal: detect when a note-editing instruction omits the required brief read or a writer starts without the brief. Compare instruction checks, automatic delivery and runtime evidence."
type: reference/types/design-proposal.md
tags: [document-system, context-engineering]
---

# Enforcing write brief reads before note edits

Every instruction that asks an agent to change an existing note should require the agent to read the note’s full [write brief](../../types/write-brief.md), if declared, before deciding what to change. **How could Commonplace catch a missed read without relying on someone to remember to check each writing procedure?**

Two failures need distinguishing. A new skill might omit the requirement. An agent following a correct skill might skip the read or delegate the edit without passing on the brief. Checking the instructions could catch the first failure even before anyone uses the skill. Checking a run could catch the second even when the instructions look right.

## Current state (as of 2026-12-23)

[ADR 092](../adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) makes briefs optional and validates the pairing. A valid pair tells us nothing about which agent received the brief. The [editing study](../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md) supports supplying the full brief rather than none. Its comparison with a one-sentence summary depends on a scoring choice. It did not compare enforcement methods.

[Direct editing](../../instructions/cp-skill-edit/SKILL.md) and [draft development](../../instructions/cp-skill-develop/SKILL.md) instruct the session to read the brief. [Automatic revision](../../instructions/simplification-passes/revise-an-article-or-note.md#headless-write-briefs) captures it, supplies it to the assessor and editing workers, and checks for changes before publication. These are working examples, not a check that every new editing route has equivalent coverage.

## What counts as coverage?

Include instructions that change notes as a side effect, not just skills named for writing. Follow each route through conditional steps and delegated work. An instruction may rely on a caller that reliably supplies the full brief as binding input. A parent reading it and sending a summary to a fresh writer does not count. A worker given the full current text need not reopen the file.

For example, a review might flag a delayed explanation that the brief requires readers to work out for themselves. The question is whether the agent choosing a fix received the brief **before** making that choice. A diagnostic reviewer that only reports the difficulty need not read it. This proposal would neither suppress the warning nor require briefs for notes that lack them.

## Enforcement options

- **Check the instructions.** A repository check could scan instructions and worker prompts for routes that change notes, then report any route without a required read or a verified handoff. A declared list of writing routes makes checks repeatable but can miss a newly added route. An independent scan for undeclared routes could flag candidates for inspection. A mention of “brief” is not evidence that the instruction requires a read. Test the scan against known omissions before treating its judgments as grounds to block a change.
- **Supply the brief automatically.** A launcher could resolve each target and include its declared brief in the writer’s inputs, refusing to start on a broken declaration. Revision already demonstrates this for known targets. [Assembling writing inputs](./deterministic-write-context-assembly.md) would help, but an optional helper cannot catch a caller that bypasses it. Interactive sessions that discover targets mid-task would need another point at which to supply the brief.
- **Check actual runs.** A harness could compare read results and supplied inputs with the note, brief version and identity of the agent making the edit. An audit could report missing evidence after the run. A pre-write check could instead pause an uncovered write and require the agent to read the brief and reconsider the edit. A read just before saving does not establish that the agent had the brief while drafting. A file-open event alone misses truncated reads and briefs delivered in prompts. Whether available harnesses expose enough evidence across delegation, context loss and different write tools is open.

These options can be combined. None proves comprehension. A check should distinguish a confirmed omission from a run it cannot observe. A blocking check would need a way to resume after supplying the right brief, or to stop for repair if the declared file is unavailable.

## What would justify adoption?

Compare each candidate against manual inspection on direct edits, delegated edits and a procedure that changes several notes. Include a new instruction missing the rule, a skipped read despite correct instructions, a parent-only read, a stale or partial brief, a complete brief supplied without a file read, and a note with no brief. Check which omissions escape, which valid edits get interrupted and what each additional check costs.

Prefer an instruction check if omissions arise when procedures change and runtime checks add little coverage. If correct instructions still leave writers without briefs, consider automatic delivery or runtime checks where the harness can observe the relevant steps. Keep uncertain checks advisory. A mandatory write interceptor would need evidence that it covers the supported write routes and can recover without losing work. No mechanism or trial is selected here.
