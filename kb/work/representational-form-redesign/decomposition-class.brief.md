---
type: types/write-brief.md
description: "Commission for decomposition-class.md: define Option E's exact, idealized and none classes as the replacement for representational form, leaving the operator's open adoption decisions open."
---

# Brief: Decomposition class

## Intent

Give agents and maintainers a lean, operational definition of **decomposition class**, the classification the operator selected on 2026-12-09 as Option E in [considered solutions](./considered-solutions.md). It is the stage 1 definition in [migration staging](./migration-staging.md), so it must let a reader classify cases and draw predictions without loading `representational-form.md`.

## Must keep

- Option E as selected: three classes (exact, idealized, none) for an artifact under a consumer, a question and a budget; exact versus idealized decided by the consumer; the class is per question and can change when a tool appears.
- Recursive decomposition, atom, the budget's per-step and total costs, and coarsening as Option D stated them.
- The governing reference as a separate, unchanged concept; adopting a model package leaves a prompt idealized.
- The notation labels as description only, predicting nothing by themselves.
- The note that "exact" assumes a working mechanism, without qualifying each use.

## Must exclude

- Representational form as a classification that carries predictions.
- Opacity as a separate question from the class.
- New technical terms beyond those Option E names.

## Reserved decisions

- Whether *opaque* stays as the name of the third class or is replaced by *none*. Until decided, the definition names the class *none*.
- Whether Field 2 of the four-field record holds the notation label, the class, or both, and the default question for analysis records.
- The final home of the definition, and the `AGENTS.md` vocabulary entry.
