# What must an interface preserve for questions asked later?

A source reader prepares a record. Another component later receives a quotation and must decide whether it occurs in the source. How much must pass between them? The crucial design choice may be **when the reader learns the question**, not how cleverly it summarizes the source.

## Derive a component rule from the required answers

Take finite inputs. The first component sees `x`, the second sees `y`, and the required answer is `f(x,y)`. Allow one deterministic message `h(x)`, no other access to `x`, and require exact answers for every pair. We want `g(h(x),y) = f(x,y)`.

Write one row of answers per `x`, one column per `y`. Two inputs may share a message exactly when their rows agree. A differing column would force the receiver to give two answers on the same inputs. Conversely, send a row identifier and have the receiver return its entry for `y`. Thus the least possible number of messages is the number of distinct rows. Every correct encoding using that many messages differs only by renaming them.

This specifies two rules and their coupling, hence a [system composition](../../../theory/definitions/system-decomposition.md). It is not yet a decomposition of a deployed reader. Nor did we derive the division of inputs, the direction of communication or the absence of a second lookup. Those were design assumptions. The table proves existence, not an economical implementation.

## A one-bit verdict can require an entire index

Fix `n` distinct candidate quotations. Suppose every subset can occur: for example, use distinct single-token quotations in documents made by listing selected tokens with separators. The rows are the `2ⁿ` occurrence vectors. Asking about any token on which two documents differ distinguishes their rows. A fixed-width record for later questions therefore needs at least `n` bits. A bit vector attains the bound. Here the index is a constructive implementation, not just a name for a row.

Let the reader learn the question first. Now it can send one bit. If the second component must first tell the reader which token to check, charge up to `ceil(log₂ n)` bits for that request as well. This alternative needs the reader and source available at query time; repeated queries can make the index preferable. The communication bound does not count the work of finding a match, and an unsupported yes/no answer is inadequate if the consumer requires independently inspectable evidence.

The [lookup repair example](./which-side-of-an-interface-can-repair-a-failure.md) held a particular message fixed and asked whether a downstream verifier could succeed. Here we permit the designer to invent the message. An impossibility that survives every encoding under one arrangement disappears when the question can travel upstream.

## What one counterexample teaches

Suppose we initially support only questions in `Q`. Group sources with identical answers on `Q`. Adding a new question splits each existing group according to the answer within it. No split is needed precisely when the new answer is already a function of the old message, assuming the message identified just those groups. For binary questions, one addition can at most double the number of messages. In the independent-token example it doubles it every time.

A pair of sources with the same old message and different new answers proves that changing the receiver alone cannot suffice. It does **not** show that another stored bit per source is necessary. A record with unused codes might accommodate the split. Nor can we in general populate the new field from the old records: that would contradict the very pair that forced the split. We may have to revisit the sources.

There is a useful asymmetry here. If we retained old source records richer than the minimum, we might answer the new question without reacquisition. A record with the minimum number of messages for the old questions discarded precisely those distinctions that none of them could detect. This qualifies [retention guided by a declared output specification](../../../theory/open-domain-memory-retention-needs-a-declared-output-spec.md): knowing what must be served today supplies a criterion for inclusion, not a reason to discard everything else when the questions may change.

## What breaks when only some questions apply?

Suppose a procedure need answer a question only when it applies. A dash means no answer is required, not a third answer.

```text
            Q₁   Q₂   Q₃
source A     0    –    1
source B     0    0    –
source C     –    0    0
```

A and B can share a message. B and C can share one. A and C cannot. There are two equally small two-message designs, depending on where B goes. A later requirement that B answer `1` on `Q₃` favors grouping it with A; `0` favors C. An initially arbitrary choice can determine which later demand is a receiver-only repair.

In general, connect two sources if they require opposite answers to some shared question. One message can serve a group exactly when no connected pair is inside it: for each question all applicable answers within the group then agree. Minimizing the number of messages is therefore the problem of coloring this graph with as few colors as possible. Any finite graph can occur: make one question per edge, applicable only to its endpoints, with opposite answers. If the receiver must also detect inapplicability, the dash becomes an observable answer and the original row argument returns.

So a weaker specification can require fewer messages while making the choice of a smallest interface less determined. Compare [remembering enough to choose or to continue](./remember-enough-to-choose-or-to-continue.md): being free to choose among several acceptable answers also removed uniqueness there.

[Other examples](./README.md)
