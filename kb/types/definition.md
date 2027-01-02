---
type: types/type-spec.md
name: definition
description: Operational vocabulary note that sharpens a term for KB use
schema: ./definition.schema.yaml
---

# Definition

## Authoring Instructions

Use `definition` for KB vocabulary that needs a stable, operational meaning. A definition note is an explication: it replaces a vague, overloaded, or imported term with a sharper term that serves this KB's work.

Definition notes are constraining artifacts for language. They narrow future interpretation, state what a term does and does not cover, and give later notes a stable link target instead of forcing each author to redefine the term locally. Their primary question is vocabulary: when should this word apply?

A definition note is not an operating manual for the technique the term names. It may include brief practical context when that context explains the boundary of the term, but detailed advice about when, whether, or how to perform the technique belongs in an instruction, ADR, workshop, or ordinary note linked from the definition.

## When To Create One

Create a definition note when the KB needs a low-cost canonical gloss that also narrows interpretation. The economic test is context cost: if the best existing target is too long, too argumentative, or too multi-purpose to load just to understand the term, split out a definition and link the developed artifact for the argument, mechanism, or procedure.

A separate definition is especially justified when the term appears across multiple workflows or notes, when misuse is plausible, or when nearby concepts need a stable boundary. Do not create one merely because the term is important; ordinary notes can serve as glossary targets while they remain cheap and focused enough for that job.

The type is structural, not a collection assignment. Put vocabulary whose
intended contribution supports transferable theory in `kb/theory/definitions/`.
Put vocabulary constituted by a Commonplace selection, contract, or
implemented classification in `kb/reference/definitions/`. Apply the target
collection's contribution test before this type's authoring guidance.

## Explication Frame

Use Carnap's explication criteria pragmatically:

- Start from the explicandum: the ordinary, overloaded, or borrowed term that needs sharpening.
- State the explicatum: the technical meaning this KB will use.
- Preserve enough similarity that existing usage remains recognizable.
- Increase exactness by naming boundaries, exclusions, and misuse cases.
- Increase fruitfulness by showing what workflows, notes, or decisions the term enables.
- Keep the definition as simple as the operational purpose allows.

## Definition Body

A good definition note should answer:

- What problem does this term solve for the KB?
- When should authors use this term?
- What does the term include here?
- What nearby meanings are excluded?
- What would count as misuse of the term, not merely misuse of the underlying technique?
- Which workflows, review gates, or recurring arguments depend on this meaning?

## Writing Constraints

- Do not write a philosophical survey unless the survey changes how agents should use the term.
- Do not define ordinary terms that are already unambiguous in context or already have a cheap, focused glossary target.
- Prefer short operational contrasts over exhaustive taxonomies.
- When you write or revise a definition and some case could fall under both it and another definition, state the relation: one contains the other, they overlap, or the relation is undecided. Name a case on each side where you can. Record an undecided relation in both definitions and in the [vocabulary unification ledger](../reference/vocabulary-unification-ledger.md). Sharing a broader word such as "system" does not by itself call for this.
- Use examples only when they sharpen future usage.
- Keep technique guidance subordinate to term guidance. If a section mainly says when or how to perform an operation, move it to an instruction, ADR, workshop, or ordinary note and link it.

## A Bias To Correct When Revising

An agent revising a definition tends to answer each objection by adding something: a clause, a condition, an exclusion, or a distinction. Each addition has a local reason, so nothing weighs it against the definition as a whole. Reviewing agents share the tendency, so more rounds of review strengthen it. The definition becomes longer and narrower than its purpose needs.

Correct for this. When an objection arrives, give leaving the definition unchanged, making it more general, and removing a condition the same consideration as adding to it. Not every objection deserves an answer in the text.

## Words A Definition Fixes

A definition fixes more than its own term. Its defining sentence uses a broader word in a particular sense, and later notes read that broader word with the new sense. The definition of selection-based learning, since renamed generate-and-test learning, is an example. Its term was a compound and collided with nothing. Its defining sentence fixed "learning" as a process, while about forty earlier notes wrote "learns" for an improved outcome. A check of the term alone found nothing, and the conflict surfaced three weeks later.

Before adopting a definition, or changing the sense of one that other notes depend on:

1. List the words it fixes: the term, the broader word in its defining sentence, and any ordinary word the body gives a stated sense.
2. Search the library for each word with `rg` and read enough hits to see whether an existing use carries a different sense that a claim depends on. Record the search pattern and the count in the workshop or the commit message.
3. For each conflicting use, either rewrite it or add an entry to the [vocabulary collision ledger](../reference/vocabulary-collision-ledger.md) that keeps both senses and says when to reconsider. When the rewrite is too large for the same change, add the ledger entry now and leave a handoff for the rewrite.

Carry a technical sense on a compound of two or more words where you can, because an exact-string search then finds its uses. A definition should avoid fixing the sense of a bare common word. Where it must, as with "learning", give the bare word a ledger record that states the exception and the reason.

A search that finds no conflict is a result: record it. This check concerns words whose misreading would change a claim. Ordinary variation in wording needs no entry.

## Frontmatter

| Field | Required | Use |
|---|---:|---|
| `description` | Yes | Retrieval description naming the term and the operational meaning this KB assigns it. |
| `type` | Yes | `types/definition.md`. |
| `tags` | No | Navigation tags for the concept area the term belongs to. |
| `user-verified` | No | Optional explicit human attestation; may only be `true` and must be removed after substantive edits. |
| `connected` | No | Date of an attested decision about what to incorporate from a connect report. |

## Connect report incorporation

`connected: "YYYY-MM-DD"` records the date an agent or operator reviewed a connect report for this artifact and decided what to incorporate, even if they added nothing. Omission means only that no incorporation date is attested. The mark does not establish that connections are current, and validation does not tie it to a report.

Leave the field unset on creation. Report generation and a reverse link added to a neighbor do not warrant stamping the source or neighbor, respectively. Preserve the mark on local or claim-preserving edits, including ordinary simplification passes. Remove it on major scope changes or ground-up rewrites.

## Template

```markdown
---
description: Definition -- {term} means {operational meaning and why it matters}
type: types/definition.md
tags: []
---

# {Term}

{One-paragraph operational definition. Name the sharpened meaning and why this KB needs it.}

## Scope

{When to use this term in this KB; what cases fall inside the term.}

## Exclusions

{Nearby meanings, ordinary uses, or misleading analogies that this term does not cover.}

## Misuse Cases

- {A plausible wrong use of the term and why it is wrong. Do not list merely bad uses of the technique.}

---

Relevant Notes:

- [{related definition or note}](./related-note.md) -- {boundary or dependency}
```
