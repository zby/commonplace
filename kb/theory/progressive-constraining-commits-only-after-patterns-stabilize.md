---
description: "Progressive extraction uses repeated behavior to identify stable candidates, then checks the extracted rule against the applicable requirement before committing it."
type: types/note.md
traits: [title-as-claim]
tags: [learning-theory, computational-model, constraining]
---

# Progressive constraining commits only after patterns stabilize

LLMs can generate code from a spec — spec in, code out. Generation alone does not establish the guarantees expected of a conformant compilation. The LLM produces one candidate implementation and may make choices the spec leaves unsettled. The output is a candidate [program refinement](./definitions/program-refinement.md), not evidence of conformance. Judging it requires an applicable interpretation of the spec; disputed permission boundaries must be settled or reported. The [two accounts of prompting](./prompting-changes-failure-diagnosis-with-the-semantic-reference.md) distinguish these questions.

Adopting the generated code immediately commits to the candidate before checking it. That is **one-shot [constraining](./definitions/constraining.md)** if the adoption excludes previously valid choices or settles a disputed boundary. Producing code alone does not make it authoritative. If the code leaves permission and preference unchanged, adoption changes how the operation runs rather than constraining it.

The alternative is **progressive extraction**. Observe the LLM across runs to find stable patterns, then check the extracted rule against the applicable requirement before adopting it. Leave unresolved cases with an explicit route for judgment or clarification. The extraction is **progressive constraining** when adoption narrows or ranks valid choices, or settles a disputed boundary.

Constructed example: a file-renaming agent consistently lowercases names and replaces spaces with underscores. That stability identifies a candidate `sanitize_filename()` rule; it does not establish permission to lowercase. If the contract requires preserving case, the stable behavior is a violation. If it only asks for “clean names,” whether case changes are allowed may need clarification. Once the policy is settled, check the extracted function against it, including collision cases such as `Report` and `report`. A case such as “is '2024-03' a date or a version?” can still require judgment.

The two modes trade off differently:

- **One-shot** commits immediately. The artifact fixes the generated choices without establishing that they match the requirement. A wide or disputed permission boundary increases what must be checked; it does not by itself give a probability of failure.
- **Progressive** defers commitment. Repeated behavior supplies a candidate rather than a single generated choice. Stability is not conformance: a model can consistently violate an instruction. Checking the extracted rule against the applicable requirement costs time, as does collecting observations and running the underspecified version longer.

[Codifying](./definitions/codification.md) the candidate makes its rule mechanically applicable. If the rule would exclude alternatives the requirement permits, conformance alone is not a reason to adopt the narrower behavior. One-shot adoption avoids the cost of observation, not the need to check conformance. Progressive extraction is useful when repeated cases help identify which choices are worth checking.

Either way, **version both spec and artifact**. Regeneration is another candidate — potentially a different resolution of the same ambiguity. Even repeatable generation does not establish conformance to the English requirement.

---

Relevant Notes:

- [prompting changes failure diagnosis with the semantic reference](./prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — grounds: the English account, under which an instruction permits several behaviors and the executor produces one
- [program refinement](./definitions/program-refinement.md) — grounds: a generated implementation is a candidate refinement; observed runs show stability; a narrowing is a refinement step only when it is committed and checked to preserve the requirement
- [Selecting an LLM output fixes a result, not its interpretation](./selecting-an-llm-output-fixes-a-result-not-its-interpretation.md) — contrasts: selecting one generated artifact immediately fixes result identity, while progressive constraining waits for repeated evidence before narrowing semantics
