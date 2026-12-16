# What depends on distinguishing selection-based learning from direct updates?

**Handoff for the investigating agent, 16 December 2026.** Determine whether Commonplace needs an exclusive division between selection-based learning and direct updates, a name for one useful architecture, or just the existing loop and its individual properties. Recommend the least demanding account that preserves the substantive arguments. Do not assume that searching rather than computing a successor is the decisive difference. The question arose while trying to unify mathematical descriptions of learning methods. This is a review of the definitions and their uses, not authorization to change them. The [separate terminology cleanup](../theory-building-and-selection-based-learning/README.md) took selection-based learning as given. Leave that work undisturbed; return any proposed change of premise to the operator.

Read the current definition, checks and loop account. Build the contrasts in §2, then audit the uses in §1 against them. The table is a starting point: search the current KB for linked and unlinked uses, including claims about what a learner **cannot** do. Check for concurrent work before writing. Use the distinction between building and analyzing in §2 without waiting for a paired definition of system composition and decomposition.

## Start from a possible failure of the distinction

The [registered definition](../../theory/definitions/selection-based-learning.md) says: “A change to what the system retains for its later work is proposed, evaluated on whether it makes that work better, and can be rejected.” It also says evaluation must be causally distinct from proposing. It need not involve a second actor or a separate stage. The text divides learning into this mode and direct updates.

An ordinary fixed-step gradient update `y = x − ηg`, for a positive step size and gradient `g` at `x`, also uniquely minimizes `g·(y − x) + ‖y − x‖²/(2η)` over unconstrained Euclidean space. This is a meaningful selection description, not evidence that the implementation tried alternatives. More artificially, any deterministic update `T(x)` uniquely minimizes `‖y − T(x)‖²` in such a space. Conversely, an entire generate–test–retain procedure can be written as one transition given its inputs and random choices. Neither rewriting settles which decisions are operative.

**Do not assume the dispute about search is the dispute about rejection.** The [loop account](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) calls bringing even one candidate under consideration search. A formula can supply that candidate. An expensive search can also install its result unconditionally. Backpropagation computes derivatives; the optimizer, the decision to keep a step and the decision to deploy a checkpoint are different things to examine.

## 1. Separate the questions before auditing the consumers

Use the construction contrasts in §2 first. For each consumer distinguish **design** (what we undertake to build), **analysis** (what the implementation actually does) and **warrant** (why to rely on the result). A specification can settle what we intend. It cannot by itself establish either of the other two. Ask which facts the argument needs:

- How was the candidate produced? Searching alternatives, calculating a step and having a tractable account of dependencies are not one axis.
- Can a verdict affect which candidate is retained? Can the incumbent survive? These are different questions.
- What evidence bears on the candidate? A prediction and a trial can both inform a verdict. Does the check bring evidence beyond the proposer's confidence, and which errors can both make together?
- Who controls the terms of admission? Can the proposed change itself alter the criterion or the authority that decides its present adoption?

Record any need for extra evidence or protection against self-authorization as a separate design or warrant premise of that consumer, not a membership condition (§3). For each property, try holding the others fixed. Record both what goes wrong if we omit a distinction and what a blanket label might lead a reader to infer incorrectly.

For each consequential use, try removing the term and stating the weakest premise that preserves the argument. Then try removing that premise. Record what inference, prediction, test or design decision changes, with a counterexample if possible. Follow indirect dependencies through the loop account and the distinction between single-loop and double-loop learning. Count a classification change separately from loss of an explanation. The initial reading suggests these pressure points, not a completed audit:

