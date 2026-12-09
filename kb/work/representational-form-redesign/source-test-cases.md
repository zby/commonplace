# Test cases from sources

> **History (2026-12-09).** These cases were written against the earlier Option D candidate and quote its wording. Their results are carried into [decomposition class](./current/decomposition-class.md), [sound abstractions withhold answers while idealizations accept bounded errors](./current/sound-abstractions-withhold-answers-while-idealizations-accept-errors.md) and [probe decodability does not establish a causal part in weights](./current/probe-decodability-does-not-establish-a-causal-part-in-weights.md).

Three sources were ingested on 2026-12-09 to test [representational-form.md](./current/representational-form.md). Two gave a test case. Each section below states one case, what the candidate said when the case was written, and the result. The quoted wording is from that earlier draft and has since changed. The third source gave only a minor note, at the end.

The five wording refinements suggested by these cases (plus the Larkin and Simon layout qualification on prepaid notation units) were folded into [representational-form.md](./current/representational-form.md) and [consequences.md](./consequences.md) on 2026-12-09.

| Case | Source | What it tests in the candidate | Result |
|---|---|---|---|
| Interval analysis | [Cousot and Cousot 1977](../../sources/cousot-abstract-interpretation-1977.ingest.md) | The definition of an exact decomposition | The wording is too narrow, and one kind of loss has no name |
| Hidden-state swap | [Geiger et al. 2021](../../sources/geiger-causal-abstractions-of-neural-networks.ingest.md) | What "validated" means for a constructed decomposition of weights | The candidate holds; three claims it runs together need separating |

## 1. Interval analysis: exact for which question?

**The case.** A static analysis replaces the set of values a variable can take at a program point with an interval. Take two programs. In program A the variable `x` is 1 or 3 at point `p`. In program B it is 1, 2 or 3. The interval analysis gives `[1, 3]` for both.

- **Question 1: is `x` positive at `p`?** The interval answers yes for both programs. The answer covers every run, because each interval rule was checked to cover every result of the concrete instruction it stands for. The paper proves that these local checks suffice for the whole program.
- **Question 2: can the branch for `x = 2` be removed?** The right answer is yes for A and no for B. The interval is the same for both, so it cannot answer. An analysis that keeps sets of values could.

**What the candidate says.** An exact decomposition is one where "every rule it uses, for the parts and for their composition, is the governing reference's own". The interval rules are not the language's own rules. They are coarser rules, each proved to cover the language's rule. The candidate handles this in a different place: a checked proxy such as "a sound abstraction" relocates the decomposition onto the proxy.

**Result.**

1. **The wording of *exact* is too narrow.** The answer to question 1 behaves as an exact answer. A counterexample would show a defect, in the analyzer or in the proof that a rule covers its instruction. It would not be an exception to price. The definition of exact should include rules checked to cover the reference's rules, or the proxy clause should say that a checked proxy carries the exact warrant. The counterexample clause should then add the proxy and its check to the things a counterexample can fault.
2. **An exact decomposition can fit the budget and return no answer.** For question 2 the interval analysis is sound, affordable and silent. The candidate's opacity definition already handles this, because it asks whether a decomposition *answers Q*. The candidate does not say it, and a reader could take "an exact decomposition fits the budget" to mean the question is answered. The test for a proposed decomposition is the one this case shows: find two cases it treats alike, and ask whether the question needs different answers for them.
3. **Two kinds of loss are run together.** A sound abstraction loses answers and is never wrong. An idealized decomposition gives answers and concedes bounded exceptions. The candidate's *tolerance* names only the second. A zero-tolerance question rejects an idealized decomposition and can still accept a coarser sound one. The candidate lists "a sound-enough abstraction of a large codebase" as a candidate for the idealized warrant, and "a sound abstraction" as a checked proxy. These are two different things: an abstraction proved sound is exact, and an unproved heuristic abstraction is idealized.
4. **A budget shortfall can be paid in precision.** Intervals can express the loop exit value 101 in the paper's example. The iteration that computes it may not stop, so the analyzer widens to an unbounded interval, and narrowing then recovers 101 in this example. The loss comes from the solver, not from what an interval can express. Relative to a fixed question Q, widening selects a coarser exact decomposition to save composing cost: if `[1, +∞)` still answers Q (such as `x > 0`), the system stays non-opaque for Q; if `[1, +∞)` is silent on Q (such as `x <= 200`) and narrowing does not recover an answer within the budget, this decomposition does not answer Q. The system is opaque for Q only if no other available decomposition answers it.

## 2. Hidden-state swap: three claims about weights

