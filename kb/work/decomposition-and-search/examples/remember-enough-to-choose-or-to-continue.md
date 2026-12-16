# What must a learner remember to choose, predict or continue?

A learner can throw away everything except the best next edit if its only job is to take that edit now. Can the same summary guide the edit after that? Start with a case where **even knowing the outcome of every next edit** is not enough.

## A pipeline that loses its own diagnostic evidence

A handbook rule passes through three filters in sequence. A broken filter rejects a valid rule. All three must pass it for publication. Write `1` for broken. Each edit fixes one named filter if broken and otherwise leaves it alone. We observe only whether the rule gets published. There are no side effects or new faults.

Compare `110` with `101`. Both fail. Fixing any one filter still leaves failure in either system. But after fixing the first filter the states are `010` and `001`. Fixing the second now succeeds only in the first. A summary containing the present verdict and the exact verdict after each possible next edit cannot update itself from the edit and observed verdict alone.

This matters even when the learner never needs to predict every outcome. With a budget of two edits it can choose the same first action in both states. After that identical action and identical feedback it needs different second actions. If the distinction was available initially and discarded, fresh observation of the verdict cannot restore it. If it was never available, a diagnostic test or more budget is needed, not better retention.

The [distinction between selection and diagnosis](../../../theory/diagnostic-richness-constrains-outer-loop-learning-quality.md) now applies even to a record of all one-step outcomes. The record suffices to reject each single edit as an immediate cure. It does not tell us which two edits to combine.

## Derive the least information for repeated prediction

Take a finite state space with deterministic edits `Tₐ`, all available everywhere, and a recorded outcome `q`. Start by grouping states with equal `q`. At each round split a group whenever some named edit takes two members to different groups from the preceding round. Never merge groups.

After `k` rounds two states are together exactly when every sequence of at most `k` edits yields the same final observation from both. The initial grouping handles the empty sequence. Any nonempty sequence starts with one edit and leaves a shorter sequence, which gives the induction step.

Once a round produces no split, each edit maps each group into a single group. We can now update just the group name and recover the outcome after arbitrarily many edits. This is the coarsest such grouping: any summary able to do that must distinguish states separated by some sequence. Finiteness ensures termination. This is the repeated version of the [one-operation substitution test](./when-can-we-forget-the-implementation.md).

For the three filters, the initial groups are success and failure. Round one separates each single fault from the other failures. Round two separates each pair of faults and the triple. With `n` filters every distinct fault set eventually separates: fix all faults of one set that does not contain the other as a subset, leaving at least one fault of the other. The one-bit verdict can require all `n` bits to predict under arbitrary named repairs.

## Change the learner, not the pipeline

Now select one filter uniformly at random each step, independently, and ask only for the distribution of publication outcomes, without conditioning on which filter was picked. If `j` filters are broken, the next count is `j − 1` with probability `j/n` and otherwise stays `j`. The count is sufficient for repeated prediction. It is also necessary: from `j` faults the earliest possible success is step `j`, with positive probability. Different counts therefore give different predictions.

So the same pipeline has `2ⁿ` distinguishable states for named interventions but just `n + 1` for this random process. Randomness is not by itself the reason. If we ask for the outcome conditional on each realized edit sequence, all named sequences have positive probability and we recover the original distinctions.

## Choosing well need not give a unique coarsest description

With one edit to spend, suppose we want to remove one fault, whether or not publication immediately succeeds. On the three two-fault states the successful choices are `{1,2}`, `{1,3}` and `{2,3}`. Any two states can share a recommendation. All three cannot. There are three different ways to group a pair and leave the third separate; none can be coarsened further while retaining a guaranteed choice.

This is a limit on the analogy with [safe recombination](./when-is-recombination-safe.md). There we obtained a unique finest division. For repeated prediction we obtained a unique coarsest grouping. For choosing an acceptable action, even pairwise agreement on some action does not guarantee a common action. We could force uniqueness by specifying a deterministic tie-breaker, but that changes the question to reproducing a particular policy.

The jobs of an archive, a diagnosis and a policy can therefore demand different information even about the same three faults. Before asking whether a summary loses anything important, ask what its consumer must still be able to do.
