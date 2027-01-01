---
gate_id: semantic/unanswered-first-objection
name: Unanswered first objection
description: "A section's main claim leaves the first counter-question a sceptical addressed reader would ask neither answered nor acknowledged."
type: types/review-gate.md
lens: semantic
watches: [body]
staleness: changed
reading-scope: linked-files
depth: 4
---

## Failure mode

A section advances a main claim, design recommendation, or trade-off, and
leaves untouched the single most immediate counter-question a sceptical
reader in the intended audience would ask from the text's own terms. The
reader is left wondering whether the author noticed the obvious failure
case, cost, or counterexample. The text does not need to defeat every
objection, but passing over the first one in silence undermines trust in
the section's claim.

## Test

Read the body once, in order, as a sceptical but fair reader in the
artifact's intended audience. For each section that makes a substantive
claim or recommendation (skipping pure background, definitions, or
summaries):

1. **Name the first counter-question.** State in one sentence the single
   most immediate objection or failure case that arises directly from the
   section's own claim, mechanism, or example—not an unrelated topic or a
   broad research wish-list.
2. **Check whether the artifact already handles it.** Look in the same
   section, in a `## Scope` / `## Caveats` / `## Open Questions` section,
   or in an explicitly linked note whose link text signals the caveat.
   Passing requires only that the text either answers the objection or
   explicitly acknowledges it as open or out of scope.
3. **Apply the length rule before reporting.** A finding must request the
   shortest sufficient fix—at most one or two sentences—and must prefer
   **"acknowledge as open / out of scope"** over asking the author to
   draft a new argument, subsection, or example. Ask for a substantive
   answer only when acknowledging the objection as open would collapse the
   section's central claim.

Do not report secondary edge cases, objections already acknowledged in
`## Scope` or `## Open Questions`, or objections that merely ask the note
to cover a different topic. Do not report missing evidence for an already
acknowledged claim (`semantic/unwarranted-scope`) or missing steps between
two adjacent sentences (`prose/unsupplied-step`).

Report **WARN** only for a clear, first-order unanswered objection (at most
one per section, and prefer reporting only the sharpest one or two across
the whole document). Quote the claim, state the counter-question in one
sentence, and state the shortest fix (defaulting to a one-sentence
acknowledgment).

Report **PASS** if every section's main claim either answers its first
obvious objection or acknowledges it as open or out of scope.

## Example (fail)

"Replacing nightly full test runs with diff-triggered tests cuts CI bills
by 80% and gives developers feedback in three minutes instead of two
hours. Teams with large repositories should adopt diff-triggered testing
as their default merge gate."

WARN: Claim recommends diff-triggered tests as the default merge gate.
First counter-question: "What catches regressions when a shared library,
compiler flag, or configuration file changes without modifying a service's
own source files?" Shortest fix: acknowledge in one sentence that shared
dependencies and config changes still require a fallback full run or
dependency-graph tracking (or note this as an open boundary).

## Example (pass)

"Replacing nightly full test runs with diff-triggered tests cuts CI bills
by 80% and gives developers feedback in three minutes instead of two
hours. Because diff triggers miss regressions from shared libraries or
build-configuration changes, teams still need a slower fallback run for
those files; for ordinary service edits, diff-triggered tests can serve as
the default merge gate."
