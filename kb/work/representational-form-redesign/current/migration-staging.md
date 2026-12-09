# Staging the move to decomposition class

The operator selected Option E on 2026-12-09 ([considered solutions](../considered-solutions.md)). A prediction comes from rules warranted for the artifact under its consumer. The [decomposition class](../../../theory/definitions/decomposition-class.md) reports whether those rules settle the question exactly, answer within tolerance, or yield neither answer within the inspector's budget.

*Representational form* is kept. Notation identifies what can be edited directly and suggests units to inspect. To assign a class, identify what the inspector can derive from those units or other warranted rules for the case. An earlier version of this plan retired the term. The operator reversed that the same day.

This file replaces the single coordinated migration that [consequences.md](../consequences.md) plans for Option D. That file is kept as history and is not revised for Option E. Its inventory of affected notes is still a useful starting list for stage 2.

## The size

Counted on 2026-12-09 with `rg -l -i`, outside `kb/work/`:

| Where | Files that use "representational form" | What it is |
|---|---|---|
| `kb/agentic-system-analyses/` | 515 | A "Representational form:" statement in retained analysis records |
| `kb/agent-memory-systems/` | 170 | The same labels in frozen older reviews |
| `kb/theory/` | 88 | Claims and definitions that use the term |
| `kb/sources/`, `kb/reports/`, `kb/agentic-systems/` | 170 | Ingests, reports and comparisons |
| Other collections | about 20 | Tags, reference, articles, notes, types |
| Code, schemas, instructions and tests | about 17 | Includes `src/commonplace/lib/systems_matrix.py`, the memory-profile schema, the analysis job instructions, and tests |

The term is kept and still names the notation, so most files that use a form label only to say what an artifact is written in stay valid. That is not guaranteed label by label. ADR 124 assigned form relative to a consumption path, so records made under it can label a prompt under an adopted model package as `symbolic`. ADR 146 records the same prompt as `natural-language`. Before asserting that the analysis records, the frozen reviews, the schema and the code are compatible, check the layer named by the record (for example JSON text versus its encoded tensor) and look for labels that only the path-relative rule licenses. Do not recover a supposed role for raw bytes from the label alone. Historical records can keep their wording. Where records from the two definitions are compared, name the definition each was written under.

## Stage 1: adopted

[ADR 146](../../../reference/adr/146-separate-representational-form-from-decomposition-class.md) supersedes ADR 124. Authors use the four definitions in `kb/theory/definitions/`; the root vocabulary links form, recursive decomposition and decomposition class. Codification requires rewriting the decision for mechanical execution. The analysis-record instructions retain the existing form labels and require the analyst to name the layer. Neither the schema nor the verdict is inferred from notation.

### Stage 1 consumer checks

- ADR 146 and the registered definitions govern author judgment. The root vocabulary, analysis-record instruction, memory-profile field description and method-maintenance instruction now distinguish notation from consumer behavior. A scan for the former “encoding and consumption” and “localized units and fixed consumer rules” formulations found no remaining hits in the analysis types and instructions.
- The matrix reader and memory-profile contract still consume the same three field values. Neither a new field nor a new inferred verdict is emitted, so no schema conversion, fixture migration or new validator is needed. Context, not a string substitution, decides whether a historical label still applies.
- Published links use redirects; the existing theory URL for representational form is unchanged. Review hashes and run paths witness earlier texts: 1,821 local review-state files referenced the three old workshop definition paths at adoption. Do not repin those runs as reviews of the adopted text. Obtain fresh reviews at the durable paths when needed.
- Fresh init and refresh were probed in a temporary project. The installed library pointers passed `commonplace-init --check` and the generated notes collection validated. Init does not rewrite a consumer's authored notes. Clones receive the rules and redirects through Git; retained analysis records are not regenerated.

## Stage 2: move the predictions

- Find the notes that draw a conclusion from a form label, such as "it is symbolic, so it can be inspected". Identify the rules and evidence that support each prediction under the named consumer. Separate observed outcomes from deductions. State the domain of the rule: a proof can settle just one input exactly; a decoder constraint can survive a prompt edit that leaves the constraint in force. Do not infer either kind of guarantee from a successful run. Report the resulting class for the question and budget. If an idealized answer is warranted but an affordable exact route remains unchecked, report that partial result rather than assigning a final class.
- Start with the definitions that depend on the term: codification, constraining and addressable theory.
- Notes that draw no prediction from the label need no change.

This stage changes content, not only wording. It is a few dozen files, mostly in `kb/theory/`.

## Optional later step: record the class in analyses

The analysis method could record a decomposition class beside the representational form. That needs a default consumer, question and budget for the method. Nothing requires it, and retained records stay as written.

## Supporting notes

The two supporting claims are now in theory:

- [Sound abstractions withhold answers while idealizations accept bounded errors](../../../theory/sound-abstractions-withhold-answers-while-idealizations-accept-errors.md) and [probe decodability does not establish a causal part in weights](../../../theory/probe-decodability-does-not-establish-a-causal-part-in-weights.md) give the evidence for the grade and model-inspection boundaries.

## Status

Stages 1 and 2 are complete. The [artifact-analysis guide](../../../theory/axes-of-artifact-analysis.md) now records notation separately from the evidence for a prediction. The [prompt diagnosis](../../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) keeps both failure accounts without treating adoption as codification. The [inspection note](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md) distinguishes a checked rule from an observed output. Retained records were not reclassified. No analysis field was added; workshop cleanup is separate.
