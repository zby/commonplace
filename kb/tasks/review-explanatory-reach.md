# Review: Explanatory-reach

Audit KB notes against the explanatory-reach test from [first-principles reasoning selects for explanatory-reach over adaptive fit](../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md). Identify notes that are merely adaptive (record what works without explaining why) and flag them for deepening.

This file is a stable runbook. Do not edit it per run; only change it when scope or process changes.

## Scope

- `kb/theory/*.md` — all notes with frontmatter (skip text files and indexes)
- Focus on notes with tags `learning-theory`, `computational-model` first — these are the areas where explanatory depth matters most

## Cadence

Weekly. Due when the log's latest dated section is older than seven days or
absent.

## Batch

One run reviews the next ten notes. Order the in-scope notes by filename;
skip every note already listed under `Reviewed` in any earlier log section;
take the first ten remaining. When none remain, the next run starts over from
the beginning and may reclassify.

## Write scope

`kb/tasks/review-explanatory-reach-log.md` only. The run reads
anything it needs and writes nothing else. It stages exactly this file and
commits it with the subject `Run recurring task review-explanatory-reach`.

## Consumer

The operator reads the `Top candidates for deepening` list of the latest
section when choosing notes to revise. Candidates that are acted on are not
tracked by this task.

## Run Procedure

Use the [theory collection's quality goal](../theory/COLLECTION.md#text-contract-and-explanatory-reach) to find where a fuller explanation would change a design decision. For each note that offers an explanation, ask four questions.

1. **Which premise matters?** Change one premise and trace what changes in the conclusion. For an intervention, check why the other premises would still hold. A change in the prediction alone cannot establish causation.
2. **What else follows?** Name a further question the explanation helps answer. A different design in the same domain counts. Identify the premise that carries over and what supports reusing it.
3. **What could show it is wrong?** Name a specific result that would count against the explanation under its stated conditions.
4. **How does it fit the evidence?** Check where the pattern holds, fails or costs too much. Separate predictions already tested from those still open. When a component rule rests on experiment, check what was measured, how the parts combine and how uncertainty affects the conclusion. The component's own behavior may remain unexplained.

For example, [overlapping reviewer findings](../theory/empirical-regularities-can-support-higher-level-explanations.md) explain why a second reviewer adds little coverage. The same reports tell us how many findings would survive a rule requiring agreement. Predicting agreement after a model upgrade needs fresh grounds for expecting the same overlap.

## Classification

For each note, assign one of:

- **explanatory** — passes the four tests; captures mechanism with explanatory-reach
- **adaptive** — records a pattern that works without explaining why; candidate for deepening
- **framework** — definitional, taxonomic, or structural; not expected to be explanatory (indexes, type definitions, methodology)
- **mixed** — has explanatory sections and adaptive sections; flag which parts could be deepened

## Output

Record findings in `kb/tasks/review-explanatory-reach-log.md`.
Append one dated section per run (e.g. `## 2026-03-07`) with:
- Reviewed: the ten note filenames, one per line, so the next run can skip them
- Classification breakdown
- Top candidates for deepening (for each, name the unanswered design question and the missing premise or test)
- Any notes reclassified from previous runs
