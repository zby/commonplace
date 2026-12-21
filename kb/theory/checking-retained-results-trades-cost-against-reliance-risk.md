---
description: "When to recheck a stored result depends on what readers skip if they trust it. Compares a retired completeness check with a report of suggested links."
type: types/note.md
traits: [title-as-claim]
tags: [context-engineering, kb-maintenance, claims-and-grounding]
---

# Checking retained results trades cost against reliance risk

A stored result can save work if readers use it instead of repeating the search or calculation that produced it. [Computing inputs before an LLM call](./frontloading-spares-execution-context.md) can spare the model that work. Keeping the result lets later calls share the saving. But what if each reader checks it first?

Repeating the original calculation at the same cost on every use gives up the saving. A cheaper check may still pay, even on every use. For example, a program can repeat a calculation more cheaply than an agent reasoning through it again.

Against the saving stands the risk of reliance. A retained result goes stale because its source and the copy have separate update paths. A stale copy can also hide its own error: when a consumer treats the copy as exhaustive and stops on it, the copy suppresses the search that would have exposed what it misses. This is how [indexes lower recall when they suppress retrieval that would find more](./indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md). This requires that the consumer actually stops and that the suppressed search would find more task-relevant material.

How often to check a retained result therefore depends on the cost of checking relative to the risk of relying on stale or wrong content. Accepting some risk between checks can be right, provided it is an explicit choice rather than a hidden consequence of trusting the copy.

## When a check lets readers stop looking

Under [Commonplace’s former rule](../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md), a topic page marked `complete: true` promised to cover every document carrying the tag in participating collections. Each document had to be linked directly or carry a tag whose page was linked. Readers who needed every member could stop there.

The validator checked coverage when the page was validated, not every time someone read it. If a new member appeared between checks, a reader who trusted the mark could miss it. Even a fresh check established only that the page covered the tagged documents, not that every document deserved its tag.

A reader who searched independently could catch the omission but gave up the shortcut. The operator saw agents checking membership anyway. [Commonplace retired the mark](../reference/adr/140-tag-heads-are-selective.md) rather than check it more often. More frequent checks could have shortened the time an omission went undetected. They wouldn’t tell us whether readers relied on the page.

## The connect report: candidates whose reuse can be reasonable

A [connect report](../types/connect-report.md) records one discovery pass for a target artifact and proposes candidate links. Its contract tells readers to treat the contents as suggestions to evaluate, not as state already in the KB, so it does not authorize stopping the way the mark did. Assessing a candidate against the target's actual claim, evidence and contract calls for judgment. Some properties remain mechanically checkable, such as link resolution and required sections, but checking them does not reconstruct that judgment.

Rerunning discovery costs real work, and the result's dependencies are broad. A pass reads indexes and runs searches across the KB, so material added anywhere it searches may change what a renewed pass finds. The design difficulty is tracking a sufficient dependency set, including newly added relevant material. Reusing an earlier report can be reasonable when rerunning costs more than the risk accepted for the task. That risk is not zero: a consumer that treats a report as the full set of connections falls under the suppression mechanism, and a missed connection need not announce itself.

## No known change does not establish freshness

If some relevant changes can go unreported, the absence of a report does not establish that the result is still fresh. Assurance dates from the last check.

## What a mechanical check requires

A mechanical check derives a retained result from, or compares it against, identified available inputs. Relying on one requires:

1. **A derivation or comparison rule** that can be applied without judgment.
2. **A locatable copy and source:** the checker can find the retained result and the inputs it depends on.
3. **A source available at check time.**
4. **A sufficiently trustworthy checker.** Testing or centralizing a validator lowers the cost of assurance but does not prove the validator correct.

These conditions make a check possible and worth relying on, not free or current. The mark’s contract defined the rule and identified the inputs. It could not guarantee that the inputs were available at check time or that the checker was trustworthy.

## Scope

- The trade-off is qualitative. No costs, risks or refresh intervals are calibrated.
- The note makes no claim about how often consumers stop on a copy or how often the fallback search finds more.
- The connect report's candidate-only status is a contract on readers, not evidence of how consumers behave.

## Open Questions

- When is a checker trustworthy enough to rely on?
- Do omissions in candidate-only results such as connect reports usually fail silently?

---

Relevant Notes:

- [LLM recompute cost shifts the store-vs-recompute balance](./llm-recompute-cost-inverts-the-store-vs-recompute-default.md) — grounds: why costly model-side recomputation can make a retained result worth keeping, when its total expected cost beats the alternatives
- [History has one chance to become checkable](./history-has-one-chance-to-become-checkable.md) — contrasts: content with no later source to check against, where condition 3 fails
