# What must be able to reject a proposed change?

**Remove “causally distinct from proposing” in the planned revision.** The [audit](./selection-based-learning-audit.md#working-wording-to-test) did not establish a need for that additional condition. The important question is what the system evaluates and what its verdict controls. The main cost is losing confidence in one exclusion: the description of blocklist additions in case 21 does not settle it. This report recommends wording and leaves the registered cases unchanged.

## Proposed wording

> For a named system and class of changes, **selection-based learning** is learning in which each retained change is proposed, evaluated for its contribution to later work and subject to rejection. The evaluation governs whether the system adopts or keeps the change.

Keep the [boundary and horizon rules](../../theory/definitions/selection-based-learning.md#system-boundary-class-of-changes-and-horizon). Let the [proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) explain the test once:

> Identify the proposed change, what counts for or against using it, and how the verdict can prevent or reverse its adoption. An automatic check, an outside judge or a single act of judgment can do this. Producing the next candidate does not by itself reject the last one. A candidate can lose a comparison even when some replacement must win.

This keeps a consequence of evaluation, not a requirement to isolate proposing from evaluating. For instance, a score that is only logged does not govern adoption. A judgment can govern adoption even if the judge never articulates a proposal separately. Independent evidence and protection against self-authorization affect how much to trust a verdict, not whether it selects.

## What the same signal can establish

**Strongest counterexample: the blocklist.** Suppose the first report nominates “block sender S” and each report adds evidence for blocking S. Ten reports suffice. The very same counter also implements “on the tenth report, emit a block.” Both accounts predict the same writes for every report stream. The sender identifies the exact action, unlike a bug class that leaves the text of a new rule open. But identifying the action does not tell us whether nine reports mean “not enough evidence to accept this block” or “no block has been proposed yet.” Waiting is not necessarily rejection.

Look for a difference that matters to use. For example, does a pending block come up for disposition at the end of a reporting window, with insufficient support closing it without installation? That would establish a negative decision if the closure actually ends eligibility. If the script instead emits a command on every tenth report and the installer blindly executes all commands, the **installer** does not select. That alone says nothing about selection upstream. A new field nobody reads, a renamed score or a story about the first report settles nothing. If the counter is all we know about the whole path, leave the attribution open. The old clause demanded a distinction without supplying evidence for either reading.

Compare the [numbered checks](../../theory/definitions/selection-based-learning-checks.md):

- **19, bug reports:** outside as described. The count supports writing *some* rule. It says nothing about whether the resulting text fixes the bug or should be kept. If each bug class instead identifies a specific proposed rule whose use is being judged, that is a different premise.
- **22, recording an observation:** inside on the stipulated judgment of worth with a real option to decline. The case supplies precisely what the bare counter omits. A trace of writes alone would not establish that judgment.
- **Large gradients:** for fixed positive step size η, testing `‖g‖ > b` and testing `‖ηg‖ > ηb` give the same answer. Neither order proves evaluation. If the actual policy can consider different step sizes for the same gradient and rejects a proposed move for exceeding a displacement limit, it evaluates that move. If the signal only starts computation and every result is installed, that trigger does not evaluate the result. For the fixed formula alone, do not invent a rejected move.
- **[Homeostat](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md#boundary-cases-clarify-the-claim):** still outside on the loop note’s account. The violation makes the device advance. There is no withdrawal of eligibility beyond that advance. Contrast a scheduler that cancels an infeasible commitment even if it cannot find a successor (12). This is why the sentence about producing the *next* candidate stays.

No technical complement called *direct update* is needed. Say “unconditional gradient step,” “append every record” or “advance on a viability violation.” These descriptions tell the reader what determines the content, the timing or both. Failure to establish selection is not evidence for any one of them.

## Can the checker reject, and can it matter here?

**Revise the audit’s preference.** Use rejection capacity at the actual decision, over its declared input domain, for membership. Report separately whether a rejection is possible with this generator. Require the latter for a claim that the check can filter this generator’s output. A checker alone has a capability; it is not thereby a learner.

Fix the domain before looking at outcomes. Use the kinds of proposals the decision is contracted to handle for the named class of changes, including proposals it is meant to reject. Do not restrict it to observed successes or enlarge it to arbitrary corrupt inputs. If the interface accepts proposed source text for syntax checking, malformed programs count. If it accepts only a representation guaranteed well formed by its type, malformed text is not in that domain. A compiler’s unrelated ability to reject text elsewhere does not count.

The [composition](../../theory/definitions/system-decomposition.md) specifies that installation requires compiler approval and installed programs guide later work. For a decomposition of a running system, establish both links, including whether another path bypasses approval. Assume the same source-text interface, syntax criterion and installation rule below.

| Generator | Can the compiler block a proposal in its domain? | Can a failing proposal reach it here? | Has it rejected one here? | Does the check improve outcomes? |
|---|---|---|---|---|
| Can send malformed text | Yes | Yes | Not stated | Not established |
| Guaranteed to send only valid syntax | Yes | No | No under this guarantee | No gain from blocking syntax errors on this path |
| No failures observed, no guarantee | Yes | Unknown | None observed | Not established |

All three retain the same approval rule. Only the first is known to expose the learner to a possible veto. Neither an observed rejection nor better outcomes are membership requirements. A real rejection establishes reachability for that configuration, not improvement.

**Strongest objection:** this counts a redundant check. A designer could add a syntax check to an already safe path and claim selection without changing a single installation. That is a real limitation of the architecture label. It cannot support a claim that review contributes anything in this comparison. Report the second learner as “approval required; syntax rejection impossible with this generator,” not as actively filtering errors. A disconnected checker or a rule that approves its entire contracted domain fails even the architecture test.

The alternative makes the deployed label track possible filtering. It loses the label when only the generator improves, regains it if a worse proposer is connected, and leaves the third learner unclassified on reachability. Prefer the stable label when comparing who has authority to approve. When comparing protection, report reachability and what the check can prevent. Neither comparison requires deciding whether rejection has already occurred.

## Consequences for the audit

Against the [audit’s case table](./selection-based-learning-audit.md), **21 additions move from outside to uncertain** on the bare description. Moderated removals and both PRODIGY decisions stay inside. **23 stays inside** on the stipulated ability to reject; no rejection history is required. Cases 12 and 14 retain their existing evidence qualifications. No other numbered placement needs to change on the stated premises. In particular, 7 and 25 require only that an individual candidate can lose. They do not promise that the incumbent can stay.

For the joint revision, the operator still needs to decide whether to accept the domain rule and reopen case 21, or supply a more specific premise for that example. I recommend both the domain rule and recording the uncertainty. Do not restore causal distinctness merely to recover a definite verdict.
