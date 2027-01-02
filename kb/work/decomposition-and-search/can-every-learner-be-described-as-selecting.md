# Can every learner be described as selecting?

**Every specified update can be represented as a choice if the rule for choosing may use the update itself. Even agreement on every unrestricted update need not tell us what the learner would do if its preferred change were unavailable.** And a correct prediction under restrictions need not identify how the learner made the choice.

These are three different claims about a [selection-based description](../../theory/definitions/generate-and-test-learning.md). The first has a general construction. The second needs an additional assumption, which we can sometimes test. The third needs evidence about the mechanism. None requires dividing learners into kinds.

## What can always be represented?

Fix the system, the interval and the retained state whose effects on later work matter. Let `h` contain the starting state, evidence, relevant history and any other inputs needed to determine one completed update. Write `T(h)` for the resulting state. Use a common set `X` of possible states containing all the results, as in the [worked examples](./examples/README.md#what-the-examples-share). No coordinates or distances are needed.

For each `h`, give `y` one point if `y = T(h)` and zero otherwise. Choosing the highest-scoring member of `X` reproduces the update exactly. This also covers keeping the old state. If the update uses random draws, include the random input in `h` and use the original distribution of that input. This preserves the distribution of results; it does not turn the most probable result into the chosen one. If only a distribution is specified, sampling a result first and then scoring it this way merely moves the original problem into the sampler.

The construction is a mathematical identity, not necessarily an executable algorithm. It needs no enumeration of `X`. It works just as well for an output that is immediately thrown away. It therefore establishes neither learning nor a criterion of merit. Nor does `X` tell us which alternatives the learner could produce. If only one move is possible, padding the comparison with impossible moves supplies no competition.

**Would forbidding the score from calling `T` suffice?** No. For a deterministic terminating program, offer finite execution records as alternatives. Award a point exactly when the record starts with the prescribed input, follows the program’s rules at every step and ends at its first halt. The unique winning record contains the answer. Each step can be checked without first running the program to obtain its answer. But now the alternatives are histories, not proposed edits, and finding a winning history still requires work. This construction may help verify a supplied record. It gives no reason to say the original program evaluated rival edits.

## What survives when an edit becomes impossible?

The [gradient example](./examples/direction-without-a-global-score.md#compare-a-gradient-step) asks what happens when the previous winner is unavailable. Two descriptions can answer differently **even when neither uses a stored answer and both agree for every gradient**.

Take a two-coordinate gradient `g = (g₁, g₂)`, step size one and possible changes `d = (d₁, d₂)`. Compare two rules, each minimizing its expression:

```text
A(d) = g · d + (d₁² + d₂²)/2
B(d) = A(d) + (g₁d₂ − g₂d₁)²/2
```

The extra penalty in B discourages departures from the line of the gradient. Completing the square gives `A(d) = ‖d + g‖²/2 − ‖g‖²/2`. Its unique minimum is at `−g`. The extra term is nonnegative and vanishes there, so B has the same unique minimum. No number of unrestricted input–output observations can distinguish these rules.

Now hold `g = (2, 1)` fixed but lock the first coordinate. The available changes are `(0, t)`.

| Rule carried over unchanged | Restricted expression | Predicted change |
|---|---|---|
| A | `t + t²/2` | `(0, −1)` |
| B | `t + 5t²/2` | `(0, −1/5)` |

Both predictions are conditional. Locking a coordinate could instead make the updater stop. The original update rule alone gives no policy for handling the lock. A specification that the learner minimizes A over whatever changes remain would settle the example; an observed step of `(0, −1)` would rule out B under these conditions but would not uniquely identify A.

This is one use of the description: it tells us **which unanswered design question matters before transferring a result**. Does the same comparison govern the reduced set, and if so which comparison? It is not enough to prove that a step minimizes *some* expression.

## Can a selection account rule anything out without a global score?

Suppose a handbook editor must install one eligible revision. Keep the task, evidence, editor state and relative order of the surviving drafts fixed. A proposed account says the editor uses a fixed strict priority among these drafts, with any tie-breaking already included. If it picks B from A, B and C, removing losing draft C cannot make it pick A: B already outranked A. This predicts a result without assigning numerical values to any handbook.

A possible editor violates the prediction. It installs the middle-length draft when three are eligible and the shorter when two are eligible. With lengths `10, 20, 30` it installs B; remove C and it installs A. Both changes govern later reviews. The editor genuinely compares alternatives, yet no unchanged strict priority over these drafts reproduces both decisions. The comparison depends on the set. This defeats that proposed account, not [local comparison](../../theory/generate-and-test-learning-needs-only-a-local-comparison.md) generally.

Removing the **winner** instead makes a different point. Knowing B beat both A and C says nothing about A versus C. Even a correct fixed-priority assumption alone need not pick the fallback. Record the comparison the intended use needs.

## What would establish an implemented loop?

Consider two handbook editors with the same task and three preapproved draft IDs in a fixed priority order. One compares the eligible drafts by that priority. The other receives an eligibility bit mask and copies the ID from a precomputed table. Both install the same draft for every nonempty subset. Both can be described exactly by the priority rule. Only the first performs the comparisons at runtime. The table may implement the same decision; absence of a runtime comparison routine does not prove absence of selection.

Now move the boundary. An installer given just the winning ID writes every valid command. Its writes are identical in both arrangements. The installer alone cannot refuse a valid command on grounds of merit. To locate that authority, trace where eligibility and priority enter, what prevents a losing draft from being installed, and whether later reviews actually use the result. A bypass or an unloaded handbook breaks a different link. That is a [decomposition of the running system](../../theory/definitions/system-decomposition.md#grade) to establish, not a consequence of fitting a choice rule.

For a counterexample to universal implementation, specify a system that appends every incoming record to a log and uses the entire log to answer later queries. No other component screens, reverses or overrides a write. The log changes later behavior. The identity construction still works. But on this specification no evaluation can prevent or reverse an addition, so there is no [proposal-selection loop for additions](../../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md#evaluation-determines-which-changes-may-remain-operative). A mathematical alternative in which a record is omitted supplies no such control.

## What to ask of the next description

Ask what must stay fixed when the alternatives change. A score built from the answer can reproduce a transition. A comparison carried across different restrictions can exclude possible transitions. Evidence about the implementation can locate the decision that would have to change to alter retention. These are different achievements, not successive requirements for using the same vocabulary.

The open question is whether a particular family of learners admits a useful shared comparison under a specified change of conditions. For the handbook, removing a losing draft tests one such claim. For the gradient step, locking a coordinate separates two rival extensions. Neither example justifies requiring every useful description to predict a new choice: checking a supplied history is a different use.
