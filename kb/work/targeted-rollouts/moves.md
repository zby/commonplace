# What could an investigator try next?

These are starting ideas from the discussion, not a closed catalogue or a checklist. The operator wants both the ways of producing candidates and the ways of judging them to improve through use. The same move can do both jobs.

## Develop a finding

- **Equalize capabilities.** Put the same decision text in a commit and an architecture decision record. What differences in discovery and revision remain? The conversation workshop records this and two other comparisons in `three-earlier-conversations.md`.
- **Move the approximation.** Compare an imperfect interpreter of English with an exact interpreter of a language that only approximates English. Which difficulty changes places?
- **Move up a level.** A learner that knows the odds of a fair draw may still have much to learn about the people and devices producing lottery reports.
- **Recover the motivating problem.** If the conjecture about conversational taste fails, we still need to decide where to direct open-ended inquiry. What else addresses that difficulty?
- **Question the division of work.** Suppose each operation improves independently. Could relevant knowledge still arrive too late, as when [connection discovery followed writing](../../reference/adr/143-split-authoring-into-write-edit-and-revise-with-connect-marks.md)?
- **Look for a hidden cost of success.** What opportunity to learn did a [useful precaution](../../theory/a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md) remove? When correcting the overstatement, keep the warning that made it worth stating.
- **Look for a common explanation.** Which conclusions keep having to be derived separately? What would one rule need to explain about the differences?
- **Find capabilities that outrun their explanations.** Look for a reviewer who repeatedly rejects plausible answers and can readily give counterexamples, even though each attempt to state the requirement breaks down. Which decision would we like another agent to make without that reviewer? Collect a close pair of cases where the decision should differ.
- **Make an intuitive distinction explicit.** Propose a definition and look for a case where it disagrees with your judgment. Question both. For instance, if [diagnosing a failure](../decomposition-and-search/what-does-a-diagnosis-change-about-search.md) means exploiting the parts of a system, why wouldn't swapping subtrees in genetic programming count? [Put the revised definition to work](../../theory/llm-agents-may-put-a-definition-to-work-much-like-code.md) on a new case: can another agent now tell what evidence to seek, or only repeat the labels?
- **Ask what the shortcut saves.** Would making an informal distinction exact require doing the very investigation it helps us start?
- **Turn criticism inward.** If a distinction improves our reading of an external theory, what does it change in our own account?

Other ways into the problem include sampling unrelated material, investigating contradictions, importing an external explanation, reconstructing an argument from its premises, talking to another investigator, changing an existing explanation or simply letting a model choose an approach. A randomly chosen pair of notes need not be combined if the attempt reveals a better question.

## Use a whole operation as one move

An investigator might choose orientation, ingestion, grounding, connection discovery, writing, multistage reconstruction, review, focused repair, full revision or simplification. Count the work inside the operation, not just the decision to invoke it. Its normal preconditions, authority limits and stop conditions still apply.

For example, try a full revision on a working copy of a note relevant to the target. An objection the revision cannot resolve may be more useful to the inquiry than the revised text. Conversely, revising a speculative conjecture too soon might replace the interesting problem with a narrower claim that is easy to defend. What would let us tell which happened?

## Judge a development or decide whether to continue

### What would change in the current KB if this finding held?

The operator suggests looking for **strong connections to existing knowledge**. Ask an investigator to identify a specific claim, question or procedure and show what the finding would change. A counterexample may force us to narrow a claim. A new distinction may settle an open question or show when a procedure gives the wrong answer. One such connection can matter more than dozens of topical matches.

The decoder counterexample from the findings workshop’s direction trial challenged the claim that testing for harm required exposing someone or a stand-in to the guarded condition. If a reader reports exactly which formats it can open, the publisher can sometimes infer that the old file would have failed without ever serving it. The same evidence cannot tell us whether the person would have abandoned the library. The [revised note](../../theory/a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md) preserves the warning about lost evidence but no longer treats that loss as inevitable. The payoff was a better existing explanation, not another note.

Connection discovery can suggest where to look. To evaluate the finding, reconstruct the inference before and after it. Use the KB as it stood when the finding appeared: comparing the decoder example only with the corrected note would make the contribution look redundant. A missing connection is weaker evidence. We might have missed the link, or the finding might open a subject the KB barely covers.

### What would make an earlier line worth reopening?

The [conjecture store proposal](../conjecture-store/README.md) asks what evidence a conjecture lacks and what future event should bring it back for criticism. That suggests looking in both directions. A rollout can start from an old conjecture whose missing evidence bears on the operator’s target. Conversely, a new finding can supply a counterexample to a conjecture that nobody on the rollout set out to investigate.

In that second case, the new finding gains significance just as the old conjecture loses support. A search that eliminated a bad explanation could be valuable even if nothing it generated was promoted. Keep enough of the earlier claim to show which possibility the finding ruled out. The [findings trials](../findings-and-theory/two-hour-conclusions.md) caution against making the organization of these records the main intellectual task. This use does not require turning every intermediate product into a conjecture record.

### What can an agent do with the artifact that it couldn't do without it?

Give fresh instances of the same agent an unfamiliar problem with and without the proposed definition, explanation or example. Keep the evidence, tools, task and budget otherwise fixed. Look for an additional inference, a discriminating test or a repair that works without further prompting. If a definition seems useful, try the [examples without the criterion](../../theory/llm-agents-may-put-a-definition-to-work-much-like-code.md#what-work-did-the-definition-make-possible). Does the agent still know which change would reverse the verdict?

A tie can mean the agent reconstructed the idea unaided. A win can mean the text merely directed attention. Check what changed in the work before crediting the explanation. This comparison evaluates a particular contribution under a particular starting context, not its value to every future investigator.

### Other ways to evaluate

- Compare it with what the KB already explains. What can we now work out that we couldn't before?
- Look for unexpected simplicity as a clue to further work. Separately ask whether the proposed account actually saves anything on the same observations once we include the new rule, mappings and exceptions.
- Derive a consequence beyond the originating case to probe [explanatory-reach](../../theory/first-principles-reasoning-selects-for-explanatory-reach-over.md). Seek a counterexample, expose a hidden premise or construct a rival explanation.
- Apply it to an outstanding problem. Compare the result with what another approach achieves for similar effort.
- Ask what the operator would find worth pursuing, compare with earlier investigations, or solicit independent judgments, both pairwise and open-ended. Later check what the operator chose and what that choice yielded. Those are different outcomes.
- Spend more effort developing a candidate and inspect what emerges. Keep track of what the evaluator itself contributed: an invented counterexample is a discovery, not evidence that the evaluator predicted it.

A strong objection can count against accepting a claim and for continuing the investigation. Preserve that disagreement rather than averaging it away. The [search judgment](../../theory/lightweight-search-control-does-not-license-adoption.md) concerns what to pursue. [How to evaluate the search itself](../../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) remains a separate question.