**The case.** Geiger et al. train a BERT classifier on templated sentence pairs. The classifier has no named slot for the relation between two phrases. The authors propose a symbolic model with a variable for that relation, and a location in the network that should play its role. They take the hidden state at that location from one input and substitute it into a run on another input. They make the matching substitution in the symbolic model and compare the two answers.

This separates three claims about the hidden state:

| Claim | Evidence in the paper | In the candidate's terms |
|---|---|---|
| The relation can be read from the state | Probes decode it at many locations | Not a rule for a part. It says an observer can recover the content, not what the network does with it |
| Replacing the state has the predicted effect | For the strongest result, the answers agreed for every ordered swap within a set of 383 of 1,000 examples, including swaps that changed the answer. Far fewer locations passed this than passed the probe | Evidence for one part's rule on the tested inputs |
| A lasting change at that location repairs behavior | Not tested | The question of what an edit will do. No warrant |

**What the candidate says.** `distributed-parametric` supplies nothing above arithmetic, and "a constructed dictionary must first earn dominance". A "validated interpretability dictionary over weights" is a candidate for an idealized decomposition when it passes the adequacy assessment. The candidate also defines a decomposition as answering a question "about a class of inputs or about what an edit will do".

**Result.**

1. **The candidate holds, and the case shows how far one success is from a decomposition.** The swap result supports a rule for one part. The paper tested one variable at a time. Successes for different variables need not fall on the same examples or compose into the full symbolic model. The composition rule therefore has no support, and the checkpoint stays opaque for a class-wide question.
2. **"Validated" needs to name the claim.** A dictionary validated by probing passes the first claim only, and that is not a rule. The candidate's sentence should say that validation means predicted effects of replacement, on a stated set of inputs.
3. **The bound covers the tested set only.** The 383 examples were selected after testing as a mutually compatible set. They do not estimate how often a swap works on new inputs. In the adequacy assessment this is a declared use with no bound outside the tested set.
4. **Predicting a class of inputs and predicting an edit are different questions.** The candidate names them together in the definition of a decomposition. The swap changes one prediction, and the trained parameters are untouched. A decomposition warranted for the second claim is not warranted for the third ([locating an intervention point does not establish safe repair](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md)). The candidate already separates the two for prompts, in its paragraph on addressability. It should say the same in the definition.
5. **The swap is a procedure for bounding one part's rule.** The candidate says an idealized decomposition needs probing "part by part" and gives no procedure. The paper's procedure is: name the part, state the expected answer before the replacement, and include a case where an unchanged answer would count as failure.

## Refinements folded into the candidate (2026-12-09)

Applied to [representational-form.md](./current/representational-form.md) and [consequences.md](./consequences.md) without adding registered vocabulary or reopening the locked design decisions:

1. **Exact decomposition** (from case 1). Includes coarser rules checked within the budget to cover the governing reference's rules; a counterexample faults the consumer, the reference, or the covering check.
2. **Exact and silent** (from case 1). States that an exact decomposition can fit the budget and return no answer when it treats two cases alike that Q must separate (and explains how widening keeps a system non-opaque for questions the coarser answer still settles while leaving it opaque for finer ones).
3. **Coarsening and idealizing** (from case 1). Separates losing answers without ever being wrong (proved sound abstractions, exact) from giving answers with conceded exceptions (unproved heuristic abstractions, idealized).
4. **Validated dictionary** (from case 2). States that validation means predicted effects under interventional replacement on a stated input set, whereas passive probe decodability is not validation.
5. **Two questions in the definition** (from case 2). Separates predicting across a class of inputs from predicting what a lasting edit will do, noting that they require separate warrants.

## Minor note: the cost of finding the relevant parts

This is a special case and needs no change to the candidate beyond, at most, a footnote to the cost table.

Take a configuration file with 2,000 settings, and the question "does anything override `timeout`?". If overrides may appear anywhere in the file, the reader must scan all of it to answer no. If every override of a setting sits under that setting, one look answers it. The two files have the same notation and the same content. They differ only in the work of finding the parts the question touches, and of showing that no other part applies.

The candidate now qualifies its prepaid-cost sentence accordingly: a notation supplies its units and their local rules without discovery work, while locating every part in the artifact that touches Q still depends on how the artifact is laid out. [Larkin and Simon 1987](../../sources/larkin-simon-why-a-diagram.ingest.md) model this difference for a pulley problem stated as a list and as a diagram: same facts, same rules, same inferences, different search.

The paper's other distinction, between finding a fact and applying it correctly, has no use in this workshop. A test of it on model readers would belong with [local materialization should outperform distant declarations](../../theory/local-materialization-should-outperform-distant-declarations.md).
