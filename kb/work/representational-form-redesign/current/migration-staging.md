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

The term is kept and still names the notation, so most files that use a form label only to say what an artifact is written in stay valid. That is not guaranteed label by label. The currently adopted definition assigns form relative to a consumption path, so it can record a prompt under an adopted model package as `symbolic`. The candidate records the same prompt as `natural-language`. Before asserting that the analysis records, the frozen reviews, the schema and the code are compatible, check the layer named by the record (for example JSON text versus its encoded tensor) and look for labels that only the path-relative rule licenses. Do not recover a supposed role for raw bytes from the label alone. Historical records can keep their wording. Where records from the two definitions are compared, name the definition each was written under.

## Stage 1: define and adopt

- Rewrite `representational-form.md` as a short definition: the notation an operative part is written in, with the three forms. State that the three are the common cases and not an exhaustive classification. Move the governing reference to its own home, because it is currently defined inside that file.
- Adopt the definition of decomposition class, with an ADR that supersedes or amends ADR 124. Keep the restricted-decoder example in the definition.
- Adopt [recursive decomposition](../../../theory/definitions/recursive-decomposition.md) as its own definition beside the other three.
- Add two rows to the `AGENTS.md` vocabulary table: *decomposition class (exact, idealized, opaque)*, and *recursive decomposition, atom*. Keep *representational form* there with its new definition. *Governing reference* is not registered at first (operator, 2026-12-09). The vocabulary collision ledger has no entry for "exact", "idealized" or "opaque" (checked 2026-12-09).
- Change the adopted codification definition and the analysis-record instructions in this stage. Both state the old rule in the present tense: the first says adopting a model package codifies, and the second says form classifies encoding and consumption.
- Promote the two claim-note candidates listed under Supporting notes to `kb/theory/` in this stage. The decomposition class definition links to both, so update all three notes' links together.
- Move the definitions and the claim notes with `commonplace-relocate-note`, not a raw move, so their relative links are rewritten for the new depth. Commit each relocation alone.
- Check the direct dependencies and their links in the same change. The adopted [addressable theory](../../../theory/definitions/addressable-theory.md) definition calls a prompt under an adopted package symbolic, which the candidate does not.

- Before adoption, two ingests can test the wording independently. Translation validation (Pnueli, Siegel and Singerman) tests what ties a source to a binary. Statecharts (Harel) tests when a diagram is a formal notation.

## Stage 2: move the predictions

- Find the notes that draw a conclusion from a form label, such as "it is symbolic, so it can be inspected". Identify the rules and evidence that support each prediction under the named consumer. Separate observed outcomes from deductions. State the domain of the rule: a proof can settle just one input exactly; a decoder constraint can survive a prompt edit that leaves the constraint in force. Do not infer either kind of guarantee from a successful run. Report the resulting class for the question and budget. If an idealized answer is warranted but an affordable exact route remains unchecked, report that partial result rather than assigning a final class.
- Start with the definitions that depend on the term: codification, constraining and addressable theory.
- Notes that draw no prediction from the label need no change.

This stage changes content, not only wording. It is a few dozen files, mostly in `kb/theory/`.

## Optional later step: record the class in analyses

The analysis method could record a decomposition class beside the representational form. That needs a default consumer, question and budget for the method. Nothing requires it, and retained records stay as written.

## Supporting notes

Two claim notes move with the definitions in stage 1:

- [Sound abstractions withhold answers while idealizations accept bounded errors](../../../theory/sound-abstractions-withhold-answers-while-idealizations-accept-errors.md) and [probe decodability does not establish a causal part in weights](../../../theory/probe-decodability-does-not-establish-a-causal-part-in-weights.md) are claim-note candidates for `kb/theory/`.

## Status

Option E has not been adopted. The [checked-source example](../../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md#checked-source-for-a-stripped-binary) and the [composed-prompt example](../../../theory/english-can-approximate-a-model-defined-prompt-language.md) do not depend on adoption. The files in this directory state the selected design. In the workshop root, `considered-solutions.md` records how Option E was reached. Keep `consequences.md` until its file inventory has been checked against the stage-2 workload. The ADR draft for Option E is [adr-draft.md](../../../reference/adr/146-separate-representational-form-from-decomposition-class.md) in this directory. A review on 2026-12-09 (run record `kb/workflow-state/data/current/sub-worker/e759b2efe74749d7a9e3c371e9b953f3`) judged the design ready for one and named three points the ADR must settle: the class-selection rule, the evidence a proxy needs, and the clerk case where only the executor changes. The definitions in this directory now state all three.