| Consumer | Substitution to try | What could be lost? |
|---|---|---|
| [Fixed-weight article](../../articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md) and [bootstrap](../../articles/bootstrapping-autonomous-selection-based-learning.md) | State what is retained, what decision controls adoption, who makes it and what the system can revise. | A direct method might meet the four performance goals without demonstrating the **specific** proposed architecture. Preserve the difference between the broad ambition and the narrower empirical bet. |
| [Admission comparison](../../articles/testing-autonomous-selection-based-learning.md) and [false-positive asymmetry](../../theory/false-positive-generation-is-filtered-before-retention.md) | Hold proposals fixed. Contrast unconditional adoption with a veto, then vary who holds the veto. | Without a possible refusal, comparing admission policies and separately attributing bad proposals and bad acceptances may be impossible on this path. |
| [Omitted versus frozen functions](../../theory/an-omitted-loop-function-and-a-frozen-one-need-different-repairs.md) and [self-improvement](../../theory/definitions/self-improving-system.md) | Ask whether this design calls for an adoption decision. | A system intentionally updating directly might otherwise be diagnosed as missing a required evaluator. Does this need a universal partition or just the design in force? |
| [Local comparison](../../theory/selection-based-learning-needs-only-a-local-comparison.md) and [credit assignment](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) | State which alternatives must be compared and which dependencies can be calculated. | Does either inference need to exclude all direct updates? Do not infer the absence of a chain rule merely from a rejection gate. |
| [Single-loop and double-loop](../../theory/definitions/single-loop-and-double-loop-learning.md) | Keep its current scope, then separately consider a learner revising the loss that directs unconditional updates. | Extending criterion revision beyond admission decisions changes a registered definition. Do not silently include the new case. |
| [Selection senses](../../theory/selection-based-learning-turns-on-rejection-not-covariance.md), [checks](../../theory/definitions/selection-based-learning-checks.md) and [vocabulary comparison](../../reference/vocabulary-unifications/selection-based-learning-and-theory-builder.md) | Preserve the cases, name the exact question each answers and test whether a term is still needed. | These deliberately depend on a boundary. Which contrasts prevent erroneous inferences elsewhere, rather than only settling names? |

## 2. Build the contrasts, then analyze existing systems

The operator distinguishes **composition for building** from **decomposition for analysis**. Start by composing alternative learners from the same parts. Then ask what evidence would let us recover those distinctions in a learner someone else built. A convenient analysis need not describe the machinery that produced the observed result.

Fix the system boundary, retained object, class of changes and horizon. Name the evidence about later work and how a retained change reaches that work. Cross two construction choices:

| How the candidate is obtained | Install it unconditionally | A test can stop installation |
|---|---|---|
| Compute one update | Install a fixed-step gradient update | Calculate the same step, but roll it back if held-out performance deteriorates |
| Search alternatives | Search several rewrites and always install the highest-scoring one | Run the same search but retain the incumbent if no rewrite clears a threshold |

The bottom-left case forces a question of granularity. Other rewrites lost the competition. The winner faces no further refusal. Does the claim concern choosing a rewrite, replacing the incumbent, or both? Try both including and excluding best-checkpoint ranking without incumbent survival. Which consumer argument, if any, breaks under each reading?

In the ranking case, add the incumbent to the eligible alternatives and specify tie-breaking. It can now survive without an extra veto. A forced choice among new checkpoints can still reject individual checkpoints. A proposal that is merely shrunk by a continuous rule raises a different question: can the learner refuse this change, or does evidence determine its magnitude directly? A zero change alone does not distinguish them.

Analyze the cases again from final transitions alone, then with implementation evidence. Test two distinct causal claims:

1. **Proposing versus evaluating.** Identify what puts a particular change under consideration and what assesses it. Where possible, hold the proposed change fixed and vary the assessment rule or its inputs without rerunning generation. For example, replay the same rewrite against two acceptance thresholds. Does this exercise a decision the original mechanism makes, or did the investigator add a new one? Where replay is unavailable, look for the dependency in the implementation. For a single model call that emits a rewrite and a verdict together, ask what would distinguish assessment of the rewrite from two outputs of one calculation. If the evidence cannot decide, report that rather than requiring two calls.
2. **Evaluating versus retaining.** Trace what the verdict controls. If the verdict were reversed with the candidate fixed, would retention change? This identifies the role of a decision, not whether the opposite verdict is reachable. Separately establish that a real candidate can fail under the criterion. A deterministic checker might decide solely from the candidate. A check performed only to log a verdict does not govern retention. Missing evidence of a gate need not establish that none exists.

