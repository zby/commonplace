# Theory questions

Recurring theoretical questions treated as first-class thinking and reading
starting points beside claims
([ADR 142](../../reference/adr/142-questions-are-first-class-objects-in-kb-theory-questions.md)).
Each file frames a problem situation, its stakes, the current tentative answers
across the KB, and what remains unsettled.

This README is navigation only; it states no rules
([ADR 084](../../reference/adr/084-kind-rules-live-in-type-specs-and-operations-in-instructions.md)).
Placement rules live in [`kb/theory/COLLECTION.md`](../COLLECTION.md#question-placement).

## Current questions

- [Can an LLM judge an unfamiliar claim without a decisive check?](./can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md) — when evidence should overturn a familiar explanation and when the choice remains open
- [Can an LLM recognize a useful new concept?](./can-an-llm-recognize-a-useful-new-concept.md) — whether a model can foresee uses beyond the problem a concept already helped solve
- [Can a fixed model create and use concepts stated outside its weights?](./can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) — whether written definitions can stand in for concepts a model lacks natively, and whether that still pays when they are defined on top of each other
- [Does LLM guidance speed up the search for new concepts?](./does-llm-guidance-speed-up-the-search-for-new-concepts.md) — whether guidance finds more independently verified solutions by a deadline and which lines of inquiry it misses
- [How can Commonplace tell what experience it lacks?](./how-can-commonplace-tell-what-experience-it-lacks.md) — how our work shapes the questions we ask, and when to follow its consequences further or seek experience elsewhere
- [How should we design experiments to accumulate explanatory knowledge?](./how-can-we-design-experiments-to-accumulate-explanatory-knowledge.md) — when to retain more detail from the same runs, when to vary a different factor, and what to remeasure after a model change
- [Which distinctions can a learner drop?](./which-distinctions-can-a-learner-drop.md) — when two cases can share an estimate, how explicit rule omission outside weights competes with dependency-dropping inside LLM weights, and whether weights need more internal structure
- [Can pairwise comparison harden soft oracles?](./can-pairwise-comparison-harden-soft-oracles.md) — staged tests for whether pairwise judgment improves discrimination, stability, calibration, and optimization utility over scalar scores
- [How could we build maintainability oracles for agentic development?](./how-could-we-build-maintainability-oracles-for-agentic-development.md) — candidate signals, calibration tests, and authority boundaries for discriminating maintainable from merely correct agent-generated code
- [How do we value notes?](./how-do-we-value-notes.md) — judging which KB notes earn retention as autonomous production grows and models upgrade
- [How do we fight bloat in agent-produced systems?](./how-do-we-fight-bloat-in-agent-produced-systems.md) — controlling code, prose, and structural bloat in mixed natural-language and code systems
- [What gaps remain in our learning loop?](./what-gaps-remain-in-our-learning-loop.md) — open gaps between Commonplace's human-assisted generate-and-test learning loop and an autonomous fixed-weight loop
- [Can we fix an LLM’s mistake once and for all?](./can-we-fix-an-llms-mistake-once-and-for-all.md) — when similar mistakes share a cause and what a correction can guarantee beyond the cases tested
- [How do LLMs differ from interpreters and compilers?](./how-do-llms-differ-from-interpreters-and-compilers.md) — comparing typical natural-language LLM agent stacks to classical statically parsed imperative stacks across four logically distinct, causally coupled axes: conformance bracketing, white-box inspectability, execution medium and scoping, and fixed-path versus closed-loop failure regimes
- [How can a learner afford to check which skills still work?](./how-can-a-learner-afford-to-check-which-skills-still-work.md) — whether rules discovered while adding skills can still justify relying on earlier ones in new combinations
- [When do we need decomposability?](./when-do-we-need-decomposability.md) — separating why budgets bind (including closed formal domains) from when block-and-interface decomposition beats tracking, sampling, or dense approximation
- [Will stronger models dissolve off-weights improvements?](./will-stronger-models-dissolve-off-weights-improvements.md) — whether model scaling absorbs off-weights machinery, gathering answers on externality by function, frontier demand, persistent amplification, and off-weights loop speed
