---
description: "Plan for the KB-wide rename: check Ashby's terminology, preserve the inspection and addressability distinctions, relocate the definition, and audit uses that really require recursion."
type: types/note.md
---

# Rename recursive decomposition to system decomposition

The operator chose the terminology in the [decomposition and search workshop](./README.md) and authorized implementation after Fable’s review. Change the name of the account of a whole system. Keep *recursive* for what an investigator does when opening a component and applying the same analysis inside it. A single level of composition must be enough.

## 1. Settle the wording before moving files

Start from the workshop proposal as revised after review. Test this opening against the cases below:

> A **system decomposition** describes a system as a composition of components. It gives a rule for each component and states how the components are **coupled**: what each takes from the others and how that is determined. A machine receives inputs; a step in an argument takes premises. An **atom** is a component whose rule the account takes as given. One atom with no internal coupling described is the limiting case.
>
> The rules and coupling may settle only some properties of the whole. Whether the rules and coupling describe the actual system, and how closely, requires evidence.

- Check the proposed borrowing against [Ashby's *An Introduction to Cybernetics*](../../sources/ashby-introduction-to-cybernetics-1956.ingest.md), §§4/6–4/10 and 4/14. For §4/10 check what knowing the components alone leaves undetermined. The retained quotes do not yet cover the construction. Run `cp-skill-ground` before relying on a snapshot route; report any quotes added. Follow the [source guard](../../instructions/guard-named-source-dependencies.md) before publishing. The local snapshot hash matched the ingest at planning time. Check the input and output boundaries, whether each affected machine admits the required inputs, whether its rule survives coupling, and the common time scale in the example. Show both one-way coupling and a feedback pair. Contrast *reducibility* (functional independence) with the general case. Do not equate an input parameter in this account with a trainable weight.
- Attribute the account of coupling, not the name *system decomposition*, to Ashby. Mark the pipeline and the extension to arguments and proofs as Commonplace's: say which conclusions supply premises to which steps. Do not claim that a proof is a physical machine. Use *coupling* and *reducibility* locally; no new vocabulary entries are needed for this rename.
- Keep **atom** relative to the account. Preserve the existing single-atom convention explicitly as the limiting case with no internal coupling described. Check that a certified whole-system rule can still count without exposing the proof. If that convention or the proof case cannot be retained, settle the scope change with the operator before relocation.
- Keep the sorting pipeline. State the coupling: the next stage receives the preceding stage's output unchanged. Permutation guarantees then settle record preservation, not tie order. Opening one sorter to explain its guarantee illustrates recursion. Adding an instrument instead describes a larger system; it need not open the sorter.

Do not promote the workshop's conjectures about search costs, independent edits, smaller parts or safe transitions. A list of weights, roles or commits alone does not supply component rules and coupling. Test two calls with different roles but shared model weights: separate roles need not be separately adjustable.

## 2. Inventory and relocate once

Before adding this plan, a case-insensitive search found 31 KB files (12 theory, 10 sources, 7 work, 2 reference), plus `AGENTS.md` and three review-fixture files. The relocation preview listed 22 Markdown paths, including both `AGENTS.md` and its symlink `CLAUDE.md`, plus a ProperDocs redirect. These are different inventories: relocation targets links, not every use of a term.

```sh
rg --hidden -g '!.git' -n -i -U 'recursive(?:\s+|[-_])decomposition|system(?:\s+|[-_])decomposition' .
rg -n -i 'single.atom|idealized decomposition|exact decomposition|decompos(e|ing).*recursively|recursively decompos' kb
commonplace-relocate-note kb/theory/definitions/recursive-decomposition.md 'System decomposition'
```

Refresh the inventory at execution. Include headings, descriptions, anchors, bare paths, old aliases and uses split across lines. Inspect related uses of bare *decomposition* in the affected notes, not just linked occurrences. Check Git status against the preview: this workshop and the Reiter ingest had pending changes at planning time. Require a clean baseline for every relocation target before applying the move. Have the owner commit overlapping workshop work first, or isolate the migration in a clean worktree and reconcile outstanding links before integration. Do not bundle unrelated work into the move. Reiter needs a prose check, not relocation.

When authorized, repeat the relocation command with `--apply`. Check the redirect in `properdocs.yml`, the `#grade` fragment and the symlink. Commit only the relocation tool's output before editing prose. Use the destination collection and type contracts and `cp-skill-edit` for the following passes.

## 3. Change the definition and its direct dependents together

1. In `kb/theory/definitions/system-decomposition.md`, update the title, description, opening, examples, exclusions and source attribution. Preserve the distinction between unverified proposals and exact or idealized accounts. Keep origin, warrant and inspection cost separate. In Misuse Cases distinguish opening a component recursively from splitting tasks recursively.
2. Replace the vocabulary row in `AGENTS.md` with **System decomposition, atom**, sorted under S. Edit only the symlink target. Register no second name for the recursive case. Bare *decomposition* stays ordinary language unless clearly short for the compound.
3. In [decomposition-based answerability](../../theory/definitions/decomposition-based-answerability.md), change the input term, not the verdicts. An exact account can still leave the question opaque within budget. Neither nesting nor a minimum number of components is a prerequisite.
4. In [addressable theory](../../theory/definitions/addressable-theory.md), say the text supplies **commitments that can serve as parts**, not necessarily a complete system decomposition. Retain the `defined-in` dependency for *atom*. An undivided commitment suffices as the single atom. Finer addressability comes from separately stated commitments, even if the account of their coupling is missing. Test with two separately criticizable clauses whose joint effect is unknown. Align the [candidate unification record](../../reference/vocabulary-unifications/addressability-and-block-and-interface-decomposition.md) without deciding its open question about interfaces.

## 4. Classify remaining uses by what the sentence needs

| Test | Action and examples |
|---|---|
| Does the new phrase already occur? | Check the deployed-system heading and the Socratic Agents, Pearl hierarchy and agent evaluation ingests. If the meaning is division of work or choice of variables, say that instead. Preserve recorded research judgments. |
| Would the claim still hold with just one layer of parts? | Use *system decomposition* for the technical account. Check explanatory reach, the probe, reusable rules, interpreter comparison, Reiter and mechanistic interpretability discussions. Keep more specific labels like *atom* or *idealized decomposition* when only the link target changes. |
| Does the inference actually cross levels? | Name the additional step: “apply the system decomposition recursively” or “open that component”. Check empirical regularities and the workshop's debugging example. Reasoning backward across one interface is not itself recursion. |
| Is the author dividing work, not accounting for behavior? | Keep ordinary wording or specify *recursive task splitting*. Check bounded-context scheduling, the host-language scheduler, context scoping, the decomposability question, ConvexBench and delegation. Do not relabel bisection over version history as system decomposition. |
| Is this Commonplace commentary on a source? | Update live comparisons, link labels, proposed destinations and literal paths that still direct readers. Inspect `occasion:` separately: preserve historical prompts as recorded. Do not alter source quotations, including the λ-RLM passage, or snapshots. |
| Is the wording evidence of an earlier state? | Preserve superseded ADR 146's decision language, workflow-owned run records and histories, copied research packets and the frozen `tests/review-gates/` note, labels and README. Repair navigational links without rewriting history. Keep redirect keys intact. |

Update live workshop summaries, including the parallel vocabulary cleanup. Replace the interim registration notice in this workshop's README with the adopted definition. Retain the open search questions. Do not change analysis schemas, re-ingest sources or rename unrelated concepts such as fixed decomposition or near-decomposability.

## 5. Acceptance checks

- Rerun both searches. Account for each remaining old spelling by file and reason in the completion report. No live definition link, instruction or current technical gloss should teach the old name. Check non-link paths separately from Markdown links.
- Read the definition and both dependent definitions in both directions. Check the flat pipeline, nested sorter, feedback pair, single certified rule and addressable clauses. None should acquire an extra requirement of independence, editability, affordability or recursion.
- Run `commonplace-validate` on every changed KB artifact. Verify the old published address redirects to the new page, internal fragments resolve, and `CLAUDE.md` still points to `AGENTS.md`. Review the diff for preserved quotations and fixtures. Run affected tests if fixture inputs changed.
- Close the migration separately from the research inquiry. Remove this plan once the live definition and dependents carry the decision; keep the workshop open for its own stopping condition.
