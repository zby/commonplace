# D2 historical exercise: what does a successful check let us conclude?

**Development sometimes took a decision away.** The early prompt experiment note told readers to deploy a winner. Its successor explains why the same results let them compare prompts locally but not pick a reliable default. The gain was knowing where the argument stopped, not having more evidence.

## Selection and test

At `4d85b5e2dc` I searched top-level `kb/theory/` titles and descriptions about review, testing, verification and automation. I chose six cases deliberately: two February–March records with recoverable earlier arguments, a rewritten incident example, an October mathematical contrast and two November notes introduced together about link approval. Dates below refer to repository history (`git log --follow`), not necessarily first authorship. This tests distinctions, not how common they are or whether writing improved over time.

I applied the [theory contract](../../../../theory/COLLECTION.md) by changing one premise: can I tell **which conclusion changes and why**, or must I supply the missing argument? These are my reading judgments, not observed reader performance. A missing fact about a particular deployment is different from a missing rule for interpreting it.

## Two early/current comparisons

1. **Can we choose a default review prompt?** `dcb22a9cb:kb/notes/prompt-ablation-converts-human-insight-to-deployable-framing.md` (March 10, steps 5–8) already distinguished partial hits, repeated runs and different reasoning paths. It acknowledged uncertainty about close calls. Yet it called two cost/benefit hits reliable and advised deploying the winner. To challenge that inference a reader had to reconstruct the comparison: the [six prompts](../../../../reports/retained/curiosity-prompts-20260310/captures/prompts.md) never directly asked what the mechanism could achieve even if it worked perfectly. The [results table](../../../../reports/retained/curiosity-prompts-20260310/captures/experiment-report.md) even gives different numerical treatment to partial hits.

   [Current argument](../../../../theory/a-known-review-miss-makes-prompt-framings-comparable-on-that-case.md) (rewrite `c479a8068`, rename `7ca93f45e`) separates a checkable defect from reliable grading. Keep the defect but make grading ambiguous: there is still a target, not a dependable score. Keep the two hits: they still cannot rank the heuristic against an untried direct question. The note now specifies what would defeat its conjecture: direct prompts match or beat heuristics on at least half of ten or more fresh cases with repeated runs. That is a proposed test, not one the episode passed.

2. **Does a corpus-wide check require judgment?** `195822b05:kb/notes/automated-tests-for-text.md` (February 28) already put link validity under deterministic checks but placed corpus checks atop a testing pyramid. Readers could infer the overlap from examples. [Current text](../../../../theory/automated-tests-for-text.md) (change `9d7cd52b6`) separates method from scope. Keep the whole corpus fixed: resolving links can be scripted; checking contradictions requires comparing meanings. This makes an implicit distinction reusable, not a new experimental result.

## Four contrasts

3. **Did the reviewer use a past incident?** [Incident review](../../../../theory/fixed-review-rules-must-identify-when-incident-lessons-apply.md) (`882557653`, November 23) applies [retrieval versus use](../../../../theory/knowledge-storage-does-not-imply-contextual-activation.md). Change both citation names but retain a shared origin and a claim needing independent support. Check whether the reviewer challenges independence, not whether they opened the incident. The diff replaced a broader governance argument; file continuity alone would misidentify this as development of that whole argument.

4. **Do two gates supply two observations?** [Confidence thresholds](../../../../theory/thresholding-monotone-transforms-does-not-add-an-independent-check.md) (`4b8630719`, October 24) separates two conclusions. A fixed function of one probability adds no information given that probability. Drop monotonicity and that still holds, but two lower bounds need no longer reduce to one upper-tail cutoff. The reader needs the producer’s actual formula, not another derivation.

5. **Can we dispense with review?** [Routine approvals](../../../../theory/routine-approvals-do-not-show-that-human-judgment-is-dispensable.md) (`bcffce8f8`, November 17) defeats a 200-word minimum (182 words by `wc -w`, including metadata). Identical approvals fit both an absent exception and a missed one. A source substitution among path repairs still needs a support check or reliable exclusion if protection is to remain. No frequency estimate is needed to reject the inference.

6. **What was automated?** [Approval waits](../../../../theory/removing-approval-waits-can-leave-required-human-evaluation-in-place.md) (same commit) answers a different question. Publication proceeds without the maintainer either way. If skipping Friday’s sample counts as missed work, human evaluation remains required; voluntary reading does not count. The shorter note alone leaves that distinction to reconstruct.

## Challenge for the trial

Could a later reader recover both link decisions without merging them as duplicates or expanding both into essays? Try one optional line at capture: **“This bears on ___, but leaves ___ open.”** For routine approvals: “Challenges dropping exception checks; leaves open who owes review after publication.” At development, ask what the nearest existing argument already answers. If only the example changes, consider attaching it there. Spend effort on a missing distinction when it changes what the reader may conclude, including when the right answer is to withhold judgment.
