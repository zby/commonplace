# An unchanged key can stop identifying its record

Two registrations claim one job. Reading their selectors might reveal which deletion would drop service elsewhere. But if jobs are independent and a wrapper can dispatch just the disputed job correctly, the [comparison with doing nothing](../../../../theory/selection-based-learning-needs-only-a-local-comparison.md) is already settled. Making deletions cheaper to assess need not make an improvement cheaper to choose.

The harder question is **whether the correctness of the one changed answer depends on an answer that stays the same**.

## Let both sides use the wrapper

A catalogue exporter refuses the cover sheet because two registrations claim it. Both investigators know why. Both can intercept the cover alone, try any repair or replace the exporter outright. A citation carries only an integer key from `0` through `N`. Approval requires assurance that the cover will get a permanent key, that every ordinary record will keep its key and that no two records will share a key. A harmless change that might leave the cover unserved is not enough.

A merged archive has records `1` through `2N` and one fixed legacy record `s`. This catalogue takes the even-numbered records. Both investigators know the complete form of the old numbering rule:

> Record `2i` gets key `i`, except that the archive’s designated legacy record `s` gets key `0` if it belongs to this catalogue.

Both can look up any ordinary catalogue record, one key per query. Trials provide the same access, with no reverse lookup or report of collisions with unrequested records. Only one investigator can also read `s` in the rule the exporter actually runs.

- If `s` is odd, the cover must get `0`.
- If `s = 2j`, record `2j` already has `0`. The cover must get `j`, the key that record vacated.

Every installation admits a repair. Reading the selector and checking whether it applies picks one. Passing ordinary records through unchanged proves equality of the old keys, not that they remain unambiguous.

## When is this a saving in decision cost?

Suppose every ordinary record tried so far returned its usual key. Pick any untried record `2j`. The observations fit both an odd `s` and `s = 2j`. No key works in both. Even an adaptive wrapper must distinguish them before it issues the key. On an installation with odd `s`, that takes all `N` ordinary lookups without inspection.

But if the wrapper may scan on first use and issue the missing key, **one can approve that policy now**, without a single trial. Inspection saves execution work, not necessarily any work deciding.

Suppose only `q` lookups are possible between approval and issuing the key, including installation work, with `0 ≤ q ≤ N`. Then in the worst case `N − q` lookups are necessary **before approval**. They also suffice: save the results and check the remainder later. This counts lookups, not elapsed time; inspection assumes a cheap, trustworthy read of the live selector.

There is a version with no lookup limit. Require the old numbering rule to hold for **every positive even input**, including future records. Let `s` be any positive integer and allow all nonnegative integers as keys. On an odd-`s` installation any finite scan still leaves an untried `2j`. No wrapper using only those lookups can guarantee both that it will issue a key and that it will never collide.

## What must every repair establish?

Even if the client specifies the answer — the cover must get `0` — the same uncertainty matters. An odd `s` warrants the known wrapper. An even `s` requires leaving the failure in place: no rewrite can meet that request and preserve the old citations.

Before crediting inspection, try to justify **one affordable policy that works for every old rule still consistent with the evidence**, allowing for what it can learn after approval. In the finite catalogue, permitting one extra key outside the old range would solve the free-choice case immediately. A reverse lookup for `0` settles either case in one query. A comparison restricted to deletions would miss both ways around inspection.

*E · 2026-12-13 UTC · about 11 minutes, one session.*
