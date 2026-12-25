# Which qualifications earn their place?

Parked at the operator’s request, 2026-12-25. This is the material-selection
part of the [atomicity workshop](./README.md). Nothing here changes the
standalone check or the production review process.

## Why we changed the question

We first tried to reproduce what looked like a missed redundancy in a draft
of *The Commonplace research program*. The draft said the system could
“keep improving our work over many investigations” and added:

> We mean successive gains, not just one improvement that lasts.

“Successive gains” already excludes one lasting gain. We initially counted
failure to flag the sentence as an error. The operator pointed out that a
reader could still mistake persistence for continued improvement. That
mistake changes what evidence the reader would accept. Making the contrast
explicit can earn its space. The [replay results](./deletion-experiments.md)
record detections, not an error rate.

Compare the close of the draft’s editing experiment:

> The pilot gave us a reason to try this arrangement. It didn’t establish that the requirements were wise. An editing tool can help us preserve a mistake just as faithfully as a discovery.

Here we preferred dropping the middle sentence. The experiment measured
fidelity, and the final sentence shows what fidelity can cost. Someone who
prefers to state the evidential limit explicitly can understand the point
perfectly well and still disagree. These are calibration cases, not labels
established by reader testing. The historical edit `0a6bdd17d` cut both;
the discussion revisited that judgment, not the article.

The operator’s larger concern is **what happens when every plausible
misreading gets a precaution**. Each qualification might help someone.
Readers pay the cost of following all of them. A collection of defensible
edits could make the argument harder to understand. None of our trials
measured that effect.

## Two possible causes

The operator connected defensive prose to [unnecessary guards in code](../../theory/automated-implementers-add-unneeded-guards-when-only-omissions-are.md).
A reviewer can point to the failure a check would prevent more easily than
to the maintenance work it creates. A possible misunderstanding is likewise
easier to name than the attention lost to repeated caveats. This suggests
[unequal costs of caution](../../theory/aiming-for-zero-failures-ignores-what-caution-costs-us.md)
as one explanation. Vary whether evaluations penalize excess protection as
well as omissions. The writing trials did not vary those penalties.

Another possibility is that the reviewer judges the purpose of a precaution
instead of its contribution given the other protections. Preventing division
by zero explains a check for `x != 0`, but does it add anything inside a
branch already restricted to integers `x > 0`? Compare with `x >= 0`.
Ask separately about implication, reviewing existing code and writing new
code. Unlike a second executable check, repeating a proposition can change
what a reader notices. The analogy suggests a test, not a common cause.

## Parked design and next comparisons

The operator prefers gates to detect and later procedures to judge. A gate
can be confident that two passages overlap without judging either defective.
Try reporting the overlap at INFO with a specific alternative in `reason`.
Let the assessor decide whether the pattern across the article warrants a
pass. Let the editor compare each candidate with the incumbent in context.
This uses existing roles. It needs a way to route passing results; the
[trial](./deletion-experiments.md#editing-pass) simulated that handoff.
No new schema field or mandatory operator triage was needed for the trial.

- **Next small test:** give some editors contrasting decisions with reasons,
  others decisions alone, and others neither. Hold the alternatives and
  comparison instructions fixed. Use unseen passages with independently
  chosen reasons to keep as well as cut. Record whether a distinct limitation
  survives, not just whether the editor accepts the suggestion. Check how
  often an unaided gate proposes a useful alternative in the first place.
- **Test the original concern separately:** compare complete articles with
  necessary conditions only, with selected clarifications, and with every
  individually defensible precaution. Hold the claims fixed. Ask independent
  readers to explain the main argument and its limits and apply it to a new
  case. Compare misunderstandings and reading effort with the individual
  recommendations. A high deletion count is not the objective.

Resume only on request. Before adopting a change, establish whether better
reader outcomes justify the extra review and editing work. The separate
question of when to split a note remains with the [existing pilot](./README.md#proposed-next-comparison).
