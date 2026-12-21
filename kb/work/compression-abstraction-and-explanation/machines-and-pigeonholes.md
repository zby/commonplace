# Machines and pigeonholes

The operator proposed two anchors: using simpler, better-corroborated regularities to reason about a complex new arrangement, and Dirichlet’s pigeonhole principle. Try to explain both without presuming either that all prediction is causal or that mathematics is a special case of empirical induction.

## A machine nobody has built

Suppose a reservoir has a pump delivering two litres per minute and a drain removing one. With both rates constant and no other flows, ten litres of spare capacity last ten minutes. We need never have seen the assembled machine overflow. The whole arrangement can be novel even if the rules for the parts are familiar.

What earns the premises? Independent tests of each component may have been much more severe than any test yet possible on the assembly. Simplicity alone supplied none of that support. If both rates depend on the water level, or the pump changes pressure at the drain, the separate measurements may not carry over. Vary one connection: which earlier tests still bear on the new arrangement?

Compare three tasks:

- Continue a measured water-level trend.
- Predict what happens if the drain closes, specifying what else stays fixed.
- Design an arrangement that cannot overflow within ten minutes under stated bounds on both rates.

Which observations, causal assumptions and deductions does each need? Does the model save measurements, shorten a description, or let us investigate arrangements we cannot yet observe? Rework the same comparison with [two reviewers whose findings overlap](../../theory/empirical-regularities-can-support-higher-level-explanations.md). Recombining fixed reports is different from changing how reviewers work.

## Dirichlet’s pigeonhole principle

Put more objects than there are boxes into finitely many boxes, each object in exactly one box. Some box must contain at least two objects: otherwise the total could not exceed the number of boxes.

| Problem | Objects and boxes | What remains to establish |
|---|---|---|
| Thirteen birthdays | People into twelve birth months | Two share a month, not necessarily a date. |
| Five points in a unit square | Points into four half-size squares, assigning boundary points consistently | The diagonal bounds the distance of some pair by √2/2. |
| A deterministic machine with n states and no further input | Its first n+1 state visits into n states | A state repeats. Determinism and unchanged inputs, not counting alone, establish repetition thereafter. |
| Can a lossless code shorten every n-bit input? | 2ⁿ inputs into only 2ⁿ−1 shorter binary strings, including the empty string | Unique recovery needs distinct outputs. Count any side information needed to decode. |

The last case uses the principle to establish a limit on compression itself. None of the four applications needs an empirical sample to establish the counting argument. The theorem is universal **over arrangements satisfying its premises**. Finding the right boxes can be the whole discovery.

Harder test: among at least two people, two have the same number of acquaintances in the group. With mutual acquaintance and no self-counting, n people seem to have n possible counts, 0 through n−1. But 0 and n−1 cannot both occur. The gain comes from proving that one apparent box is unavailable. Would a learner given only the easy examples recognize this application?

## What would we count?

Compare independent proofs with a shared lemma plus the mappings and remaining arguments. Count the cost of discovering a mapping separately from the length of its finished proof. A small repertoire of argument patterns might unify many proofs without reducing total proof length. A short proof may conceal why the result holds.

Test three candidates for the common feature: invariance across arrangements, reuse of a warranted premise, or reduction in independent arguments. Does any one exclude a lookup table disguised as a theorem? Can [recognition](../../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) remain expensive even after the proof is elementary?

[The existing causal and proof routes](../../theory/formal-systems-assess-explanatory-reach-through-causal-and-proof.md) distinguish ways of **checking** reach. Do these cases justify distinct kinds of reach, or just different grounds for the premises? Keep procedural reuse as a further boundary case: a library can do work on our behalf without explaining how it does it.
