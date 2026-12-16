# What does a diagnosis change about the search for improvements?

On 16 December 2026 the operator singled out a distinction that seems clear in examples but resists precise formulation. Preserve the problem even if the proposed distinction fails. This inquiry runs alongside the vocabulary cleanup. It does not depend on registering a name for either side.

## Two learners can select exactly the same repair

Give two investigators the same program, failing examples, tests and budget. Both can read the code. Both propose variants, reject bad changes and keep a replacement for later work. Both therefore qualify as [selection-based learners](../../theory/definitions/selection-based-learning.md) for those changes.

One varies the program and uses the results to decide which variants to develop. The other tries to explain how the program produced the failure, works out what would have to change under that explanation, and tests a repair. Suppose both end up with the same patch. **What, if anything, did the second way of searching buy?**

The tempting answer is fewer trials. But a lucky first mutation can win, and a mistaken diagnosis can be expensive. Another possibility is that the investigator has worked out something about variants it has *never tried*. What did it learn about those variants, and how could that knowledge affect a later investigation even if the patch is rejected?

## A case where the distinction matters

Consider the [failure of quotation validation](./criticism.md#a-failure-in-a-check-that-passed). A well-formed entry passed even though the purported quotation did not occur in the pinned source. Imagine two searches from this starting point; these are not historical claims about the authors of the repair.

One tries stricter formatting rules, tests them on the known errors and keeps those that catch more. The other asks what information the checker receives. **Hold the entry fixed and vary the source it is checked against.** The same words can occur in one source and not the other. Any check whose result depends only on the entry’s shape returns the same verdict in both cases. It cannot reliably distinguish the two, however much we refine the grammar.

This explains why an entire family of repairs falls short, including repairs that catch all five known errors. It also suggests the next test: use the same well-formed extract against two controlled source texts, one containing it and one not. A failed implementation of an occurrence check need not send us back to searching for a better grammar.

The important step was identifying a dependency the desired verdict has and the proposed repairs lack. The conclusion depends on the information actually available to the checker. A prior stage supplying trustworthy evidence of occurrence would change the argument. And occurrence itself does not establish that the quotation supports a claim.

## What can a learner do with parts before it can diagnose a failure?

Genetic programming supplies a stronger comparison than mutation alone. In a tree representation, **mutation** might replace a subtree with a newly generated one. **Recombination** might take a subtree from another candidate and put it in the same place. Either can change just one part while selection judges the resulting program as a whole. Recombination lets the search reuse a part that evolved elsewhere without first having to explain why it worked there or whether it will work here.

Imagine two incomplete validators. One parses the entry correctly but never checks the source. The other compares a supplied passage with the pinned text but extracts the wrong passage from a structured entry. Recombining the first parser with the second occurrence check could yield a better validator than either parent. Both investigators could have access to those same parts and the same ways to combine them. What does diagnosis add?

Suppose the first parser silently normalizes punctuation. Its output may be fine for checking entry shape but unsuitable for checking verbatim occurrence. A diagnosis can tell the investigator to look for a parser that preserves the original span, or to change what passes between the parts. **A boundary that makes two parts easy to exchange need not preserve what the receiving part relies on.** The same question arises when combining a premise from one explanation with an argument from another.

## What travels back from the result of the whole?

In a differentiable computation, backpropagation uses the chain rule to obtain local sensitivities of the loss to internal parameters. It need not try a separate variant for every parameter. A sensitivity is not a verdict that a particular part is defective.

For [credit assignment without a chain rule](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md), could [system decomposition](../../theory/definitions/system-decomposition.md) serve a related purpose? A failed prediction about the whole can be traced back through what the parts promise and how they combine. The result might be a constraint on an interface rather than blame assigned to a part. The open question is when that reasoning saves enough search to repay the cost of constructing and checking the decomposition.

Keep three questions separate: **what can be varied or recombined, what directs the choice of variation, and what decides whether to keep the result?** A debugger can direct recombination. A search can also discover useful combinations by testing them without ever diagnosing the original defect. The comparison of interest gives both learners the same opportunities to reuse parts.

## Why the obvious dividing lines fail

- **Random versus intelligent proposals.** A mutation operator can encode considerable knowledge of the program. A debugger can deliberately randomize inputs to distinguish explanations.
- **Scores versus reasons.** An investigator can infer a mechanism from a pattern of scores. Another can write an excellent explanation after choosing the patch without using it to choose anything. [Diagnostic richness](../../theory/diagnostic-richness-constrains-outer-loop-learning-quality.md) concerns what evidence is available, not what the investigator does with it.
- **Local versus global repair.** Discovering a single false assumption can force a rewrite. Bisection can isolate a single change without explaining the defect.
- **Generalization beyond tried variants.** A statistical predictor can also rank untried variants. Does an explanation add anything beyond better prediction? In the quotation case it tells us which change to the checker’s inputs would invalidate the objection. Would a predictor that supported the same reasoning already count?

## The conjecture worth developing

A learner can use an account of how the parts produce the result to **change the problem it searches over**. Instead of asking which grammar rejects the most bad extracts, it can ask where the procedure could obtain independent evidence of occurrence. It can derive a constraint on repairs, design a test of that constraint and revise the constraint itself if the account proves wrong. Does this explain a systematic advantage of representations whose internal organization the learner can inspect and criticize? When is the cost of constructing such an account repaid?

The [existing research comparison](../../theory/commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md) asks what happens when formulated criticism is supplied to later steps. That comparison matters, but it does not isolate this conjecture. A lone investigator could use the diagnosis immediately and never write it down. A later investigator could receive it and ignore it. Keep apart **using a diagnosis to guide search**, **communicating it** and **retaining it for reuse**.

[What survives a rejection?](./a-reason-for-a-failure-covers-more-than-the-failed-candidate.md) adds a fourth question to the three above. A learner might retain a constraint that rules out whole families of candidates. Give its rival the same pruning ability through an empirical rule. Can the explanation additionally help construct a new repair? The [changed parser case](./a-reason-for-a-failure-covers-more-than-the-failed-candidate.md#the-contrasting-case-the-inquiry-asks-for) asks which uses of normalization to keep and which to reject.

## Give both investigators the repair

Neon suggested comparing three uses of a diagnosis: redesigning an interface, withdrawing a constraint when its premise changes, and constructing a discriminating test. Grant the rival all three successes in the original case. A strong predictor could suggest them from experience. Can we work out a further consequence of the explanation that neither the patch nor the rule against normalized-only comparison supplies?

Suppose both investigators now use a fast search that treats curly and straight quotes alike, then check the original span. Both know the code, can inspect the same traces, and can replace or recombine either part. The question is whether the literal string `"yes"` occurs anywhere in a capture. Search returns the first candidate. The checker compares it exactly.

| Capture | First candidate in the original | Exact occurrence anywhere? |
|---|---|---|
| `“yes” … “yes”` | `“yes”` | No |
| `“yes” … "yes"` | `“yes”` | Yes |

Both parts kept their promises. The checker now sees original punctuation. Yet if all it receives is the first span, **no improvement to its comparison of that span can give both right answers**. The first diagnosis identified a lost distinction between characters. After the repair the lost distinction is between collections of occurrences. Repeating “preserve the original text” at the first hit misses the change.

For this small problem just search the original text directly. The split design earns consideration if we already have a useful index or need approximate search for other purposes. There is a real neighboring design in `src/commonplace/lib/quote_generation.py`: `quote_occurrences` locates whitespace-normalized matches, returns original spans, and raises an error above ten matches rather than reporting absence. It does not implement this hypothetical punctuation test. The distinction between an incomplete search and a negative result matters even when the comparison rule is settled.

## Work backward from each possible answer

One verified hit establishes **yes**. A failed comparison establishes only **not here**. To answer **no**, the caller needs grounds that no unexamined span could match. Returning every candidate is one way to get them, not a requirement. A first-hit interface would suffice if search itself guaranteed to return an exact match whenever one exists. If search stops early without that guarantee, the caller can continue, fall back to direct search or report the result unresolved where the task allows it.

This changes where to look for an improvement. The same exact comparison can be adequate on the acceptance path and inadequate as the basis for rejection. Instead of asking which component is defective, ask **what would have to be true upstream for this particular downstream conclusion to follow?** That question generates several repairs and says which alternatives can substitute for each other. Stronger search guarantees can replace a richer return value. A continuation can replace an exhaustive first response.

Now change only the requirement. If the task is to verify the *cited span*, a correct quotation elsewhere cannot rescue a bad citation. The second row must be rejected when it cites the first span. Continuing until some span passes, a repair for the previous task, would introduce a bug. By contrast, allowing typographic equivalents removes the punctuation objection but need not remove a coverage problem if the index also ignores other differences that still matter. Withdraw only the constraint whose premise changed.

The same pair of captures therefore serves as a test of the implementation **and a question for the person specifying the task**. Should moving the citation change the answer while leaving the source and extract untouched? No history of verdicts on passages that occur only once and are always correctly located settles that choice. This is a place to use the [decision record or production trace](../../theory/git-history-agent-traces-and-adrs-divide-work-differently.md): look for why a location was required. A trace showing that the writer used the first hit does not establish that the first hit governs.

## What the stronger comparison leaves open

An experienced predictor can propose direct search, anticipate the second hit, ask the location question and choose the right repair. Give it credit for each. None of those successes identifies its internal method. If both investigators do equally well at the same cost, the example establishes no performance advantage. Nor does an explicit explanation help merely by being stored.

What the derivation supplies is a claim another investigator can challenge independently of the winning patch: *to infer absence from a failed first comparison, search must not hide an exact match behind an inexact one*, assuming no other evidence of absence. Test the search guarantee separately. A counterexample defeats that inference even if a different check rescues the system on every recorded case. Conversely, proving the guarantee would justify retaining the cheaper interface. We can now investigate one dependency without rebuilding and comparing complete validators.

This is the candidate connection to the chain rule. In both cases the forward composition supplies work that can be reused when reasoning backward. Here we pass a requirement on evidence back across a boundary, not a numerical sensitivity. The requirement depends on which conclusion we need and what other evidence is available. There need not be a unique allocation to components, a cheap derivation, or even a useful account of their behavior. The proposed saving is greatest when many candidate designs share a dependency we can settle once. Charge for finding, checking, consulting and revising it, including the cost of good designs lost to a false restriction.

A harder comparison remains: give the next investigator the same code, examples and successful repair, with or without the reasoning about absence. Change the task or the upstream guarantee. Can the investigator tell which part of the old argument survives, and avoid rechecking unrelated parts? This tests the value of *passing on* a diagnosis. It does not test whether the original investigator benefited from constructing it.
