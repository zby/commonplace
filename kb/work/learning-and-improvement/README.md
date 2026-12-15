# Learning and improvement: migration inventory

The operator commissioned the [wording migration](../learning-and-improvement-wording-migration.md) on 2026-12-15. Keep the distinction between retained changes to later behavior and improved capacity without changing evidence judgments.

Baseline: `f2155d84d`. Check the [theory-builder exclusion list](./exclusions.md) before editing. Use baseline paths and line numbers to reconcile decisions after edits. Keep the separate theory-builder rewrite out of this sweep. Do not overwrite concurrent work.

## Results

[Candidate decisions](./decisions.tsv) use one row per flagged passage or separately decided occurrence, not per token. [Ingest coverage](./ingests.tsv) lists all 180 tracked reports with the assessment section and one additional report edited in Limitations. Seven untracked additions explain the original count of 187. They were not edited. A concurrent quote addition in the Dessalles report did not change its assessment.

| Collection | Rewritten | Kept | Deferred |
|---|---:|---:|---:|
| Theory | 1 | 28 | 0 |
| Articles | 0 | 2 | 0 |
| Instructions | 1 | 0 | 0 |
| Sources | 94 | 72 | 0 |
| Tags | 0 | 2 | 1 |
| Reference | 0 | 2 | 0 |
| Analysis instructions | 0 | 1 | 1 |
| **Total** | **96** | **107** | **2** |

The instruction row covers the judgment and its two dependent explanations. Reference counts exclude the maintenance update to the vocabulary record. In 89 ingests, 89 changes were in the assessment, one in Connections Found, one in Limitations and three in descriptions. No source was re-ingested. No change to a heading, field, tag or filename was authorized.

## Reassessment of the three deferred ingests

All three name-paired Markdown snapshots matched the SHA-256 recorded by their reports. These edits clarify existing judgments. They do not add findings or change the source boundaries.

- [General Hill-Climbing](../../sources/general-hill-climbing-the-one-main-loop-in-2115863746426069470.ingest.md), snapshot lines 91–99: distinguish the proposed iteration from both a trace of later use and evidence of benefit. Neither is shown.
- [SwarmWorld](../../sources/swarmworld-stigmergic-technological-evolution.ingest.md), supplement S2.6 and vignette S2 (lines 5932–5943 and 7539–7562): reuse is observed. What the comparisons do not isolate is improvement caused by criticism.
- [Think Before You Act](../../sources/think-before-you-act-popperian-expectations-abstract.ingest.md), abstract line 19: updating causal expectations is proposed. The unresolved reflection question concerns a model of the agent's own operation, not a measured gain. No inference about the uncaptured full paper.

The [theory-building workshop](../theory-building-and-selection-based-learning/README.md) received a copy of the exclusion list. The four ownership questions remain open.

## How to check coverage

Start with the handoff search. For the broader screen, prefilter tracked Markdown for `\blearn(s|ing)?\b` or `theory[ -]build` without case sensitivity. Search theory, articles, notes, instructions, types, tags, reference, agentic systems, analysis instructions and sources. Replace each whitespace character with a space so wrapped sentences match. The first candidate pass used this case-insensitive expression:

```
whether (?:\w+ ){0,5}learns\b|(?:establish\w*|guarantee\w*|evidence of|proof of|demonstrate\w*|settle\w*|prove\w*|shows?) (?:\w+ ){0,3}learning\b|\blearning (?:is |was |remains |has |as |means? |requires? |here |in )?(?:not |un)?(?:establish|demonstrat|shown|prov|improv|better|unsupported)|\blearning[, :*(—-]+(?:in the sense of |meaning |as |an? |the )*(?:improv|better|increase|gain)|\blearns?, in the sense|learning claim\b|\blearn(?:s|ing)?\b.{0,45}\bcapacity for future action
```

Of 384 initial hits, 36 belonged to excluded notes and 180 to historical or generated agentic-systems material (58 table, 108 archived reports and 14 archived reviews). No live agentic-systems prose surfaced in that pass. The separate retained analysis collection is out of scope. The remaining 168 candidates plus 36 additional ingest decisions and one independent review finding make up the table. The broader search is a screen, not proof that every paraphrase was found.

Check `learns` in theory and screen each Learning Claims section for uses of the bare word, especially sentence openings, labels and judgments of a “separate claim”. Search beyond the section for assessments near improvement, capacity and evidence. The baseline has 574 ingest reports containing a search word, not 574 reports read end to end. Compound terms, routine source language, titles and navigation need no individual record unless flagged. The factory notes use “learning” as shorthand for the locally defined factory-level learning, which requires improvement. Keep that local definition; reconsider its shorthand separately if readers confuse it with the general process.

## Decisions for the operator

- **Analysis records:** keep `learning` for now. The field at `kb/agentic-system-analyses/instructions/agentic-analysis-records.md:338` asks about improvement and attribution. Keeping it costs a continuing exception and readers must check the evidence: older records can describe changed behavior under the same label. Compare `abbacusgroup--cortex/memory.md:220` with `agenticnotetaking--arscontexta/epistemic.md:299` under the retained collection. Renaming for future records would require a contract change, a distinction between historical and new records, and checks of readers and examples. A search of Python under `src/commonplace` found no obvious literal consumer of this outcome field. The matrix's learning authority and `trace_learning` have different meanings. Do not migrate those by name.
- **Tags:** no membership change identified. The [exclusion list](./exclusions.md) identifies two explanations to revise with the theory-builder work. That costs a local wording edit, not retagging. Keeping the explanations leaves the old contrast in navigation.

## Method findings and limits

Pinning the baseline separated seven new reports from the commissioned inventory. Classification protected source wording and the narrower factory term. Updating the instruction first prevents new reports from following its old direction; this run did not test whether order affected the edits. The residual pass caught cases on lines already matched for another reason and the MerchantBench description. A section-only pass missed the Popper Connections Found judgment. An occurrence ledger for every compound would have added cost; a section checklist plus locators for decisions was enough to reconcile the edited passages.

Replaying the 88 selected replacements against baseline bytes reproduced all 85 edited reports. Structural validation alone would not have detected a changed quote or an omitted judgment. Validation reported a pre-existing genre warning in `recursive-self-improvement.ingest.md`. The operator requested a fresh read-only check after the first pass. A separate reviewer (session `01a27bab-8cf7-7064-a672-ea0dd6639fe9`) compared 86 changed passages in 83 ingests through `eab786588`, excluding the three reassessments and concurrent work. The reviewer found no clear shift in evidential strength or attribution, but a targeted search caught two overly broad negatives and one missed contrast:

- MemoryLACE and RuleMem: distinguish use of retained material from revising the policy or rules in response to errors. Both were initially marked keep.
- Fences Not Sandboxes: a retained mistake can change behavior too. Contrast mistakes with useful corrections. This report has no Learning Claims section.

The reviewer also suggested clarifying the memory checklist. Its questions already separate behavioral uptake from final outcomes, so it was left unchanged. This check did not cover the later edits or test any contract change. Do not promote the method to an instruction on this evidence alone.

## Closure

Close after accounting for the in-scope uses, reporting exclusions to the other agent, checking remaining wording and recording outstanding decisions in the [learning record](../../reference/vocabulary-collisions/learning.md). The handoff sets the evidence boundaries and reporting requirements.
