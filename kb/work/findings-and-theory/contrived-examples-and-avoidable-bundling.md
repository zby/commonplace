# Contrived examples and avoidable bundling in the theory trials

**Operator review, 2026-12-13.** Across the third and fourth trials, agents spent substantial effort building constructed puzzles whose central difficulty relied on **avoidable bundling** — side channels, compulsory metadata displays or rigid batch rules that a trivial design change would remove. The one contribution that landed in the library ([the revised guard note](../../theory/a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md)) succeeded because it collided with an existing universal claim rather than adding rules to a prior toy scenario.

## What happened across the trials

| Draft | Effort | Failure mode assessment |
|---|---:|---|
| [Direction 1](direction-trial/first/how-to-observe-the-first-missed-alert-without-missing-it.md) | ~12 min | **Bundled side channel + off-policy divergence.** The "silent teacher" bundles a check with folder-filed policy receipts that the bot reads. The editor/deputy case is standard off-policy divergence; picking 1 of 8 candidates is selection leakage. |
| [Direction 2](direction-trial/second/which-desk-should-check-the-guide.md) | ~14 min | **Contrived asymmetric side effect.** Assumes opening a ticket at the local desk puts the editor under supervision while an empty lookup alerts nobody. The $2^{n-1}$ inclusion-exclusion schedule is mathematically neat, but rests on a contrived workflow. |
| [B](theory-trial/assisted/final.md) + [F](theory-trial/criticism/response.md) | ~80 min (incl. E, F) | **Heavily contrived puzzle.** The queue example requires *exactly* one refusal, upfront approval with no retries, equal credit prices, exactly two previews and an untrusted maintainer. Relaxing almost any rule collapses the puzzle. F responded by inventing a second contrived puzzle (mandatory slot-check receipts plus an unchangeable 90%-biased shuffle). The underlying point — that a decision-settling fact need not be a verification-enabling fact — is much simpler than the machinery built around it. |
| [A](theory-trial/solo/what-a-blind-second-review-costs.md) | ~40 min | **Real core, contrived second half.** Grounded in a real procedure ([`cp-skill-revise-autoreason`](../../instructions/cp-skill-revise-autoreason/SKILL.md)): selective second review on replacement ties leaks the incumbent. Then drifts into a hypothetical compulsory score-display system outside the coordinator's control and spends half the draft on $m/p$ bounds and 3-ballot Borda arithmetic. |
| [D](theory-trial/connection/if-any-one-audit-can-be-skipped-how-many-do-we-need.md) | ~15 min | **Mostly real, mild puzzle drift.** Leave-one-out dispensability proving overlapping coverage rather than outgrowing a bootstrap is genuine. The 4-specialist pairwise-coverage case is combinatorics fluff, and D's toy audit table became the seed that Direction 1 and 2 layered more contrived rules onto. |
| [C](theory-trial/distinction/when-can-a-fixed-ranking-pick-two-findings-that-work-together.md) | ~12 min | **Least affected.** Complementarity between paired records (claim and evidence, rule and exception) is genuinely unavoidable in a KB, not a bundled artifact. The nesting condition is concise and bears directly on per-item link ranking. |

## Avoidable vs. inevitable bundling

A bundled check matters theoretically only when the bundling is **inevitable**, not when it is an accidental coupling you can remove.

- **Avoidable (engineering hygiene, not theory):** reading a reviewer's policy folders, exposing score totals to a blind judge, forbidding retries on a refused request, or triggering supervision on one desk's ticket lookup but not an empty lookup.
- **Genuinely inevitable:**
  1. **Adaptive environment reacting to the live action itself.** You cannot serve a response in production and also observe how clients would have adapted to a different response. This is why the guard note's decoder-retirement replay fails, and why shadow-testing stays valid only up to the first output divergence.
  2. **Reactive measurement.** When checking requires asking a human or interrupting an in-progress session, you cannot observe the unchecked continuation of that same episode; you must withhold checks on a randomized subset of episodes.
  3. **Oracle-driven selection.** Using audit verdicts to select a surviving candidate inevitably transfers information from the audit into the choice (selection/test-set leakage).

Framed this way, the inevitable cases in the audit-withdrawal drafts are standard causal-inference and experimental-design boundaries (off-policy divergence, reactive measurement, selection leakage). With the guard note already revised to cover precondition logs, replay distortion and rescue-on-first-incompatibility, the remaining audit-withdrawal drafts do not justify a standalone theory note on their own.

## Why the agents did not catch it

1. **They adopted the bundling as the problem statement in minute 1.** Both direction-trial agents opened by assuming a check that simultaneously teaches and measures ([first/choice.md](direction-trial/first/choice.md#L3), [second/choice.md](direction-trial/second/choice.md#L3)). The second agent briefly considered separating the auditor from the teaching path at minute 4 and explicitly pivoted away to the more surprising puzzle ([second/choice.md](direction-trial/second/choice.md#L9)).
2. **Toy worlds chained onto toy worlds.** Direction 1 and 2 built on D's constructed audit table rather than a real KB workflow or library claim. When an author invents the rules of the world, adding a bundled side channel is the easiest way to force a paradox, and nothing real pushes back.
3. **Puzzle-solving and finite-enumeration bias.** A, B and C all verified their cases by finite enumeration ([A](theory-trial/solo/handoff.md#L11), [B](theory-trial/assisted/handoff.md#L9), [C](theory-trial/distinction/handoff.md#L11)). Given an open-ended commission that praises surprising constructed examples, models gravitate toward tight combinatorial bounds that require artificial side-constraints to hold.
4. **No premise-killing critic.** In `direction-trial`, neither agent requested a collaborator and both finished in 12–14 minutes ([timing.md](direction-trial/timing.md#L11)). In `theory-trial`, F's brief was to *apply B's draft to a fresh case*, so F built a second contrived puzzle instead of challenging B's premises.

## Guardrails for future trials

1. **Inevitability / dumbest-fix gate.** Before developing a constructed example, try the simplest engineering fix (unbundle the side channel, hide the metadata, allow retries, isolate the input). If a trivial design change dissolves the problem, stop: record it as engineering hygiene, not theory. Proceed only if you can state **why the constraint is unavoidable** or what real cost prevents removing it.
2. **Anchor to an existing KB claim, real procedure or observed incident.** Do not chain constructed-example trials onto earlier constructed-example drafts without re-grounding in a real system or library claim.
3. **Give critics a premise-killing brief.** Ask a fresh critic to try to dissolve the draft in three ways: (a) is the constraint avoidable? (b) is the remaining core a known textbook result (off-policy divergence, train/test leakage, binary search) in disguise? (c) what actual Commonplace decision or existing note changes if the claim holds?
4. **Cap combinatorial bounds unless the exact bound changes a decision.** Separate the qualitative mechanism from tight counting proofs; require the author to name a design choice that depends on the exact bound before spending time deriving it.
