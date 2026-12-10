---
gate_id: accessibility/undefined-terms
name: Undefined Terms
description: Technical term used without inline definition — reader must follow a link or know KB context to understand the sentence.
type: types/review-gate.md
lens: accessibility
watches: [body]
staleness: changed
depth: 3
---

## Failure mode

A technical term or concept is used as if the reader already knows it, with no inline definition or gloss. A link is not a definition — the reader should not have to follow a link to understand the sentence.

## Test

On first encounter of each technical term, ask: does the surrounding sentence define it, paraphrase it, or give enough context to infer its meaning?

Exceptions — do not flag:
- Standard technical, computer-science, and mathematical vocabulary (LLM, context window, prompt, token, API, Boolean, lemma, compositionality, description length, semantics function) unless the note uses the term in a non-standard KB-specific sense.
- Terms whose opacity is already covered by the notation-opacity gate (e.g., "external symbolic state" when the real access barrier is the `K` notation it labels). Do not double-flag the English phrase alongside a notation-opacity finding for the same concept.

Active vocabulary terms declared in `AGENTS.md` are NOT exempt. Authors may know these terms from loaded context, but external readers do not. On first meaningful mention in authored prose, provide both an inline gloss and a link to the definition note. The gloss lets the reader keep reading; the link lets them go deep.

## Example (fail)

"An execution boundary usually creates two different questions"

## Example (fail — active vocabulary without gloss)

"The skill body needs constraining before it ships."

## Example (pass)

"An execution boundary — any point where one LLM call ends and another begins — creates two distinct decisions"

## Example (pass — active vocabulary with gloss and link)

`"The skill body needs [constraining](./definitions/constraining.md) (narrowing the space of valid interpretations it admits) before it ships."`

---

Relevant Notes:

- [Design for the first-time human, except on access cost](../../../theory/design-for-the-first-time-human-except-on-access-cost.md) — rests-on: the gate writes for the reader who has not loaded KB context, which this note argues is the default audience
- [Model-resolved indirection adds interpretation work to LLM execution](../../../theory/model-resolved-indirection-adds-interpretation-work-to-llm-execution.md) — rests-on: a term the reader must resolve by following a link moves interpretation work onto the reader
