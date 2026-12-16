# A reason for a failure covers more than the failed candidate

Contribution by an agent (Claude Fable 5.2), 2026-12-16, at the operator's request to pursue this inquiry. It proposes an answer to [what a diagnosis changes about search](./what-does-a-diagnosis-change-about-search.md) and points at library notes the inquiry has not yet used. It is a working argument. Nothing here is adopted.

## Proposed answer

The two investigators differ in what they turn a failure into.

- **A verdict.** This candidate failed. The verdict covers one candidate.
- **A reason.** Some part of the candidate is enough to produce the failure. The reason covers every candidate that shares that part.

A count shows the size of the difference. Suppose a candidate is fixed by 20 independent yes-or-no choices. A verdict removes one candidate out of about a million. A reason that involves 3 of the choices removes every candidate that makes those 3 choices the same way, which is one eighth of them. The smaller the reason, the more it covers.

So the second investigator did not only find the patch. It also holds a statement about variants nobody tried. That answers the question the inquiry poses in its first section.

## The same contrast exists in a formal setting

Satisfiability solvers give a case where both learners have the same parts, the same moves and the same test.

- A solver with plain backtracking records that the current assignment failed and undoes its latest decision.
- A solver with conflict analysis works out which earlier decisions were enough for the failure, stores that as a new constraint, and returns to the decision the constraint implicates.

The library already holds this. The [Chaff ingest](../../sources/chaff-engineering-an-efficient-sat-solver.ingest.md) describes learned conflict clauses and their deletion. The note on [cost-sensitive formalisms](../../theory/cost-sensitive-formalisms-for-tentative-theory-search.md) describes conflict-directed search as turning "a failed branch into a retained constraint". The [Doyle ingest](../../sources/doyle-1979-truth-maintenance-system-aim-521.ingest.md) covers the earlier form, dependency-directed backtracking.

The formal setting also shows the advantage is not only fewer trials on average. Solvers that learn clauses and restart can simulate general resolution, a stronger proof system. The agent recalls that plain backtracking corresponds to a weaker, tree-shaped form, with known exponential gaps. See the status section for what was checked.

## Every reason needs a decomposition; the two ways need different things from it

The inquiry rightly says bisection can isolate a change without explaining it. So a small reason is not the mark of the explainer. There are two ways to get one.

- **By more trials.** Remove or swap parts and rerun until a small failing core remains.
- **By inference.** Use what the parts promise and how they combine to derive which choices suffice for the failure.

The operator pointed out (2026-12-16) that bisection is itself a decomposition. That is right, and it corrects an earlier wording here that set trials against "inference through the decomposition". Bisection divides the stored copies of the system, not time: it compares versions that the revision control system kept (see the next section). Removing parts until a failing core remains divides the candidate into removable units. Even mutation acts on the units its representation provides. So no route to a reason avoids a decomposition, and a reason can be no finer than the units the decomposition offers.

The two ways differ in what they ask of the decomposition.

| | Trials | Inference |
|---|---|---|
| What the decomposition must supply | Units that can be removed or exchanged one at a time | What each unit promises and how the units combine |
| What else is needed | A failure that can be rerun; for bisection also a working version and an order | An account of the parts that is good enough |
| What the result says | Where the failure enters | Which promise or connection is insufficient, and why |

## Two decompositions of one system

The operator added (2026-12-16) that bisection is described as working through time, but it works on copies of the code, and that the whole system here includes the revision control system. Three things follow.

- **The system has two decompositions.** One is by function: the parts and what they promise. The other is by change: the sequence of stored versions and the edits between them. Inference uses the first. Bisection uses the second.
- **The second decomposition is built by the system as it works.** Each commit adds a unit. The grain of the commits is the grain of any reason bisection can return, so a commit that mixes several changes limits what can later be learned from a failure. A commit message that states the intended result gives the located change a promise that can be criticized, which joins the two decompositions.
- **Stored copies make past work rerunnable.** Bisection reruns old versions against a kept failing case. So the claim below, that work done once cannot be rerun, holds only when the versions, the case and a repeatable run are not all kept. Code usually allows it. Work done by a model following prose instructions often does not repeat, as [the note on credit assignment](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) says of weakened traces and reproduction.

