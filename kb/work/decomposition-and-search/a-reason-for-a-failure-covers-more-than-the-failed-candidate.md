# What a reason for failure tells us beyond the verdict

Contribution by an agent (Claude Fable 5.2), 2026-12-16, at the operator's request to pursue this inquiry. It proposes an answer to [what a diagnosis changes about search](./what-does-a-diagnosis-change-about-search.md) and points at library notes the inquiry has not yet used. The workshop integration adds qualifications and a stronger comparison below. Nothing here is adopted.

## Proposed answer

The two investigators differ in what they turn a failure into.

- **A verdict on a complete candidate.** This candidate failed. By itself that verdict rules out just that candidate.
- **A sufficient reason.** Under stated premises, some combination of choices suffices for failure regardless of the remaining choices. That rules out every candidate sharing the combination. Not every diagnosis establishes such a reason.

A count shows the size of the difference. Suppose a candidate is fixed by 20 independent yes-or-no choices. A verdict removes one candidate out of about a million. A reason that involves 3 of the choices removes every candidate that makes those 3 choices the same way, which is one eighth of them. Here, fixing fewer independent choices covers more candidates. In general a short description can pick out a rare case. Count the alternatives the investigation would otherwise have tried, not just how few words state the reason.

Coverage is only one possible gain. A [minimal conflict excluding just one tuple](./examples/derive-exchangeable-blocks-from-conflicts.md#the-hard-part-has-moved) can still tell us that no two nonempty groups of settings are freely exchangeable across all acceptable parents. That inference needs evidence that every proper restriction admits a successful completion; the verdict on the tuple alone does not supply it.

## The same contrast exists in a formal setting

Satisfiability solvers give a case where both learners have the same parts, the same moves and the same test.

- Plain backtracking can already discard a subtree: a conflict on a partial assignment rules out every completion of that assignment.
- Conflict analysis can derive a clause that rules out the conflicting combination even in other branches. Suppose choices A and C conflict, but the solver decided B between them. Once the solver learns that A and C cannot both hold, changing B need not make it rediscover the conflict. With A true it can rule out C before trying it.

The distinctive gain here is reuse across branches, not the first ability to exclude more than one candidate.

The library already holds this. The [Chaff ingest](../../sources/chaff-engineering-an-efficient-sat-solver.ingest.md) describes learned conflict clauses and their deletion. The note on [cost-sensitive formalisms](../../theory/cost-sensitive-formalisms-for-tentative-theory-search.md) describes conflict-directed search as turning "a failed branch into a retained constraint". The [Doyle ingest](../../sources/doyle-1979-truth-maintenance-system-aim-521.ingest.md) covers the earlier form, dependency-directed backtracking.

The stronger claims about proof complexity below are research leads, not premises of this comparison.

### What the source on clause learning proves

Added 2026-12-16 after ingesting [Beame, Kautz and Sabharwal 2003](../../sources/beame-kautz-sabharwal-power-of-clause-learning.ingest.md). It turns the research leads above into statements with conditions.

- **The gain is in reuse, and the paper says so.** "The weakness of the tree-resolution proofs that DPLL finds is that they do not reuse derived clauses." The ingest adds that the inference made at the moment of failure is weak: plain backtracking could derive the same clause at that point. What is proved to matter is keeping the clause and using it in later branches. This agrees with the paragraph above and with the question this file raises about what is kept from a rejection.
- **Learning with restarts is as strong as general resolution, under conditions.** The ingest reports four: the scheme always learns a clause not already known, restarts are unlimited, the order of branching is read off a proof that is already known, and the size grows by at most a factor of the number of variables.
- **The result is about proof size, not about finding the proof.** The paper says proof complexity "says nothing about how difficult it is to find shortest proofs". So "more powerful" means shorter refutations exist under an ideal order of decisions. A solver must still find them. In the paper's one experiment, learning alone failed on large instances that learning with a supplied order solved.
- **Plain backtracking and tree-like proofs.** The paper cites, and does not prove, that plain backtracking yields tree-like proofs and that these "must sometimes be exponentially larger". It claims the first proof that clause learning is exponentially stronger than tree-like resolution.
- **A correction to this file's wording.** "Which decisions sufficed" describes one learning scheme. Other schemes cut the record of the conflict nearer to the conflict and store implied assignments as well.
- **Everything rests on soundness.** Each learned clause follows from clauses already known. That is why a learned clause can be kept with no record of where it came from, reused after a restart, and never withdrawn. The framework has no step for retracting a clause. A diagnosis is a conjecture, so this is the point where the formal case gives no guidance, as a later section says.

The second and third points limit what this file may claim. Reusing reasons can make short solutions exist where none existed without reuse. It does not show that a learner will find them, and the favourable result assumes good choices about what to try next.

## What must a decomposition supply?

Bisection divides a sequence of stored versions. Removing parts until a failing core remains divides the candidate into removable units. Even mutation acts on the units its representation provides. The operator pointed out that trials themselves can therefore exploit a decomposition.

- **Trials** need variations and comparable observations. Removing one part without eliminating a failure shows that this particular remainder still fails. It does not show that *all* additions to the remainder preserve failure. A compensating change might fix it.
- **Inference** can use what the parts promise and how they combine to establish why some variations cannot help. It needs a credible account of those promises, and can call the units themselves into question.

Both routes can inform the other. An investigator can test an inferred dependency or invent a new decomposition after seeing which changes interact.

## What the development system adds to the program

The operator added (2026-12-16) that bisection is described as working through time, but it works on copies of the code, and that the whole system here includes the revision control system. Three things follow.

- **Name the whole.** The current program has components whose rules and coupling can explain its behavior. A sequence of edits describes how it was made, not a second system decomposition of that program. In the larger development system a version store, checkout operation and test runner can supply earlier implementations for comparison.
- **Ordinary work supplies the comparison points.** Each commit adds a recoverable state. Bisection over commits cannot separate edits bundled into one commit. A message stating an intended result gives the investigator a promise to test against the located change.
- **Stored copies make past work rerunnable.** Bisection reruns old versions against a kept failing case. So the claim below, that work done once cannot be rerun, holds only when the versions, the case and a repeatable run are not all kept. Code usually allows it. Work done by a model following prose instructions often does not repeat, as [the note on credit assignment](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) says of weakened traces and reproduction.

This is a requirement on ordinary work if the system is to learn from it later: keep the versions, keep the failing case, and commit in units small enough to be blamed. It also means a claim about what such a learner can do must say whether the revision control system is inside its boundary.

The operator also noted that bisection automates work programmers once did by hand. This is [codification](../../theory/definitions/codification.md) of a particular decision: which version to test next, given the order and the verdicts. It need not codify how to recognize the bug or explain it.

### Which question does bisection answer?

Take an ordered sequence with a passing left endpoint, a failing right endpoint and a repeatable binary test on every version. Keep the half whose endpoints still pass and fail respectively. When they are adjacent, we have found **a transition**. Nothing in that argument required monotonicity.

- **Failure comes and goes.** In `pass, fail, pass, pass, fail`, testing the middle first discards the earliest failure. A single persistent onset would justify calling the located boundary the first one.
- **Two changes interact.** In `neither: pass, A: pass, A+B: fail`, the result is monotone. Locating B tells us what happened when B was added *with A present*. Try B alone to distinguish an interaction from a failure B produces alone.
- **The test or environment changes.** If the same version can yield either verdict, the observed boundary need not repeat. If a changed dependency makes every version fail, there may be no passing endpoint to start from.

A procedure can answer the boundary question correctly while its user draws an unsupported conclusion about cause. A person or agent might notice that the task calls for a different question. Neither is guaranteed to notice; automation can also check an assumption someone has anticipated.

### What the source on finding failure-inducing changes says

Added 2026-12-16 after ingesting [Zeller 1999](../../sources/zeller-yesterday-my-program-worked-delta-debugging.ingest.md). The paper corrects part of this file's first account of bisection, which said that locating a change assumes the failure "entered once and stayed" and fails otherwise.

- **Those conditions limit ordered search, not search over changes as such.** The paper does not assume the changes are ordered. Its algorithm tests subsets of changes. Search over an ordered history is the special case.
- **"Stayed" and "once" are two named properties.** Monotony: a configuration that contains a failing set of changes also fails. Unambiguity: the failure is caused by one set of changes. With a third, consistency, they are required only for the guarantee that the result is minimal. Without them the algorithm "still returns a failure-inducing change set, although it may not be minimal".
- **Changes that fail only together are handled, at a cost.** When both halves pass, the algorithm searches each half with the other applied. The ingest reports that the cost rises from logarithmic to linear in the number of changes.
- **A test can have a third outcome.** A combination of changes may not build or run, so the outcome "cannot be determined". The paper calls this "the most important practical problem in delta debugging".
- **Finer changes cut both ways.** They give a smaller result and more combinations that cannot be tested.
- **Tests that do not repeat are outside the paper.** It treats the test as a function of the configuration. So this file's point about unrepeatable runs has no support from this source.
- **The paper's own example shows a located change that is not the defect.** The change it isolates in one debugger is a corrected string. The failure arose because another program "could not" parse the new string. The algorithm returned a change; the paper's author supplied the diagnosis.

The last point supports the section above: the procedure answers which change, and the reason lies elsewhere. The first three weaken an earlier claim here, since trials can find a small failing set under weaker assumptions than bisection needs.

### What the formal theory of diagnosis says

[Reiter 1987](../../sources/reiter-theory-of-diagnosis-from-first-principles.ingest.md#quotes) asks which assumptions of normal operation can be given up to restore consistency with an observation. A candidate diagnosis need not identify a part that actually failed.

- **What it takes as given.** A description of how each component behaves when it is not abnormal and how the components connect, a fixed list of components, and an observation.
- **What it returns.** A diagnosis is an inclusion-minimal set of components such that assuming exactly those abnormal is consistent with the description and the observation. No proper subset suffices; diagnoses can differ in size. The ingest reports the paper's theorem that the diagnoses are the minimal sets that intersect every conflict set, where a conflict set is a set of components that cannot all be normal.
- **The description is never a suspect.** Only assumptions that a component is normal are withdrawn. This confirms the claim this file made from memory. The paper states one such limit itself: bridge faults in circuits are "beyond the capabilities of our theory because our theory requires a fixed, a priori enumeration of the system components which might fail".

Distinguish three implications of Propositions 3.1 and 3.2 and the fixed component list:

- **Empty diagnosis.** If the observation fits normal operation, the only diagnosis is the empty set. A mistaken description can also fit the observations. If it fits them only after relaxing some normality assumptions, it can misdirect suspicion toward components.
- **No diagnosis.** If the description and observations are inconsistent even without assuming normal operation, no choice of abnormal components restores consistency. This does not tell us which premise to revise or whether the observation is reliable.
- **The limit comes from how the system is modelled.** A connection can be listed as a component and given its own normality assumption. That works only for connections someone foresaw.

Two further points bear on the inquiry. A diagnosis says which promises to drop, not what went wrong, unless the description also states how parts fail. And with several faults a new measurement can create new diagnoses, which the paper says "precludes a divide-and-conquer approach". That is the formal counterpart of the weaker guarantees Zeller gives when changes interact.

For the quotation case, suppose the description says exactly that the checker accepts well-formed entries. A well-formed fabricated quotation passing the check fits normal operation: **empty diagnosis**. Add the unconditional axiom that every accepted quotation occurs in the source, together with a reliable observation that this one did not: **no diagnosis**. Make occurrence a conditional promise of a normally functioning checker instead, and questioning its normality becomes possible. The bad extract alone does not choose between these accounts.

### What Lakatos says a counterexample does to an argument with parts

Added 2026-12-16 after ingesting [Lakatos 1963, Part I](../../sources/lakatos-proofs-and-refutations-i.ingest.md). Only the first of four parts was captured, and it covers less than this file's author expected.

- **A proof decomposes a conjecture, and that gives criticism more targets.** In the dialogue the proof is described as "a decomposition of the original conjecture into subconjectures or lemmas", and the Teacher says "this decomposition of the conjecture suggested by the proof opens new vistas for testing". This is the inquiry's point about decomposition, made for mathematical proof.
- **Two kinds of counterexample.** A local counterexample refutes a lemma. A global one refutes the conjecture. A counterexample that is local but not global criticizes the proof and leaves the conjecture standing.
- **One worked case supports this file's claim.** The ingest reports that a hollow cube is both global and local, and that a participant traces the failure of the conjecture for that solid to the first lemma.
- **The inquiry's main case is not treated in this part.** The Teacher says that if the conjecture is false he expects "at least one of the subconjectures" to be false (the scan cuts the end of that line). The part ends before that expectation is tested. A counterexample that refutes the conclusion and none of the stated lemmas, and the method called lemma-incorporation, appear here only as headings in the table of contents.

The ingest lists four limits on carrying this over. A repair can empty a part: one lemma is restated so that it asserts a result exists without constructing it. A counterexample locates a fault only after the participants agree what the terms mean. The parts available for diagnosis come from the chosen proof, not from the conjecture. And Lakatos's counterexamples are objects anyone can inspect, while showing that a part of a working procedure kept its promise is itself fallible.

So Part I may be cited for decomposition giving criticism targets and for the local and global distinction. The case of a failure with no faulty part is in Part III.

### What Lakatos says when no stated part is at fault

Added 2026-12-16 after ingesting [Lakatos 1963, Part III](../../sources/lakatos-proofs-and-refutations-iii.ingest.md), which opens with the section on counterexamples that are global but not local.

- **The case.** A participant reports that the cylinder refutes the theorem: "Although it satisfies both lemmas, it is not Eulerian." In the dialogue this shows that the list of lemmas is incomplete, not that a stated lemma is false.
- **Where the missing assumption was.** The ingest reports two hidden lemmas. One sat in an inference between parts: the class had dropped a lemma because it seemed to follow from the other two, and that derivation assumed something unstated. One sat inside a stated part, which was satisfied in an empty way while the next step needed more. The first is the inquiry's main case, in a primary text.
- **What is done with it.** The rule given is to "add to your proof-analysis a suitable lemma that will be refuted by" the counterexample, and to make that lemma a condition of the improved conjecture.
- **The failure does not point at the assumption.** One participant says any lemma the counterexample refutes would do. Another objects that then "a lemma like 'All polyhedra have at least 17 edges' would take care of the cylinder". The lemma has to belong to the proof, and it is found by inspecting the proof again with the counterexample in hand.

In this argument, if both stated lemmas hold but the conclusion fails, the lemmas do not suffice. The counterexample does not identify a missing premise. A further inspection can propose one and ask where the proof needs it. An arbitrary restriction excluding the counterexample could silence the objection without explaining the inference.

Do not transfer that conclusion to every system that misses a goal. A correct account can predict the unwanted behavior. If two outputs must equal the same setting, requiring one to be zero and the other one is [infeasible in this family](./examples/shared-parameters-and-paths.md#a-conflict-that-no-step-size-repairs). Nothing is missing from the account. The intervention is to change the binding or reconsider the requirements, not to find a malfunction.

Three further points from the ingest.

- **A standard, not a check.** The dialogue arrives at the requirement that every counterexample to the conclusion should also refute some stated lemma. Whether a counterexample is global but not local depends on the current list of lemmas, and one participant says refutations may stop and "we shall not know when".
- **Repair by adding a condition narrows the claim.** A later rule answers this by replacing the refuted lemma instead. For a working procedure the difference matters more: the procedure usually still has to handle the excluded case.
- **"Every stated part held" was itself argued over.** It depended on how the wording of a lemma was read. So the line between a missing assumption and a stated one read too weakly is not sharp.

Lemma-incorporation is used in Part III as an established term and is defined in Part II, which was not captured.


### What Duhem says a failed prediction can establish

Added 2026-12-16 after ingesting chapter VI of [Duhem 1906](../../sources/duhem-la-theorie-physique-1906.ingest.md), read in the French original. The translations here are this file's author's.

- **A failure condemns a set, not a member.** A failed prediction shows that at least one proposition used to derive it or to observe it is wrong. It does not say which. This is the verdict on the whole that this file starts from.
- **Blame is conditional.** Naming one proposition is justified exactly as far as the others are trusted. So a reason that names a part is a conjecture whose premise is trust in the unblamed parts.
- **No rule decides.** Duhem says good sense does, and he gives no account of what makes it right. Two competent people may blame different parts without either being illogical.
- **The watchmaker and the doctor.** Duhem writes that a watchmaker given a watch that does not run "en sépare tous les rouages et les examine un à un" (takes all the wheels apart and examines them one by one) until he finds the faulty one. A doctor cannot dissect the patient and must guess the seat of the illness from the disorders of the whole body. The physicist repairing a theory, he says, resembles the doctor.

The last point states the inquiry's boundary more plainly than anything else read today. Whether a failure of the whole can be turned into a reason about a part depends on whether the parts can be exercised apart. Where they can, the investigator is the watchmaker, and both trials and inference work. Where they cannot, the investigator is the doctor, and a reason is a ranked suspicion that a later test must decide.

The ingest notes two limits. Duhem does not say the faulty part can never be found; in one of his own cases he argues for a choice from properties of the parts. And he does not consider testing an auxiliary assumption independently across several experiments. So the chapter shows that one failure does not locate the fault, not that a series of tests cannot.

Carrying this over to software and agent systems is an inference, not Duhem's claim. He extends the argument to chemists and physiologists who use physical instruments. The condition that matters is his: parts that cannot be made to work without the others coming into play.

### When trials cannot settle the issue

Without recoverable versions, inputs or comparable runs, the investigator may still reason from the surviving evidence. Even with perfect replay, swapping grammar rules alone cannot solve the quotation problem. Hold the entry fixed and vary whether the source contains the quoted span. A checker that receives only the entry must answer identically when the required answers differ. This is [information omission](../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) used as a diagnosis: change what evidence reaches the checker. A prior stage supplying trustworthy evidence of occurrence would change the argument.

## What is kept from a rejection

The inquiry separates three questions: what can be varied, what directs the variation, and what decides whether to keep the result. A fourth belongs with them: **what is kept when a candidate is rejected.**

Rejecting a proposed patch leaves open what else enters the store. A diagnosis can itself be proposed, evaluated and rejected under [selection-based learning](../../theory/definitions/generate-and-test-learning.md). We might keep the patch but reject its supposed explanation, or discard the patch but keep a counterexample it exposed.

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
- Ingested 2026-12-16: Beame, Kautz and Sabharwal 2003. Three passages were checked in the snapshot. The correspondence between plain backtracking and tree-like proofs is cited by that paper from other work, which is not ingested.
- Ingested 2026-12-16: Zeller 1999 on finding failure-inducing changes. The section on that source reports the ingest and four passages checked in the snapshot; the rest of the paper was not read by this file's author.
- Ingested 2026-12-16: Reiter 1987. Three passages were checked in the snapshot. The capture is a scan with damaged formulas, so the theorem statements come from the ingest.
- Ingested 2026-12-16: Lakatos 1963, Part I of four. Three passages were checked in the snapshot. The capture is a scan with lines cut at the right edge.
- Ingested 2026-12-16: Duhem 1906, chapter VI only, from uncorrected French OCR. The watchmaker passage was checked in the snapshot. The rest comes from the ingest.
- Ingested 2026-12-16: Lakatos 1963, Part III. Four passages were checked in the snapshot. Many lines on about half the pages are cut at the right edge, including the statement of the standard of rigour, which the ingest reconstructs.
- The library notes and ingests cited were read in part: their descriptions and the passages quoted.
