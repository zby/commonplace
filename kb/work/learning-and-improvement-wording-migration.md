# Handoff: migrate "learns" where it means "improves"

Posed 2026-12-15 by the operator. Written by an agent (Claude Fable 5.2) as a handoff; nothing below has been started.

## What this is for

The library uses "learning" in two senses. The operator has decided which one is registered:

- **Learning** names the process: a retained change that alters what a system does on later occasions.
- **Improvement** names the outcome: the change made later work better.

The decision is recorded in the vocabulary row of `AGENTS.md` and in [the learning record](../reference/vocabulary-collisions/learning.md). New writing is already bound by it. Older notes still write "learns" for the outcome, as in "whether a theory builder learns". Read with the registered sense, those sentences say something false: a persistent theory builder does learn, and what stays open is whether it improves.

**Done means:** each outcome use in scope is rewritten, deliberately kept, or deferred with a reason. The ingest instruction applies the distinction to future reports. The learning record says what remains, including work assigned separately.

A partial result is useful. The theory notes and articles matter most, because the research program is stated there. Report what was covered and what was not.

## Boundaries that hold whatever route is taken

- **Do not change what a claim asserts.** The design choice behind the old sentences is sound: neither definition has a success condition. Only the word for the open question changes. "Membership does not establish learning" becomes "membership does not establish improvement".
- **Classify before replacing.** No bulk substitution. Many uses of "learn" are already in the process sense or are ordinary English.
- **Preserve source usage.** Leave snapshots, capture metadata, quotations, Simon's definition and attributed source claims unchanged. Commonplace's own judgments in ingest reports are in scope.
- **Leave compound terms alone.** "Selection-based learning", "reinforcement learning", "self-improving system" and the tag `learning-theory` keep their registered meaning.
- **Schema and field names are the operator's decision.** See tasks two and three. Do not rename a field or a section heading on your own authority.
- **Retained analysis records are historical.** Do not edit the 131 retained files to change wording.

## Exclusions for the separate theory-builder rewrite

Another agent owns the theory-builder rewrite. Do not edit or rename these files:

- `kb/theory/definitions/theory-builder.md`
- `kb/theory/definitions/theory-builder-checks.md`
- `kb/theory/commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md`
- `kb/articles/testing-whether-a-theory-builder-learns.md`

Also exclude related notes and articles whose argument depends on what counts as a theory builder, how theory building relates to selection-based learning, or how to test the theory-builder research program. Search for these before editing. A tag, link, passing mention or routine ingest comparison alone does not establish that dependency. If ownership is unclear, leave the file untouched and flag it for coordination.

Report every exclusion by path and reason, including the four above. Keep this list separate from deferred wording decisions so the other agent can see what remains.

## Task one: the wording sweep

A first search on revision `e9c83e821` used this pattern, case-insensitive:

```
whether (it|the system|the builder|a builder|either|any of the three|the arrangement) learns|does not (establish|guarantee|settle) (that .{0,30})?learn|learns?, in the sense of improv|learning, in the sense of improv|establish(es)? learning|learning is not established|tests whether it learns|evidence of learning|learning claim
```

| Location | Files | Hits |
|---|---|---|
| `kb/theory/` | 16 | 27 |
| `kb/agentic-systems/` | 32 | 57 |
| `kb/articles/` | 2 | 3 |
| `kb/instructions/` | 2 | 5 |
| `kb/tags/` | 1 | 1 |
| `kb/agentic-system-analyses/retained/` | 131 | 137 |

The pattern is narrow and includes "learning claim", which is often a source-side use to keep. Treat the counts as a starting inventory. A wider search for `\blearns?\b` and `learning` near "capacity", "establish" and "improv" will find more.

Use the six sentences listed as "Survives" in [the substitution test](./theory-building-and-selection-based-learning/substitution-test.md) as leads. Check the exclusion boundary before deciding whether any need edits.

**Suggested route.** The vocabulary-governance workshop holds [a migration method candidate](./vocabulary-governance/terminology-migration-method-candidate.md) that asks to be tested on the next vocabulary shift. This is a small case for it. Read it first and record, as it asks, which of its steps exposed a real error and which only added cost. Another route to the same end state is acceptable if the classification stays inspectable.

Commit the sweep as one or a few commits whose message says how many uses were rewritten, kept and deferred. Validate each edited artifact with `commonplace-validate`.

## Task two: existing ingests and the instruction for future reports

Update `kb/instructions/assess-learning-claims-during-ingest.md` so writers distinguish a retained change that alters later behavior from evidence of improved capacity for future action. Keep the section `Learning Claims (our opinion)` and `learning_claims: true` unchanged.

Review all such sections (187 reports at the initial count). Also search across `kb/sources/**/*.ingest.md` for Commonplace judgments outside that section, including reports without it. Classify by whose claim it is, not by section alone.

For example, in Commonplace's own assessment, "Learning, meaning improved capacity for future action, is not established" becomes "Improved capacity for future action is not established." This says nothing about whether behavior changed. Preserve the strength of the original judgment. If the wording cannot be settled without reassessing the evidence, defer it with a reason rather than re-ingesting the source.

Commit the ingest batch separately. Report how many reports were reviewed and changed, alongside the counts of uses.

## Task three: consumers beyond prose

For each of these two consumers, give the operator a recommendation, not an edit.

1. **The analysis record schema.** `kb/agentic-system-analyses/instructions/agentic-analysis-records.md` defines a `learning` field as "improved capacity for future action, assessment boundary, improvement evidence and attribution evidence". The field name carries the outcome sense, and retained records use it. Options: keep the name and let the learning record note it as a retained use, or rename the field under [the contract-change procedure](../instructions/change-a-contract-that-several-consumers-read.md). State the cost of each. A cost that would change the choice should be reported even if the rename looks clean.
2. **Tag heads.** One hit in `kb/tags/`. Check whether any tag's inclusion condition depends on the outcome sense.

If no change is needed, say why.

## What to bring back

- Counts of uses rewritten, kept and deferred, by collection.
- A separate list of all notes excluded for the theory-builder rewrite, with each path and reason. Flag uncertain ownership.
- Ingest coverage, the instruction change, and recommendations for the analysis schema and tag heads, with costs.
- An updated "Why these uses are retained" and "When to reconsider" in the learning record, or a note that the ledger entry can be reduced to the ordinary verb and source usage.
- For the method candidate: which steps earned their cost.

Stop and ask the operator before renaming a schema field, a section heading, a tag or a file.

## Related

- [Theory building and selection-based learning](./theory-building-and-selection-based-learning/README.md) — the workshop where the collision was found; its `reading.md` holds the evidence.
- A general rule was proposed in conversation and not adopted: when a load-bearing definition gives an existing word a new sense, search for the old sense at adoption time. It is outside this handoff.
