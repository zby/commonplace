---
gate_id: compression/marginal-value-redundancy
name: Marginal-value redundancy
description: 'A true, consistent passage consumes space without adding enough marginal value to justify keeping it in its current form.'
type: types/review-gate.md
lens: compression
watches: [body]
staleness: changed
depth: 4
---

## Failure mode

A passage is true and locally coherent, but it does not earn its space. The problem is not falsity or inconsistency; the problem is that the passage consumes context and attention without enough change in what the reader can understand, decide, verify, or do.

This gate catches two kinds of redundancy that quality gates often miss because the passage is defensible in isolation:

- **Intra-note redundancy:** a passage recaps, hedges, or re-explains what the rest of the artifact already establishes.
- **Prior-absorbed exposition:** an extended generic explanation, textbook walkthrough, or catalogue of obvious illustrations that a strong reader or capable model already supplies unaided, without updating the reader's decision beyond the note's specific mechanism, contrast, or local payload.

A reviewer should ask whether the passage earns its space relative to both the rest of the artifact and the intended reader's prior, not whether it is accurate.

Bias this gate toward compression. Agent-written notes tend to accumulate defensible detail, generic background, caveats, and recap paragraphs. A passage should stay only when its current size and placement do work. If one phrase is useful but the passage as a whole is redundant, report WARN and recommend folding the phrase elsewhere.

Do not treat all restatement or familiar knowledge as redundancy:

- A passage may repeat a condition or contrast because its job is to change the reader's stance: closing the argument, marking the decision boundary, or making the consequence memorable. The question is whether the restatement adds uptake, not whether the proposition has appeared before.
- Do **not** strip durable payload merely because a model can recite the general topic when asked. Keep compact activation cues that put a load-bearing premise into focus, preserved search work (a minimal counterexample, boundary case, or discriminating contrast between competing explanations), authoritative local commitments and contracts, unrecoverable local facts or empirical episodes, methodology selection among incompatible competent approaches, registered shared vocabulary, and exposition explicitly required by a non-specialist audience (such as external-facing articles in `kb/articles/`).

## Test

Review the artifact's meaningful chunks at the granularity the text presents them. Do not preserve a chunk merely because it is true, well-written, or contains one useful phrase.

Run the deletion/folding test:

- What would break in the note's stated support route if this chunk disappeared?
- Relative to an informed reader's (or strong model's) prior and the rest of the note, what decision, contrast, boundary, or local fact does this chunk actually update?
- Is the value it adds proportional to the space and attention it takes?
- Could the useful part be folded into nearby prose with less context cost?
- Does the chunk change the reader's takeaway, decision, contrast, or memory of the argument?

Report **WARN** when the chunk should not remain in its current form. This includes chunks that are entirely deletable and chunks where a small useful part should be folded elsewhere.

Report **INFO** only when the reviewer is genuinely unsure whether the chunk is doing necessary reader work.

Report **PASS** when the chunk earns its current form: deleting or folding it would make the artifact harder to use, easier to misread, less grounded, less actionable, or less forceful as an argument.

Do not flag repetition merely because two sentences use similar words. Flag only when the later unit has no additional job. Do not flag deliberate restatement required by the artifact's own argument or workflow unless the restatement is placed where no reader or agent action depends on it.

Conclusions get one extra check before WARN: a conclusion may restate the core condition if it turns the mechanism into a stance, a warning, or an operational bet. Warn only when the conclusion merely repeats earlier text or smuggles in an unsupported stronger claim.

**Defensive redundancy is redundancy, not rigor.** A hedge clause that pre-empts an objection an earlier clause already closes does not earn its place by sounding careful — stacking qualifications against every possible misreading is a legal-drafting habit (defense in depth against an adversarial reader), not this KB's prose contract, which states a claim plainly and lets scrutiny happen through review, not through armoring the prose itself. Flag a clause under this gate when the clause before it already entails it (e.g., "a hypothesis to be tested, not a definitional truth" — being a hypothesis to be tested already means it isn't one), or when a passage's closing restatement adds no admission beyond its own opening.

In the review output, report WARN and INFO findings for the chunks that need attention. Do not emit a PASS finding for every chunk inspected. If the gate passes, write one concise PASS summary for the artifact as a whole. If the gate warns, omit passing chunks unless one non-obvious pass prevents a likely false positive.

## Example (fail)

A note argues throughout that a rule applies only when a verifier is absent. A final `## Scope` section says: "This rule applies where no verifier exists; where a verifier exists, the verifier should decide. Mixed cases sit on a gradient." The gradient phrase is useful, but the standalone section mostly recaps what the note already established. Report WARN and recommend folding the gradient into the earlier mechanism paragraph.

A note writes: "The advantage itself is a hypothesis to be tested against built systems, not a definitional truth." Being a hypothesis to be tested already means it is not a definitional truth; the second clause defends against a misreading the first clause already rules out. Report WARN and recommend cutting the trailing clause.

A theory note argues that passing a requirement check does not validate the requirement against the real objective, then spends three paragraphs cataloguing generic software examples (sorting, parsers, unit-test coverage) that any strong reader already knows before reaching its one KB-specific diagnostic rule. Report WARN and recommend compressing the generic catalogue into one concrete KB example that carries the contrast.

## Example (pass)

A note argues that a rule applies only when a verifier is absent, then a `## Scope` section distinguishes tests, validators, human review, and model self-critique because readers commonly confuse them. The section adds boundary cases and prevents a likely misapplication, so it is not redundant.

A note states its condition in the mechanism paragraph, then returns to it in the conclusion as the practical stance the reader should remember. If the conclusion converts the condition into a clear decision rule or bet, do not flag it merely for restating the condition. Flag only any unsupported strengthening inside the conclusion.

A note includes one short, concrete counterexample showing where a widely known rule breaks down in Commonplace's review pipeline, plus a one-sentence reminder of the general principle it violates. The compact reminder activates the premise and the discriminating counterexample preserves search work a strong reader would not reliably reconstruct unaided; both earn their space.

---

Relevant Notes:

- [Warranted reader update is the objective of substantive writing](../../theory/warranted-reader-update-is-the-objective-of-substantive-writing.md) — rests-on: defines the reader-update objective against the intended reader's prior that prior-absorbed exposition fails
- [Model upgrades obsolete notes by function rather than uniformly](../../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md) — rests-on: separates absorbable generic exposition from durable functions (compact activation cues, preserved search work, local commitments, and local facts) so compression trims padding without stripping durable payload
