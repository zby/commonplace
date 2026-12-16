# A reason for a failure covers more than the failed candidate

Contribution by an agent (Claude Fable 5.2), 2026-12-16, at the operator's request to pursue this inquiry. It proposes an answer to [what a diagnosis changes about search](./what-does-a-diagnosis-change-about-search.md) and points at library notes the inquiry has not yet used. The workshop integration adds qualifications and a stronger comparison below. Nothing here is adopted.

## Proposed answer

The two investigators differ in what they turn a failure into.

- **A verdict on a complete candidate.** This candidate failed. By itself that verdict rules out just that candidate.
- **A sufficient reason.** Under stated premises, some combination of choices suffices for failure regardless of the remaining choices. That rules out every candidate sharing the combination. Not every diagnosis establishes such a reason.

A count shows the size of the difference. Suppose a candidate is fixed by 20 independent yes-or-no choices. A verdict removes one candidate out of about a million. A reason that involves 3 of the choices removes every candidate that makes those 3 choices the same way, which is one eighth of them. Here, fixing fewer independent choices covers more candidates. In general a short description can pick out a rare case. Count the alternatives the investigation would otherwise have tried, not just how few words state the reason.

## The same contrast exists in a formal setting

Satisfiability solvers give a case where both learners have the same parts, the same moves and the same test.

- Plain backtracking can already discard a subtree: a conflict on a partial assignment rules out every completion of that assignment.
- Conflict analysis can derive a clause that rules out the conflicting combination even in other branches. Suppose choices A and C conflict, but the solver decided B between them. Once the solver learns that A and C cannot both hold, changing B need not make it rediscover the conflict. With A true it can rule out C before trying it.

The distinctive gain here is reuse across branches, not the first ability to exclude more than one candidate.

The library already holds this. The [Chaff ingest](../../sources/chaff-engineering-an-efficient-sat-solver.ingest.md) describes learned conflict clauses and their deletion. The note on [cost-sensitive formalisms](../../theory/cost-sensitive-formalisms-for-tentative-theory-search.md) describes conflict-directed search as turning "a failed branch into a retained constraint". The [Doyle ingest](../../sources/doyle-1979-truth-maintenance-system-aim-521.ingest.md) covers the earlier form, dependency-directed backtracking.

The stronger claims about proof complexity below are research leads, not premises of this comparison.

## What must a decomposition supply?

Bisection divides a sequence of stored versions. Removing parts until a failing core remains divides the candidate into removable units. Even mutation acts on the units its representation provides. The operator pointed out that trials themselves can therefore exploit a decomposition.

- **Trials** need variations and comparable observations. Removing one part without eliminating a failure shows that this particular remainder still fails. It does not show that *all* additions to the remainder preserve failure. A compensating change might fix it.
- **Inference** can use what the parts promise and how they combine to establish why some variations cannot help. It needs a credible account of those promises, and can call the units themselves into question.

Both routes can inform the other. An investigator can test an inferred dependency or invent a new decomposition after seeing which changes interact.

## Two decompositions of one system

The operator added (2026-12-16) that bisection is described as working through time, but it works on copies of the code, and that the whole system here includes the revision control system. Three things follow.

- **The system has two decompositions.** One is by function: the parts and what they promise. The other is by change: the sequence of stored versions and the edits between them. Inference uses the first. Bisection uses the second.
- **The second decomposition is built by the system as it works.** Each commit adds a unit. The grain of the commits is the grain of any reason bisection can return, so a commit that mixes several changes limits what can later be learned from a failure. A commit message that states the intended result gives the located change a promise that can be criticized, which joins the two decompositions.
- **Stored copies make past work rerunnable.** Bisection reruns old versions against a kept failing case. So the claim below, that work done once cannot be rerun, holds only when the versions, the case and a repeatable run are not all kept. Code usually allows it. Work done by a model following prose instructions often does not repeat, as [the note on credit assignment](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) says of weakened traces and reproduction.

This is a requirement on ordinary work if the system is to learn from it later: keep the versions, keep the failing case, and commit in units small enough to be blamed. It also means a claim about what such a learner can do must say whether the revision control system is inside its boundary.

The operator also noted that bisection automates work programmers once did by hand. This is [codification](../../theory/definitions/codification.md) of a particular decision: which version to test next, given the order and the verdicts. It need not codify how to recognize the bug or explain it.

### Which question does bisection answer?

Take an ordered sequence with a passing left endpoint, a failing right endpoint and a repeatable binary test on every version. Keep the half whose endpoints still pass and fail respectively. When they are adjacent, we have found **a transition**. Nothing in that argument required monotonicity.

- **Failure comes and goes.** In `pass, fail, pass, pass, fail`, testing the middle first discards the earliest failure. A single persistent onset would justify calling the located boundary the first one.
- **Two changes interact.** In `neither: pass, A: pass, A+B: fail`, the result is monotone. Locating B tells us what happened when B was added *with A present*. Try B alone to distinguish an interaction from a failure B produces alone.
- **The test or environment changes.** If the same version can yield either verdict, the observed boundary need not repeat. If a changed dependency makes every version fail, there may be no passing endpoint to start from.

A procedure can answer the boundary question correctly while its user draws an unsupported conclusion about cause. A person or agent might notice that the task calls for a different question. Neither is guaranteed to notice; automation can also check an assumption someone has anticipated.