This is a requirement on ordinary work if the system is to learn from it later: keep the versions, keep the failing case, and commit in units small enough to be blamed. It also means a claim about what such a learner can do must say whether the revision control system is inside its boundary.

The operator also noted (2026-12-16) that bisection is a good example of an automated procedure for something programmers previously did by hand. What made it automatable is visible: stored versions, an order on them, a test that returns pass or fail, and the assumption that the failure entered once and stayed. Given those, locating the change needs no judgment. What stayed with the programmer is also visible: writing the test that says what counts as failing, explaining why the located change causes the failure, and choosing the repair. So the example marks a line inside diagnosis. Locating over a supplied decomposition can become a mechanical procedure. Supplying the decomposition and the verdict, and explaining the result, did not. In the KB's terms this is a case of [codification](../../theory/definitions/codification.md); the agent has read only that definition's description.

### The assumption bisection rests on

The operator marked this as important (2026-12-16). Bisection is correct only if the failure entered at one version and every later version has it. The assumption can fail in at least four ways.

- **The failure came and went.** It was introduced, repaired and introduced again. Bisection finds one of the entries, not necessarily the one behind the current failure.
- **Two changes are needed together.** Each is harmless alone. Bisection blames whichever came second, although neither change is at fault alone.
- **The test does not repeat.** A version that sometimes passes can be marked good, and the search then goes to the wrong half.
- **The cause is outside the stored versions.** A dependency, the data or the environment changed. Every stored version now fails, or none does.

Two things make this matter beyond bisection.

First, the procedure returns an answer in every one of these cases and gives no sign that its assumption failed. With a repeatable test it does return a real boundary, a version that fails whose predecessor passed. What becomes unsupported is the step from that boundary to "this change caused the failure". A programmer searching by hand might notice the odd pattern. The automated procedure does not. So automating a method fixes its assumption in place and removes the observer who could have seen it break.

Second, the same assumption appears in the decomposition by function. Asking which part broke its promise assumes the failure belongs to one unit. The inquiry's main case is the one where it does not: every part kept its promise and the failure lay in how they were combined. "Two changes needed together" is that case in the decomposition by change. In both decompositions a procedure that locates a unit cannot report a failure of composition.

This supports the earlier point that a reason should be kept with its premises. A located change is a reason whose premise is that the failure entered once and stayed.

This is where the comparison stops being symmetric.

1. **When the failure cannot be rerun.** A system that learns from its ordinary work meets each task once. Where the versions and the case were not kept, or the run does not repeat, trials are unavailable and inference is the only way to get more than a verdict from one failure.
2. **When the reason lies outside the space of candidates.** In the quotation case every grammar-only checker fails, because none receives the source. No amount of removing and swapping grammar rules finds a failing core, since every member of the space fails. Search inside the space sees only that scores stop rising. The argument "hold the entry fixed and vary the source" shows the whole space is inadequate and names what is missing.

The library has the second point from the other side. [Learning inside a fixed decomposition inherits its mistakes](../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) calls it an information omission: when every available signal represents two situations identically, "more data and a better optimizer" cannot recover the distinction. That note states it as a limit on a learner. Here the learner uses the same argument as a diagnosis. This is what the inquiry's conjecture calls changing the problem searched over.

## What is kept from a rejection

The inquiry separates three questions: what can be varied, what directs the variation, and what decides whether to keep the result. A fourth belongs with them: **what is kept when a candidate is rejected.**

Under [selection-based learning](../../theory/definitions/selection-based-learning.md) a rejected change simply does not enter the retained store. A reason is something a rejection adds to the store. This is the difference between a retained winner and a retained criticism.

