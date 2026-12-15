# Learning and improvement: migration inventory

The operator commissioned the [wording migration](../learning-and-improvement-wording-migration.md) on 2026-12-15. Keep the distinction between retained changes to later behavior and improved capacity without changing evidence judgments.

Baseline: `f2155d84d`. Check the [theory-builder exclusion list](./exclusions.md) before editing. Use baseline paths and line numbers to reconcile decisions after edits. Keep the separate theory-builder rewrite out of this sweep. Do not overwrite concurrent work.

## Results

[Candidate decisions](./decisions.tsv) use one row per flagged passage or separately decided occurrence, not per token. [Ingest coverage](./ingests.tsv) lists all 180 tracked reports with the assessment section. Seven untracked additions explain the original count of 187. They were not edited. A concurrent quote addition in the Dessalles report did not change its assessment.

| Collection | Rewritten | Kept | Deferred |
|---|---:|---:|---:|
| Theory | 1 | 28 | 0 |
| Articles | 0 | 2 | 0 |
| Instructions | 1 | 0 | 0 |
| Sources | 88 | 74 | 3 |
| Tags | 0 | 2 | 1 |
| Reference | 0 | 2 | 0 |
| Analysis instructions | 0 | 1 | 1 |
| **Total** | **90** | **109** | **5** |

The instruction row covers the judgment and its two dependent explanations. Reference counts exclude the maintenance update to the vocabulary record. In 85 ingests, 86 changes were in the assessment, one in Connections Found and one in a description. No source was re-ingested. Three ambiguous judgments need evidence review: see the source rows marked `defer`. No change to a heading, field, tag or filename was authorized.

## How to check coverage

Start with the handoff search. For the broader screen, prefilter tracked Markdown for `\blearn(s|ing)?\b` or `theory[ -]build` without case sensitivity. Search theory, articles, notes, instructions, types, tags, reference, agentic systems, analysis instructions and sources. Replace each whitespace character with a space so wrapped sentences match. The first candidate pass used this case-insensitive expression:

```
whether (?:\w+ ){0,5}learns\b|(?:establish\w*|guarantee\w*|evidence of|proof of|demonstrate\w*|settle\w*|prove\w*|shows?) (?:\w+ ){0,3}learning\b|\blearning (?:is |was |remains |has |as |means? |requires? |here |in )?(?:not |un)?(?:establish|demonstrat|shown|prov|improv|better|unsupported)|\blearning[, :*(—-]+(?:in the sense of |meaning |as |an? |the )*(?:improv|better|increase|gain)|\blearns?, in the sense|learning claim\b|\blearn(?:s|ing)?\b.{0,45}\bcapacity for future action
```

Of 384 initial hits, 36 belonged to excluded notes and 180 to historical or generated agentic-systems material (58 table, 108 archived reports and 14 archived reviews). No live agentic-systems prose surfaced in that pass. The separate retained analysis collection is out of scope. The remaining 168 candidates plus 36 additional ingest decisions make up the table. The broader search is a screen, not proof that every paraphrase was found.

Check `learns` in theory and screen each Learning Claims section for uses of the bare word, especially sentence openings, labels and judgments of a “separate claim”. Search beyond the section for assessments near improvement, capacity and evidence. The baseline has 574 ingest reports containing a search word, not 574 reports read end to end. Compound terms, routine source language, titles and navigation need no individual record unless flagged. The factory notes use “learning” as shorthand for the locally defined factory-level learning, which requires improvement. Keep that local definition; reconsider its shorthand separately if readers confuse it with the general process.

## Decisions for the operator

- **Analysis records:** keep `learning` for now. The field at `kb/agentic-system-analyses/instructions/agentic-analysis-records.md:338` asks about improvement and attribution. Keeping it costs a continuing exception and readers must check the evidence: older records can describe changed behavior under the same label. Compare `abbacusgroup--cortex/memory.md:220` with `agenticnotetaking--arscontexta/epistemic.md:299` under the retained collection. Renaming for future records would require a contract change, a distinction between historical and new records, and checks of readers and examples. A search of Python under `src/commonplace` found no obvious literal consumer of this outcome field. The matrix's learning authority and `trace_learning` have different meanings. Do not migrate those by name.
- **Tags:** no membership change identified. The [exclusion list](./exclusions.md) identifies two explanations to revise with the theory-builder work. That costs a local wording edit, not retagging. Keeping the explanations leaves the old contrast in navigation.

## Method findings and limits

Pinning the baseline separated seven new reports from the commissioned inventory. Classification protected source wording and the narrower factory term. Updating the instruction first prevents new reports from following its old direction; this run did not test whether order affected the edits. The residual pass caught cases on lines already matched for another reason and the MerchantBench description. A section-only pass missed the Popper Connections Found judgment. An occurrence ledger for every compound would have added cost; a section checklist plus locators for decisions was enough to reconcile the edited passages.

Replaying the 88 selected replacements against baseline bytes reproduced all 85 edited reports. Structural validation alone would not have detected a changed quote or an omitted judgment. Validation reported a pre-existing genre warning in `recursive-self-improvement.ingest.md`. This was a same-session check, not independent verification. An independent semantic check and the effect of any future contract change remain untested. Do not promote the method to an instruction on this evidence alone.

## Closure

Close after accounting for the in-scope uses, reporting exclusions to the other agent, checking remaining wording and recording outstanding decisions in the [learning record](../../reference/vocabulary-collisions/learning.md). The handoff sets the evidence boundaries and reporting requirements.
