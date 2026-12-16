# What does selection-based learning distinguish?

Stage 1 of the [audit](./what-depends-on-selection-based-learning.md), 16 December 2026. Working hypothesis: keep a name for a way of learning, not an exhaustive partition of updates. Test this against consumers before deciding. No change to a registered term or case is authorized here.

## Build four learners

Fix a service containing the proposer, decision procedure and installer. Its active model or instruction is read on the next batch; scratch candidates are not. Compare changes to that active version over the next batch, not edits to a training buffer. Use validation performance as a prediction of quality on that batch. The benchmark can mislead. To establish improvement, compare later performance with a credible account of what would have happened without the change.

| Hold proposal production fixed within each row | Always replace | Replacement can be refused |
|---|---|---|
| Compute one gradient step from the same training data | Install it. A held-out score may be logged but controls nothing. | Roll back the same step before the next batch if its held-out score falls below the incumbent’s. |
| Score several distinct rewrites on the same validation cases | Install the highest scorer, even if all are worse than the incumbent. | Use the same ranking but include the incumbent and let it win ties. |

Break ties among new versions by fixed ID. With scores 6 and 7 against an incumbent at 8, the bottom left rejects the 6 and installs the 7; the bottom right installs neither. At 7 against 7, changing just the tie rule can force a replacement on that occasion. The incumbent need not face a second test after ranking to survive. Conversely a threshold can protect it without scoring it.

**Which candidate wins?** Both rankings can refuse an individual rewrite. **Must anything change?** Only the right column permits no replacement on the merits. Treating every ranking as a veto loses that distinction. Requiring a veto to count any selection loses the comparison between validation ranking and installing the first new checkpoint, even if both retire the old one. Keep candidate choice inside; require incumbent survival separately where the argument needs it. A failed candidate need not have been installed and then physically deleted.

