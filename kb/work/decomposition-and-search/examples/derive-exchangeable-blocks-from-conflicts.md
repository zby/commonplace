# Which failure explanations determine the exchangeable parts?

The [safe recombination result](./when-is-recombination-safe.md) starts with all acceptable systems and derives the finest partition into blocks that can be copied independently between them. Can we recover those blocks from what goes wrong? Yes, if we know the right kind of failure reason. We need not retain the acceptable systems themselves.

## A conflict must survive every completion

Fix finitely many positions, each with a finite set of values. Let `S` be a nonempty set of acceptable tuples. A **conflict** here is a partial assignment with no completion in `S`. It is minimal if removing any one assignment permits some acceptable completion. Different removals can have different witnesses. We do not require a shortest explanation.

For instance, two stages must agree on a format and a third stage independently chooses a destination. `writer = old, reader = new` is a minimal conflict. Adding `destination = local` still explains rejection, but does not show that the destination must migrate with the other two. Conversely, seeing the failure disappear when the destination changes would disprove the proposed two-position conflict.

## Recover the partition

Make each position a vertex. Join any two positions mentioned in the same minimal conflict. Keep isolated vertices. **The connected components are exactly the finest independently exchangeable blocks.**

To see why, consider a cut dividing the positions into two sides.

- If a minimal conflict crosses the cut, its restriction to each side has an acceptable completion, by minimality. Take one such parent for each side. Copying their respective sides together reproduces the conflict. So the cut is unsafe.
- If a cut is unsafe, two acceptable parents yield an unacceptable child. The whole child is a conflict. Delete assignments while the remainder still has no acceptable completion. The resulting minimal conflict cannot lie on one side: that parent would complete it. So it crosses the cut.

Thus the safe cuts are precisely the unions of connected components. Transitive closure matters: if the writer must agree with the reader and the reader with an indexer, the writer and indexer cannot travel separately even if we started with only the two interface rules. A unary conflict excludes a value but need not bind that position to another.

This also explains the parity example. Every incorrect full triple is minimal because any two bits have a correct completion. Looking for forbidden pairs misses all the coupling. Joining pairs *after finding the three-way conflict* loses the parity rule but retains exactly what is needed to decide safe cuts. The partition cannot tell us which triples to reject.

## What can be learned before all the conflicts are known?

There are two complementary sources of information.

1. **Witnesses against separation.** Each verified minimal conflict forces a merge. Missing conflicts can leave blocks too small. A failed swap without a minimal reason refutes that cut but does not identify which positions must stay together.
2. **A complete set of requirements.** Suppose acceptance is exactly the conjunction of known local tests. Join the positions each test reads. Copying entire connected components preserves each test because its inputs all come from one acceptable parent. These blocks are safe but may be too large. A test may read more than it needs, or a redundant rule may span unrelated positions.

If the two partitions coincide, the finest safe partition is established without finding every conflict. For a concrete case, take a chain of `n` binary stages required to agree and a separately selectable destination. The local equality tests certify that the chain can travel apart from the destination. For each adjacent pair a single mismatch forces a merge; all-zero and all-one chains witness minimality. Those `n − 1` reasons suffice even though a mismatch at **any** two chain positions is a minimal conflict.

Even a collection of nonminimal conflicts suffices for the second argument if avoiding them is *equivalent* to acceptance. Using incomplete, nonminimal explanations for both arguments can err in either direction.

## The hard part has moved

Deleting an assignment asks whether **any** acceptable completion exists. Reverting one edit while holding all other choices fixed asks a different question. An ordinary verdict on a complete system does not provide the former oracle.

In fact, suppose a learner can query only membership of complete binary tuples and must certify the exact partition. On an all-acceptable space of at least two bits, leave one tuple unqueried. All the answers also fit a space excluding just that tuple. In the first space every position is exchangeable separately; in the second the missing tuple is a minimal conflict spanning every position. So in the worst case an exact certificate from membership alone requires every tuple. A reasoned account of the component rules changes the information available, not just the order of the trials.

This gives [diagnostic richness](../../../theory/diagnostic-richness-constrains-outer-loop-learning-quality.md) a specific test here: does the evidence let the proposer rule out all completions and exhibit witnesses after removing each assignment? A longer log of one rejected execution need not answer either question.

The [earlier inquiry into reasons for rejection](../a-reason-for-a-failure-covers-more-than-the-failed-candidate.md) asked how many other candidates one reason can exclude. Here a reason excluding **one** candidate can determine the entire partition. Coverage and evidence about how to divide the system are different measures of a reason's value.
