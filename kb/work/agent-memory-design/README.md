# Agent memory design

**Parked, 21 December 2026.** What should an agent leave behind so that a successor can do better work within its budget? This workshop develops revisions and companions to [Designing a Memory System for LLM-Based Agents](../../theory/designing-agent-memory-systems.md). It does not prescribe a memory architecture or commission experiments.

## Where the design stands

The first workshop produced a design study in April 2026. The [current study](../../theory/designing-agent-memory-systems.md#start-with-consumers) starts with the people, agents and programs that will use a memory. It maps requirements rather than proposing a fixed set of layers. The [checklist](../../notes/checklist-for-agentic-memory-systems.md) turns those requirements into questions about particular designs.

Use the [memory topic page](../../agentic-systems/topics/memory.md) for comparisons of actual systems. The comparisons identify alternatives. Seeing how a system delivers a reminder does not tell us whether the reminder helped, or what it cost to maintain.

## Discussion threads

- **What work is worth preserving?** Start with [the utility problem of agent memory](./2026-12-21-utility-of-agent-memory.md). Keeping a history and investing in a way to reuse earlier reasoning are different decisions. Can agents improve how they make the second one?
- **What deserves a place in active memory?** The former input-versus-output workshop produced [a criterion based on what the system must serve](../../theory/open-domain-memory-retention-needs-a-declared-output-spec.md). A purpose can guide selection without listing future questions. What evidence should change that purpose or justify keeping an exception? Separate [trust in a candidate from the value of retaining it](../../theory/choosing-what-to-learn-requires-both-validity-and-learning-value-gates.md).
- **What should an author record to make a later correction cheaper?** In [one replacement](./2026-12-21-one-link-three-uses.md), a single link found the dependent article but not which of its three uses needed a change. Compare reading the whole document, recording each use and searching when the correction arrives.
- **When should a lesson reach an agent?** The [activation argument](../../theory/promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md) asks what would bring a lesson to mind before the agent knows to request it. Compare a standing reminder, a selective warning and no intervention. Which relevant cases would each miss? What else would it interrupt?
- **What failures leave no correction?** A reader may quietly work around bad advice. Would a separate search for such cases reveal problems ordinary review misses? The [earlier proposal](./2026-04-23-experiment-split.md#experiment-5-silent-failure-extraction) is a starting point, not a result.
- **Which requirements travel beyond software?** Revisit the [open questions in the study](../../theory/designing-agent-memory-systems.md#what-remains-open). What replaces a failing test or rejected release when the work is evaluating an argument? Who can authorize a change to the instructions?

## April 2026 records

These files address the design as it then stood. In particular, the four layers and typed cue index were candidate solutions. Do not treat calls to implement or test them as the current plan.

| Record | What to revisit |
|---|---|
| [Critique](./2026-04-23-critique.md) | Capture versus use, retirement, and assumptions that depend on software projects. |
| [Grounding report](./2026-04-23-grounding-report.md) | Which requirements had independent support and which belonged to one design. |
| [Meta-Harness discussion](./2026-04-23-meta-harness-rework-note.md) | When an investigator needs the original trace rather than a summary. For current evidence, see [diagnostic richness](../../theory/diagnostic-richness-constrains-outer-loop-learning-quality.md). |
| [Candidate extractions](./2026-04-23-extractable-theory-notes.md) | Check what the library already covers before turning an old proposal into a note. |
| [Experiment split](./2026-04-23-experiment-split.md) | Separate questions about capture, delivery, behavior and cost. No results are implied. |

## When to close

Keep substantial discussions in dated files. Record any resulting library change here. Close when the study and checklist cover the conclusions worth keeping and each remaining question has been dropped or moved to an identified home. The [life-cycle workshop](../lifecycle-management/README.md) records why the first study stayed together.
