---
description: "Separates heuristic rules that substitute for unavailable read-time reasoning from authority-bearing constraints and symbolic codification, which remain useful even with abundant context"
type: types/note.md
traits: [has-comparison, title-as-claim]
tags: [learning-theory, artifact-analysis, context-engineering]
---

# System-definition artifacts are crystallized reasoning under context scarcity

## Thought experiment: unbounded context

Imagine unbounded context plus a capable LLM. All facts load at once, multi-hop reasoning runs in a loop until it converges, nothing gets truncated. How much of what we call [system-definition artifacts](./definitions/system-definition-artifact.md) — tips, playbooks, skills, decision rules, prompts — would still need to exist?

Most of it wouldn't. Tips are compressed lessons from prior trajectories; the LLM could re-derive them from raw traces. Playbooks are abstractions over successful sequences; they'd get reconstructed case-by-case. Even the "what kind of agent" core melts: user preferences become facts — "the user prefers concise answers," "the user is a senior Go developer" — and get retrieved like any other datum. In practice there is no separate policy store for values; the values live as data about the user.

Under this view, **heuristic system-definition artifacts are mostly crystallized reasoning**: pre-compiled shortcuts for what the LLM would derive if it had infinite context and infinite time. They are produced by working the reasoning out in advance and fixing the result at write time — condensing prior reasoning into a task-ready artifact. Under unbounded context, that advance work stops being *necessary* — deferred reasoning at read-time is available. It may still pay as an optimization (shorter reads are faster and cheaper), but the class itself no longer depends on it.

The "heuristic" qualifier matters because not every policy-like artifact exists to save reasoning. Authority-bearing constraints — permissions, safety rules, scoping boundaries, interface contracts, coordination commitments — have force as explicit commitments, not as compressed reasoning. An unbounded model might know the facts behind them, but the artifact itself carries binding authority the facts don't. The crystallization claim is strongest for tips, playbooks, skills, and decision rules; weaker for authority-bearing constraints, which the thought experiment leaves untouched.

## What this reframes about behavioral authority

[Axes of artifact analysis](./axes-of-artifact-analysis.md) treats [knowledge artifacts](./definitions/knowledge-artifact.md) and system-definition artifacts as shorthand for how a [retained artifact](./definitions/retained-artifact.md) is used. At each step on its consumption path, [behavioral authority](./definitions/behavioral-authority.md#scope) records who consumes it, through which channel and with what force. The crystallization view sharpens what that distinction is about:

- **Knowledge-artifact reads** defer reasoning to a single read-time pass. Adding facts grows reach additively — no ahead-of-time conflicts to resolve.
- **System-definition-artifact reads** *are* pre-committed: the operative guidance is fixed at write-time, whether as crystallized reasoning or as explicit commitment. Two commitments made under different assumptions or by different authorities can collide. Writes are mutative.

The mutative-vs-additive asymmetry isn't a deep ontological fact about "policy vs data." It's a downstream consequence of *when* the [operative part](./definitions/operative-part.md) was fixed — write-time vs read-time. For crystallized reasoning, write-time fixing is driven by context scarcity; authority-bearing constraints fix at write-time for their own reasons, but share the same mutative consequence.

## Codification: partly scarcity patch, partly structural

[Codification](./definitions/codification.md) rewrites a decision for mechanical application. Two reasons to do this respond differently to a larger context budget.

**The scarcity part.** Map-reduce over a 10TB dataset decomposes a problem that doesn't fit in a single LLM pass into bounded operations composed by an interpreter. The LLM writes the map function (one bounded reasoning episode); the interpreter runs it across shards. This answers the same question natural-language compression does — "what do we do when the work doesn't fit the window?" — with a more powerful move: decompose across a deterministic substrate rather than compress into a shorter artifact. Under unbounded context this motivation softens: one LLM pass could in principle handle the whole dataset.

**The structural part.** A consumer can apply a symbolic rule without reinterpreting it on each run. A validator that implements the same acceptance rule can improve compliance without [constraining](./definitions/constraining.md) what the contract permits. If every accepted record passes through the validator, a reviewer can use its rule to rule out particular values without inspecting every producer. More context does not itself enforce the rule or supply that premise. Check separately that the validator implements the intended rule, covers the relevant paths, and is worth its execution and maintenance costs.

## Implications

The thought experiment is a **diagnostic**, not a prediction. It separates what exists because context is scarce from what exists for other reasons. Whether the scarcity pressure actually relaxes as context grows is an empirical question the thought experiment alone cannot settle — there's reason to expect task complexity to scale alongside context (so pressure stays roughly binding), but that's a separate argument this note doesn't make.

What the diagnostic does show:

- **Heuristic natural-language guidance with behavioral authority** is almost entirely scarcity-driven. Its value is conditional on the binding constraint — so whether it thins in practice tracks whether that constraint relaxes, not anything intrinsic to natural-language.
- **Authority-bearing natural-language constraints** (permissions, safety rules, scoping, contracts, commitments) persist for reasons the thought experiment doesn't address — they bind even when facts are abundant and reasoning is free.
- **Symbolic behavior-shaping artifacts** can help divide work that does not fit in context. Their mechanically applied rules can remain useful even when that reason goes away.
- For the [readable-artifact loop](./readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md), more context can reduce the need to codify for decomposition without removing the reasons to enforce a rule mechanically. This does not predict which rules will move between forms.

---

Relevant Notes:

- [Constraining](./definitions/constraining.md) — defined-in: changes permission or preference rather than just the means of applying a rule
- [Codification](./definitions/codification.md) — defined-in: rewriting an interpreted decision for mechanical application
- [Treat continual learning as representational-form coevolution](./treat-continual-learning-as-representational-form-coevolution.md) — extends: coevolution of natural-language and symbolic forms, which this note diagnoses as differently motivated (heuristic natural-language scarcity-driven, authority-bearing natural-language independent, symbolic compound)
- [LLM contexts interpret instructions and content through the same token medium](./llm-context-interprets-instructions-and-content-through-one-medium.md) — mechanism: the context is where knowledge and policy merge at read-time