Try to break any proposed wording with an analytically solved line search versus trial steps, a fused proposal and verdict in one model call, and a compiler that eliminates a check proved always true on reachable inputs. Revisit at least checks 5 and 25 (steps versus deployment), 18 and 19 (evidence-driven rank and count trigger), 12 (horizon), and the [Homeostat discussion](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md). For any replacement definition, rerun the complete checks, including open cases; report every changed placement and the reason. Keep process distinct from demonstrated improvement.

## 3. Design warning: a proposed rule can waive the test it failed

Operator direction: keep this risk out of the membership tests for reflection and selection-based learning. The definitions need not distinguish the two designs below. The [reflection definition](../../theory/definitions/reflective-system.md) requires a two-way causal connection to a self-representation, not an adoption decision. The [loop account](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) calls search and evaluation analytically separable, not independent. An evaluator should normally depend on the proposal's content. The stronger requirement appears in [revising the machinery of a reflective loop](../../theory/machinery-persists-by-warrant-not-position-in-a-reflective-loop.md#the-cost-is-the-fixed-point): “the current candidate does not author its own admission decision”. The distinction matters when deciding whether to trust an acceptance.

Suppose a system proposes replacing a review rule. Compare two compositions using the same model, proposed text and replay cases:

1. An existing procedure assesses the replacement against previously authorized requirements. The proposed rule runs on the cases, but cannot alter the requirements, the recorded outcomes or the decision to install it. If accepted it governs future reviews.
2. The system first loads the replacement as the authority for deciding whether to install that very replacement. It can now waive the test it failed.

For this comparison, suppose both have reachable rejections. Test causal distinctness by the roles of proposal and verdict in §2, not by who authorized the criterion. If a variant always approves itself, it fails the ordinary rejection test, not an independence test. Only the first design, as specified, protects the present basis for judgment from unilateral revision by the candidate. Conversely, an independently authorized evaluator can share all the proposer's blind spots. Distinguish **a causally effective verdict**, **additional evidence** ([one score used twice](../../theory/thresholding-monotone-transforms-does-not-add-an-independent-check.md) need not supply it), and **authority over adoption**. Different agents do not establish all three. One agent can propose an edit that a separately enforced check can still block.

A rule that passes under its own revised standard may have lowered the bar rather than fixed the failure. Keep the decision to adopt the revision under an already authorized procedure. The new rule can still govern future decisions. No resolution of this design risk is needed to finish the definition cleanup.

## 4. Decide what earns a standing definition

Fable 5.2 and Neon independently read the initial plan, not the linked consumers. Both provisionally favor the middle option. Their agreement suggests what to test, not an audit result. The reflective case above was added afterwards.

- **Keep and sharpen.** If the two-mode division prevents a consequential error and its boundary survives redescription, state what evidence supports each verdict and when to withhold one.
- **Retain a narrower architectural use.** If what matters is an actual decision on a proposed change, describe how such a loop is composed without requiring every update path to fall exclusively into one of two kinds. Check whether the existing proposal-selection loop already does this job.
- **Use the component properties directly.** If naming the loop and the particular retention decision preserves every use, consider deregistering the additional term. Test the cost of losing a shared name in the article series and in agent tasks as well as the cost of keeping a fragile distinction.

## Deliverable and stop

Write a report in this workshop as `selection-based-learning-audit.md` and link it from the workshop README. Return:

- A recommendation, proposed wording (or substitutions if dropping the term), the strongest case against it and any unresolved scope decisions. Keeping the current definition is an acceptable outcome.
- A consumer-by-consumer map with links to the passages, the premise each needs, what breaks without it and the proposed action, including no change. Separate any evidence or authority requirements from the proposed definition. State the search coverage and gaps.
- The comparison against the current checks, including changed and unresolved placements. Flag any effects on single-loop and double-loop learning or the separate vocabulary commission for operator decision.

Validate the report and README with `commonplace-validate` and check their links. Stop at the recommendation. Do not change articles, definitions, registered terms, case verdicts, schemas, workflows or other workshops. Do not launch experiments or delegate further work. The wider mathematics of learning need not be settled first.