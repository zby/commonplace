---
gate_id: semantic/grounding-alignment
name: Grounding alignment
description: 'A citation overstates its support or the note recommends an action without grounding the expected benefit.'
type: types/review-gate.md
lens: semantic
watches: [title, description, body]
staleness: changed
depth: 2
---

## Failure mode

The note cites sources or linked notes as if they ground a claim more directly
or more broadly than they actually do. Or it advises a choice without showing
why that choice serves the intended purpose.

## Test

**Recommendations.** Check every substantive recommendation the author endorses
in the title, description or body, including uncited advice and suggestions
labelled untested. No trait is required. Skip instructions merely quoted or
reported, binding requirements stated as such and proposals solely to
investigate whether an action works.

For each choice, identify the purpose, conditions and expected effect. Include
a comparison or tradeoff only where the advice depends on it. Locate the
explicit supporting claims in the text or linked material. One argument or
worked example can support several steps in any narrative order. Check the
inference from those claims to the action. Evidence of a problem alone leaves
the remedy open. A derivation can justify a consequence. A claim of measured
improvement needs evidence measuring that improvement.

Check the force of the overall advice separately from its individual steps.
If the author says a procedure requires several steps, what establishes that
omitting any one defeats the purpose? If the procedure promises prevention,
what connects detecting the problem to preventing it? Do not demand proof
of necessity for an optional technique or a comparison the author never implies.

Report each distinct gap with the action, the unsupported claim and what
the available support establishes. FAIL for missing material support or an
inference the evidence contradicts. WARN for a plausible but unclear inference
or an acknowledged gap in tentative advice. Marking a suggestion untested
alone cannot close a gap. PASS this part when the grounds justify the advice
at the strength offered or the author gives no advice.

When a recommendation depends on an unresolved factual claim, end the
finding’s `reason` with one research question whose answer could change
the advice. Name the action, the relevant conditions and an observable
outcome. Include the alternative when the claim depends on a comparison.
Use the author’s scope and leave the direction of the result open.

If the given facts already refute the claim, show the contradiction or
counterexample. If the note merely omits a step in a derivation or a source
passage, identify what is missing. In these cases skip the research question.
Keep the verdict based on the support available now.

**Citations.** Apply the following checks independently, including to links
used to support advice. Return the more severe verdict across both checks.

For each material claim or conclusion that the note presents as grounded by a
link, extract the route the note gives: the claim, the cited material, and the
stated or implied inference from that material to the claim.

Linked material is of three kinds, and each is read differently. There is no
reading budget: a conforming note bounds what this gate must open, and a note
that does not conform is the validator's finding, not this gate's.

**Linked library artifacts** — targets under `kb/theory/`, `kb/reference/`,
`kb/instructions/`, `kb/agent-memory-systems/`, or `kb/agentic-systems/`. A
linked note has passed its own grounding review against its own sources; this
gate does not re-ground it. Check representation instead: read the target's
title and opening paragraph and judge whether the claim the note invokes is the
claim the target makes, at the scope the target makes it. When the invoked
claim is an interior concept rather than the title claim, judge the note's
verbatim quotation of the target if it gives one; only otherwise locate the
target's treatment of that concept. A note that cites a linked artifact as
grounding a broader mechanism or wider scope than the target claims is this
gate's finding. Link text that promises what the target does not say belongs to
`sentence/misleading-link-text`, and a sentence identifying this note's concept
with the target's belongs to `sentence/concept-attribution`; do not flag those
here.

**Quoted sources.** When the note quotes a source verbatim — a quoted span
marked as verbatim, paired with a link to that source in the same paragraph —
`commonplace-validate` has already established that the words occur in the
source. Judge the quoted passage on the note's page: does this passage support
this claim, with the qualification the note gives it? Do not open the source to
find support. Open it only when the passage reads as lifted from a qualifying
context, and then only to check that context.

**Unquoted sources.** For a direct link to a tracked
`kb/sources/<slug>.ingest.md` with no paired quotation, use one of these two
routes:

- When the ingest link text does not contain the exact marker `(snapshot
  required)`, read only the ingest's `## Quotes` section as source support.
  Its blockquote bodies may be combined, and their attributions identify
  context, but no paraphrase or analysis elsewhere in
  the ingest supplies support. If the retained extracts do not contain enough
  source material to judge the note's use, return FAIL. Do not silently fall
  back to a local snapshot.
- When the ingest link text contains `(snapshot required)`, derive exactly
  `kb/sources/.snapshots/<slug>.md` from the resolved ingest path. Do not search
  for a substitute. Require that file to exist, require its exact-byte SHA-256
  to equal the ingest's `snapshot_sha256`, and require its frontmatter `source`
  to equal the ingest's canonical `source`. Return FAIL if any requirement is
  unmet. Otherwise read the snapshot and judge the note's use against it. The
  ingest's analysis is still not source support.

A link to a source outside `kb/sources/` that carries evidential weight is
read for its supporting passage; such links should be rare, since untracked
sources require ingest grounding.

A purely adjacent link makes no support claim and passes. For an evidential
use, check attribution vocabulary, source scope, coverage across the whole
note, and every transfer from the source setting to the note's setting. Do not
substitute a better argument, outside evidence, another ingest, or a
reconstruction that merely reaches a similar conclusion.

Return FAIL when material support is absent, a required snapshot is
unavailable or invalid, or the note's inference is incompatible with the
linked material. Return WARN for support that is plausible but whose
qualification, modest scope extension, or transfer is not articulated clearly
enough to verify. Report INFO for plausible but non-load-bearing inferences
that are not airtight.

## Example (fail)

“Use paired cases because they catch more errors than ordinary inspection.”
The study used paired cases to score every answer. It measured no comparison
with inspection. A finding could end with “On the same set of rules, how
many known errors do reviewers catch with paired cases versus ordinary
inspection?”

## Example (pass)

“To check whether speed alone changes a verdict, compare two otherwise
identical cases that differ in speed.” With a fixed deterministic rule, any
difference in verdict on that pair must come from the only changed input.