The library states the condition for such a reason to matter: [a failure explanation becomes search control only when it changes a later branch decision](../../theory/failure-explanation-changes-later-branch-decisions.md). That matches the inquiry's three uses. A reason can guide the current search, be handed to another investigator, or be kept for later problems. Each is a separate achievement.

## Where the formal case stops matching

A learned clause is a sound consequence of the problem. A diagnosis is a conjecture and can be wrong. A wrong reason removes good candidates, and the search then cannot reach them. The formalisms note already names this mismatch and asks for "later retraction or rescoping of learned constraints".

Two requirements follow, both conjectural.

- **A reason should be kept with its premises.** The quotation diagnosis does this: it says an earlier stage that supplied trusted evidence of occurrence would change the argument. The Doyle ingest calls the matching mechanism reasoned retraction: a withdrawal made for a stated reason lapses when the reason fails.
- **Keeping reasons has a cost.** The [Minton ingest](../../sources/minton-utility-of-ebl-aaai88.ingest.md) names the utility problem: a learned control rule must be checked at every decision, and the checking can cost more than the search it saves. Chaff schedules the deletion of each learned clause when it is added.

## The contrasting case the inquiry asks for

The inquiry asks for a case where both investigators predict the same on familiar variants and disagree after a premise changes. This one is constructed, not historical.

Both investigators have installed the occurrence check. One kept the validator. The other kept the validator and the reason: the verdict must depend on the source text as captured.

Then the capture step changes. It now normalizes quotation marks and whitespace, and the extract is normalized the same way before comparison.

- On every stored case both predict a pass, and both are right.
- The first investigator has nothing to try. No score has moved.
- The second predicts a new failure: an extract that silently repairs a capture artifact now passes, because both sides were repaired alike. It would test one extract against the unnormalized capture.

The difference is not in predictions about known cases. It is in which changes to the procedure each investigator treats as relevant.

## What this suggests for the inquiry's open questions

- **Does an explanation add anything beyond better prediction?** A reason is stated over a property of candidates, not over their similarity to tried ones. It names the condition under which it would stop holding. It can be tested with a designed case without sampling the family. A predictor that supported all three would count. So the distinction is about what a learner does with a failure, not about two kinds of learner.
- **Does this explain an advantage of inspectable representations?** A reason can be smaller than the candidate only if the candidate has nameable parts. With opaque weights a failure yields sensitivities, not a set of choices that suffice for it. This is a conjecture about the main article's bet on localized forms.
- **Is a term needed?** Ordinary prose seems enough: learning from the reason for a rejection. The four-condition framework already separates stating the reason (condition 3) from keeping and using it (condition 4).

## When the cost is repaid (conjecture)

Deriving and keeping reasons should pay when reruns are costly or impossible, when the candidate space is large compared with the reason, when the account of the parts is reliable, and when failures recur in families. It should not pay when trials are cheap, the space is small, or the account is unreliable enough that wrong reasons remove good candidates.

## Status of the outside claims

- Checked through secondary summaries on 2026-12-16: clause-learning solvers with restarts polynomially simulate general resolution (Pipatsrisawat and Darwiche; independently Atserias and co-authors). Whether this holds without restarts is reported as open. Sources: [Beame, Kautz and Sabharwal, "Understanding the Power of Clause Learning"](https://ijcai.org/proceedings/2003/170), [a later paper on clause learning with many restarts](https://arxiv.org/pdf/1401.3868).
- Checked: dependency-directed backtracking was introduced by Stallman and Sussman for circuit analysis, [MIT AI Memo 380](https://dspace.mit.edu/handle/1721.1/6255).
- From memory, not checked: that plain backtracking corresponds to tree-like resolution with exponential gaps; delta debugging as the trial-based way to minimize a failing input; Reiter's consistency-based diagnosis, which assumes the description of how parts connect is correct and so does not cover the case where no part broke its promise.
- The library notes and ingests cited were read in part: their descriptions and the passages quoted.
