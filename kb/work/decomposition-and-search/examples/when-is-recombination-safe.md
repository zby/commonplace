# Which parts can we inherit independently without losing a requirement?

Two working programs need not yield a working child. Rather than ask which child will succeed, reverse the question: **given a property to preserve, what is the finest division into parts that we can freely exchange?**

## Start with a proposed cut

A handbook procedure has a generator, a checker and an installer. The generator and checker must agree on a record format. The checker always sends the installer a standard approval message. Suppose either of two installers can act on that message. Encode a configuration as three bits in that order. The acceptable configurations are

```text
000   001   110   111
```

Inheriting all three settings independently can break the procedure. Inheriting the first two as one block and the installer separately cannot. This conclusion is relative to the requirement. If one installer mishandles withdrawals, adding a requirement about withdrawals may change which parents qualify.

## An exact test

Fix a finite set of positions and a nonempty set `S` of acceptable tuples. Count an inadmissible assembly as unacceptable. A cut `A` is safe if, for **every** `x,y` in `S`, copying the positions in `A` from `x` and the rest from `y` also yields a member of `S`. This models unrestricted inheritance, without repair or post-selection.

Project `S` onto the two sides. Safety says exactly that `S` equals the Cartesian product of these projections, with positions restored to their original order. One inclusion always holds. For the other, each projected half came from some acceptable parent. Safety lets us put those halves together.

The analogous test for any partition is that `S` equals the product of its block projections. If each block is a safe cut, we can assemble any combination one block at a time, keeping an acceptable intermediate tuple. Conversely, unrestricted block inheritance includes each single-block swap.

## A consequence: there is a unique finest safe partition

Suppose two designers propose safe cuts `A` and `B`. Must we choose between them?

1. Copy `A` from `x` into `y`, obtaining an acceptable `z`.
2. Copy `B` from `z` into the original `y`.
3. Exactly the positions in `A ∩ B` now come from `x`. The result is acceptable. So the intersection is safe.

Complements are safe by exchanging parents. Group positions that no safe cut separates. Each group is the intersection of all safe sides containing one of its positions, hence safe by finite intersection. These groups form a partition. Every safe partition must keep every such group together. This gives a unique finest one for the fixed positions, acceptable set and exchange operation.

Thus any two universally safe partitions can be refined together. If combining two supposedly safe divisions breaks the system, ask whether one was checked only on a few parents, depended on a repair step, or protected a different property.

## Why pairwise checks miss the blocks

Require instead that the third bit equal the XOR of the first two. Every possible pair of values appears at every pair of positions among `000, 011, 101, 110`. Yet swapping a single bit that differs between parents breaks parity. Every nontrivial cut of three positions has a singleton side, so the finest safe partition has just one block.

Change coordinates to the first two bits and a third bit recording whether parity is violated. The acceptable set is now all tuples with third bit zero. Independent coordinate crossover is safe. Copying a new first coordinate while preserving parity can require changing the original third bit too. We have changed what inheritance does, not discovered that the original bits were independently exchangeable.

## What the test cannot establish

The partition belongs to an acceptable set in a parameterization, not automatically to a [system decomposition](../../../theory/definitions/system-decomposition.md). It says nothing about which components exchange messages at runtime. A singleton acceptable set makes every cut safe but supplies no variation. Enumerating all acceptable tuples to learn the partition could cost more than the search it was supposed to help. And a learner willing to reject some children may benefit from cuts that fail this universal test.

[Other comparisons](./README.md) · [Expected score rather than guaranteed preservation](./mutation-and-the-multilinear-extension.md#the-same-calculation-describes-recombination)
