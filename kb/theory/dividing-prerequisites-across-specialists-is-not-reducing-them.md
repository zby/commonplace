---
description: "Separates dividing prerequisites across specialists or calls, accelerating transmission, and actually reducing what a bounded successor must understand, using Jones's burden-of-knowledge evidence."
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [learning-theory, continual-learning, context-engineering, evaluation]
---

# Dividing prerequisites across specialists is not reducing them

When accumulated knowledge grows past what one bounded intellectual actor — a human over a career or a fixed-weight agent inside one context window — can absorb before acting, a community can respond in three distinct ways that look similar if you only measure how fast an entrant starts:

1. **Dividing prerequisites** — narrowing each actor’s scope and pooling specialists in larger teams, or splitting one review across multiple bounded agent calls. Per-actor entry cost stays flat, but the full set of prerequisites required for the job stays unchanged or grows, and coordination overhead rises.
2. **Faster transmission** — improving teaching, indexing, or retrieval so the same prerequisites load in less time or fewer tokens without changing which dependencies the task requires.
3. **Reducing prerequisites** — discovering a unifying explanation, simplification, or checked abstraction whose guarantee lets a successor skip earlier derivations altogether, as in [abstraction removing prerequisites for the next advance](./abstraction-can-remove-prerequisites-for-the-next-advance.md).

Confusing the first two with the third makes specialization or better retrieval look like conceptual simplification. Historical human progress therefore does not by itself establish that an expanding record automatically reduces what each successor must understand.

## The empirical counterpoint from human innovation

Benjamin F. Jones’s study of US patent histories (1975–1999) shows how human science actually responds to deeper foundations. Comparing patents across technological fields within the same year (measuring knowledge depth by backward citation-tree size), Jones finds larger teams and less field switching by repeat solo inventors in deeper fields, while average age at first invention varies little with depth across fields even though entry age rises over time ([Jones](../sources/the-burden-of-knowledge-is-innovation-getting-harder.ingest.md)). Across fields of differing depth, entrants do not keep extending training to master the entire field; they narrow their individual breadth and rely on larger teams to cover the remaining foundations.

Within his discussion of escapes from the burden of knowledge (§4), Jones also distinguishes two ways of easing inter-generational transmission: simplifying the knowledge space versus accelerating transfer speed. As he notes, "some future revolution in science may simplify the knowledge space, causing a fall in the burden of knowledge" ([Jones](../sources/the-burden-of-knowledge-is-innovation-getting-harder.ingest.md), verbatim), whereas "the rate at which we transfer knowledge from one generation to the next" ([Jones](../sources/the-burden-of-knowledge-is-innovation-getting-harder.ingest.md), verbatim) alters how quickly existing prerequisites are taught without shrinking them.

The same structural split applies to fixed-weight agents with bounded context windows. Just as human specialists partition a deep field across a team, [scheduling semantic sub-goals across bounded calls](./semantic-sub-goals-that-exceed-one-context-window-become-scheduling.md) reduces what any single call reads without removing any judgment from the overall task. Treating per-call token savings or faster task startup as evidence of conceptual simplification hides the difference between a simpler theory and a narrower job.

## How to tell the three responses apart

Testing whether a retained explanation or abstraction genuinely reduces prerequisites requires two controls beyond startup speed or token count:

- **Measure decision breadth alongside entry cost.** Record which decisions a fresh successor makes unaided across the full task scope, and which now require handing off to another specialist or call. A successor that starts just as fast while covering half the scope reflects division, not reduction.
- **Test prerequisite removal by withholding the dependency.** Give fresh agents the same unfamiliar cases and compute budget, varying both the old versus revised explanation and access to one formerly required prerequisite. Faster completion with the same background material tests faster transmission; maintaining accuracy across the full scope *after withholding the old prerequisite* is evidence that the new abstraction or explanation replaced it, subject to [the warrant cost of trusting what was skipped](./abstraction-can-remove-prerequisites-for-the-next-advance.md#what-entitles-the-third-agent-to-rely-on-the-operation).

## Scope

- **Different bottlenecks across substrates.** Jones studies human career-time limits in US patents (where backward citation trees count reachable patents rather than indispensable concepts, and his model assumes costless team formation). Fixed-weight agents face context-window and attention limits rather than lifetime training limits, and patent records do not test agent scheduling. The structural distinction — dividing prerequisites versus accelerating delivery versus removing them — transfers across both; the empirical magnitudes do not.
- **Division is not failure.** Specialization, teams, and multi-call scheduling can sustain real progress even when prerequisites keep growing. This note argues only that division and reduction are different mechanisms with different coordination costs and tests, not that reduction is always preferable.
- **Aggregate trends confound compounding.** Because later cohorts face deeper frontiers even when earlier discoveries save them work, aggregate productivity over time cannot separate accumulation from [compounding](./improvements-can-accumulate-without-compounding.md) without matched-difficulty counterfactuals.

---

Relevant Notes:

- [Abstraction can remove prerequisites for the next advance](./abstraction-can-remove-prerequisites-for-the-next-advance.md) — contrasts: shows how a checked abstraction removes prerequisites for a successor and introduces the warrant cost of trusting skipped layers
- [Semantic sub-goals that exceed one context window become scheduling](./semantic-sub-goals-that-exceed-one-context-window-become-scheduling.md) — extends: the agent-side analogue of human team specialization, dividing prerequisites across bounded calls without removing total judgment
- [Improvements can accumulate without compounding](./improvements-can-accumulate-without-compounding.md) — extends: explains why rising frontier depth confounds historical productivity trends unless tested on matched tasks
- [Ingest: The Burden of Knowledge and the ‘Death of the Renaissance Man’ (Jones, 2008)](../sources/the-burden-of-knowledge-is-innovation-getting-harder.ingest.md) — abstracted-from: supplies the patent-history case (larger teams and narrower solo-inventor specialization across deeper fields) and the §4 simplification-versus-transfer-rate distinction from which this three-way taxonomy and its breadth/withholding tests are generalized