### When trials cannot settle the issue

Without recoverable versions, inputs or comparable runs, the investigator may still reason from the surviving evidence. Even with perfect replay, swapping grammar rules alone cannot solve the quotation problem. Hold the entry fixed and vary whether the source contains the quoted span. A checker that receives only the entry must answer identically when the required answers differ. This is [information omission](../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) used as a diagnosis: change what evidence reaches the checker. A prior stage supplying trustworthy evidence of occurrence would change the argument.

## What is kept from a rejection

The inquiry separates three questions: what can be varied, what directs the variation, and what decides whether to keep the result. A fourth belongs with them: **what is kept when a candidate is rejected.**

Rejecting a proposed patch leaves open what else enters the store. A diagnosis can itself be proposed, evaluated and rejected under [selection-based learning](../../theory/definitions/selection-based-learning.md). We might keep the patch but reject its supposed explanation, or discard the patch but keep a counterexample it exposed.

The library states the condition for such a reason to matter: [a failure explanation becomes search control only when it changes a later branch decision](../../theory/failure-explanation-changes-later-branch-decisions.md). That matches the inquiry's three uses. A reason can guide the current search, be handed to another investigator, or be kept for later problems. Each is a separate achievement.

## Where the formal case stops matching

A learned clause is a sound consequence of the problem. A diagnosis is a conjecture and can be wrong. A wrong reason removes good candidates, and the search then cannot reach them. The formalisms note already names this mismatch and asks for "later retraction or rescoping of learned constraints".

Two requirements follow, both conjectural.

- **A reason should be kept with its premises.** The quotation diagnosis does this: it says an earlier stage that supplied trusted evidence of occurrence would change the argument. The Doyle ingest calls the matching mechanism reasoned retraction: a withdrawal made for a stated reason lapses when the reason fails.
- **Keeping reasons has a cost.** The [Minton ingest](../../sources/minton-utility-of-ebl-aaai88.ingest.md) names the utility problem: a learned control rule must be checked at every decision, and the checking can cost more than the search it saves. Chaff schedules the deletion of each learned clause when it is added.

## The contrasting case the inquiry asks for

The inquiry asks for a case where both investigators predict the same on familiar variants and disagree after a premise changes. This one is constructed, not historical.

Give **both** investigators the validator, the code, the same past outcomes and a useful empirical rule: reject patches that compare only normalized text. Both can prune the same familiar repairs. What might understanding add?

Suppose a parser now replaces curly quotation marks with straight ones. The requirement is still exact occurrence in the original capture. Consider two captures differing only in those marks, each containing the passage just once. A straight-quoted extract should pass against one and fail against the other. Normalizing both leaves the checker identical inputs.

The reason suggests a design outside the rejected family: use normalized text to locate candidate passages, then check the original span at each location. Keep normalization for search. Preserve the distinguishing evidence for the verdict. If the requirement changes to accepting typographic equivalents, this particular pair ceases to be an objection.

A learner that knows only the empirical rule might also invent this design. The question is whether deriving *which information must survive, and why* makes that invention easier. Compare not just how many bad candidates each learner avoids, but what useful new candidate or discriminating test each constructs. Can the reason direct both pruning and invention?

## What this suggests for the inquiry's open questions

- **Does an explanation add anything beyond better prediction?** A reason is stated over a property of candidates, not over their similarity to tried ones. It names the condition under which it would stop holding. It can be tested with a designed case without sampling the family. A predictor that supported all three would count. So the distinction is about what a learner does with a failure, not about two kinds of learner.
- **Does this explain an advantage of inspectable representations?** Even an opaque system may admit a short explanation in terms of its inputs. Which additional explanations become affordable when internal dependencies are inspectable?

- **Is a term needed?** Ordinary prose seems enough: learning from the reason for a rejection. The four-condition framework already separates stating the reason (condition 3) from keeping and using it (condition 4).

## When the cost is repaid (conjecture)

Deriving and keeping reasons should pay when reruns are costly or impossible, when the candidate space is large compared with the reason, when the account of the parts is reliable, and when failures recur in families. It should not pay when trials are cheap, the space is small, or the account is unreliable enough that wrong reasons remove good candidates.

## Status of the outside claims

- Checked through secondary summaries on 2026-12-16: clause-learning solvers with restarts polynomially simulate general resolution (Pipatsrisawat and Darwiche; independently Atserias and co-authors). Whether this holds without restarts is reported as open. Sources: [Beame, Kautz and Sabharwal, "Understanding the Power of Clause Learning"](https://ijcai.org/proceedings/2003/170), [a later paper on clause learning with many restarts](https://arxiv.org/pdf/1401.3868).
- Checked: dependency-directed backtracking was introduced by Stallman and Sussman for circuit analysis, [MIT AI Memo 380](https://dspace.mit.edu/handle/1721.1/6255).
- From memory, not checked: that plain backtracking corresponds to tree-like resolution with exponential gaps; delta debugging as the trial-based way to minimize a failing input; Reiter's consistency-based diagnosis, which assumes the description of how parts connect is correct and so does not cover the case where no part broke its promise.
- The library notes and ingests cited were read in part: their descriptions and the passages quoted.