The [proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md#search-determines-what-enters-consideration) calls bringing even one candidate under consideration search. A computed step can fill that role. The table contrasts methods of production, not search in that minimal sense. In the lower left, the **winner’s installation** is unconditional but evidence does not directly compute the rewrite. “Not vetoable” does not imply “direct update.”

## Recover the mechanism, not just its result

A [system composition](../../theory/definitions/system-decomposition.md) specifies how the components work together. A system decomposition attributes such an arrangement to a given learner. The table stipulates compositions. Observing only initial and final states cannot in general establish the corresponding decompositions. A fixed step `x − ηg` minimizes `g·(y − x) + ‖y − x‖²/(2η)` for positive `η` in unconstrained Euclidean space, by completing the square. No comparison need run. Conversely an entire gated procedure with fixed random choices defines one transition. Writing it as one function does not remove a decision.

1. **What is assessed?** Identify a candidate for later use and an assessment of that candidate’s prospects, not just evidence that prompted its production. Replay the same rewrite under two thresholds if the actual decision rule admits that variation. Installing a new test in the replay demonstrates a possible design, not the original mechanism. A fixed deterministic validator can instead be checked by tracing how it consumes the patch. No second actor, time step or adjustable threshold is required.
2. **What does the assessment control?** Follow the result to eligibility, storage, activation or rollback. Would reversing it with the candidate and other inputs fixed affect what could be kept? A logged score fails. A real decision can pass this dependency test even if the opposite verdict for that very candidate is impossible. Check separately that some reachable candidate or contest can actually lose under the installed rule. A check proved true on all reachable inputs supplies no refusal, whether the compiler retains it or removes it. No observed rejections is not that proof.
3. **What survives and matters?** Trace an accepted change through the store to a later consumer. A proposal queue and the live instructions are different objects. A capacity to refuse, a refusal in a run, an operative accepted change and a measured gain are four different claims. If all we have is an adoption log, missing evidence of a gate is not evidence of its absence.

### Attempts to break the test

- **Line search.** Solving for a step length analytically and always using it need not select a proposed step. Trying lengths and discarding those that fail a decrease test can select a step even if some step must be taken. Computing the analytic solution and then screening it can do both jobs. The name of the optimizer settles neither. Backpropagation supplies derivatives, not a verdict on installation.
- **Shrinkage.** Mapping a gradient continuously to a smaller update, even zero, need not evaluate any proposed change. A filter that can discard the whole proposal after assessing it is different. If the filter only sets a magnitude, identify a real decision on the proposed magnitude before calling it rejected. Do not invent a rejected full step for every fractional step.
- **Same signal, different stories.** “Skip large gradients” could be a trigger for computing any update, or an assessment that a proposed step would be unstable. For fixed step size the norm of the gradient determines the norm of the step. Merely moving the test across that multiplication, or calling the count in case 21 a safety score, proves nothing. Seek evidence that a particular alternative is considered and assessed for later use. A specification can stipulate those roles; implementations with indistinguishable dependencies may leave the attribution open. A different input to the assessor is not required.
- **One model call.** A reply containing a rewrite and a Boolean may produce both from a common signal. A writer honoring the Boolean establishes control over storage, not assessment of the rewrite. Look for an actual dependency on the candidate, for example a constrained evaluator reading the completed candidate within that call. Without such evidence leave the mechanism undetermined. Case 22 stipulates judgment; two fields do not establish it.
- **[Homeostat](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md#boundary-cases-clarify-the-claim).** On the loop note’s account, leaving bounds advances the selector; discarding the old setting is just producing the next. Persistence within bounds is not an additional act of acceptance. In a contrasting design the same signal can restore a saved setting even with generation disabled. That is a distinct rollback. The difference is not the number of bits in the signal.

## Working wording to test

> For a named system and class of changes, **selection-based learning** means that each proposed change faces an assessment of its value for later work. That assessment can refuse a candidate and governs which changes the system retains and uses. It may be automatic or external. It is causally distinct from proposing, not necessarily a separate actor or stage. Refusal prevents or reverses adoption; merely producing the next candidate does not count.

A useful diagnostic: if production of the next candidate stopped, would the failed proposal still be blocked or the current commitment withdrawn? This tests for an actual decision, not a requirement for a physical pause button. In simultaneous ranking the competitors must already be present. Do not remove the contest to test its verdict.

**Scope decisions beyond the numbered checks.** I favor testing refusal over candidates and circumstances reachable from the declared proposer and environment, not arbitrary inputs to an isolated checker. Constraining a generator to emit only passing patches can eliminate selection on that path while leaving the checker reject-capable in isolation. Case 23 stipulates capacity; it does not decide which domain to use. In forced ranking a singleton slate offers no contest; a policy with occasional singleton slates can still discriminate across its domain. Do not claim a contested choice on that particular run. A fixed-loss step subject to backtracking can be selected; qualify the [current scope bullet](../../theory/definitions/selection-based-learning.md#scope) by *unconditional*. These readings need approval, not silent import.

Keep the [current horizon and boundary rules](../../theory/definitions/selection-based-learning.md#system-boundary-class-of-changes-and-horizon). Use *direct update* positively for a path where evidence determines the update without a candidate facing a retention decision. Do not use it as the residual category for all other cases. A mixed path does not license a claim about **every** change. Name the selected subset by the process it goes through, not by whether it won. Report an unknown mechanism as unknown, not as a third design.

## Check against the current cases

These are readings of the [stipulations](../../theory/definitions/selection-based-learning-checks.md#stipulated-cases), not new findings about the named systems. “In” requires both operative retention and selection. Unless specified, keep the current default horizon (whole future or until deliberate removal), system boundaries, and distinctions between actor, criterion and outcome.

| Check | Placement under the working wording and decisive fact |
|---|---|
| 1 | In. The team weighs routing trade-offs and uses the rule; bad judgment still counts. Internal selection, criterion revision unknown. |
| 2 | Out. All interactions enter the log. Later editability alone imposes no assessment on those writes. |
| 3 | In. The initial judgment can refuse; later correction is unnecessary. |
| 4 | In for validator-controlled repairs consumed later; out for mere delivery. Fixed validator: single-loop. Include the team revising it: double-loop. |
| 5 | Out for the stipulated unconditional weight steps; in for deployment when the release is used. External to the model, internal with the team. A fixed loss alone would not settle this. |
| 6 | In. Prompt choice can be refused without an articulated explanation or a gain. No inference to theory building. |
| 7a, 7b | Both in, single-loop. A revision can lose even when the winner must be taken. Only 7b uses later failure against the old theory. |
| 8 | In. A reason can defeat the score winner. Using an existing exception need not revise a criterion. |
| 9 | In, single-loop. A challenger can lose to the incumbent; mere displacement does not diagnose a past error. |
| 10 | In, single-loop. A later threshold can remove a specific variant. |
| 11 | Out. Every solved subgoal writes a rule without assessing that rule. |
| [12](../../theory/definitions/selection-based-learning-checks.md#case-12-keeping-a-current-decision) | In for the operative schedule within the session: the check stipulates a commitment that can be withdrawn for infeasibility. If failure only generates a successor, that fact alone would not distinguish the Homeostat. Computing a cost optimum alone would not establish a contest either. Verify distinct withdrawal or actual comparison before attributing this to an implementation. Out across sessions and out for the procedures on the given account. No procedure revision is shown. |
| [13](../../theory/definitions/selection-based-learning-checks.md) | In for archive entry: viability can block addition and descendants use the archive. Parent weighting is a different decision. |
| 14 | Out for direct updates to parent weights even when they correct a past estimate. Agent admission conditional on an actual refusal mechanism; not established by “admitted.” |
| 15 | In for proof-controlled self-rewrite. Double-loop capable: the old standard can authorize a different later criterion. Capacity is not an observed switch. |
| 16 | In, single-loop. A payoff test restores earlier state; bundle rollback suffices. Retain the check’s secondary-evidence caveat. |
| [17](../../theory/definitions/selection-based-learning-checks.md#case-17-eurisko-changes-how-it-judges-generalizations) | In. Dropping one heuristic applies a criterion; retaining a restriction for later generalizations revises one. Double-loop for that class. |
| 18 | Out. Clicks determine rank directly; no proposed table change is judged. |
| 19 | Out. Five reports trigger generation and storage; assessing the resulting rule with a veto would change the placement. |
| 20 | Out for automatic imports, in for judged deletions. The import policy requires no later review. Mandatory probation with rollback would be a different policy. |
| 21 | Out for count-triggered additions, in for moderated removals. A moderator’s power to remove does not make every addition provisional. The stipulated utility test for PRODIGY can reject a proposed rule or later drop it: both in, single-loop. |
| 22 | In if the one act assesses an observation for recording and can decline it. An automatic write described as judgment would not suffice. |
| 23 | In on selection as stipulated. Actual refusal capacity needs evidence, not necessarily a prior refusal. |
| 24 | In. The agreed practice governs later handovers; no written store required. |
| 25 | In for checkpoint choice even without the old checkpoint on the ballot. Out for unconditional training steps. Model alone: external choice; with script: internal, fixed criterion; with score-revising engineers: double-loop. |
| 26 | Out for automatic queueing, in for screened queueing if later used. Assess application to the instruction store separately. |

**Provisional result: no numbered placement changes.** The [three paired checks](../../theory/definitions/selection-based-learning-checks.md#paired-checks-for-double-loop) still separate faster proof from a new utility ranking, applying brevity from rewriting it, and using queue time from replacing it as a test. No numbered case is [open](../../theory/definitions/selection-based-learning-checks.md#open-cases). The open wording issue remains: what comparison establishes improvement amid continuing updates, reversions and missing counterfactuals? Nothing here turns the process into an outcome test. Fable 5.2’s first consultation prompted the checks on 12, 20–23, the same-signal example and refusal domain. The key objection to carry into the consumer audit: if each argument must still specify its particular decision, why not use the loop and those properties alone?
