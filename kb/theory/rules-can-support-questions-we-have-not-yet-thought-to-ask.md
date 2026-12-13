---
description: "Compare designs before you know which guarantees maintainers will need. A publication rule shows how to anticipate useful distinctions and what a later inspector can leave out."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [artifact-analysis, learning-theory]
connected: "2026-12-12"
---

# Rules can support questions we have not yet thought to ask

A KB designer can expect questions about who may publish what without knowing which exceptions, new roles or incidents will prompt them. That is enough to compare designs. **Which facts about publication could a maintainer establish once and reuse across those questions? Which parts of the system could they then ignore?**

## What survives a change of question

Suppose a model drafts a note and proposes a destination. The KB has two kinds of space: public and private. The policy says that only editors may publish to public spaces. Two designs pass the same tests.

In one, the model reads the policy and decides whether to publish. The instruction gives maintainers a premise about what the policy permits. To establish what the system can actually publish, they still need evidence about how the model acts on that instruction.

In the other, the model can only submit a request. A service rejects a write to a public space unless the caller is an editor. This gives a candidate **exact** rule about successful writes. Establishing it requires checking that every write passes through the guard, that the service gets role and visibility from trusted records rather than the request, and that both values still apply when the write takes effect. If the storage service alone can commit writes, its access controls and transaction logic may suffice. If each client is responsible for calling the guard, [checking every path can exceed the inspection budget](./symbolic-specification-does-not-guarantee-affordable-inspection.md).

Suppose the maintainer establishes the rule. A new translation agent using only a non-editor account on the same path falls under it immediately, whatever mistakes it makes. That is a new caller. Now consider two new *questions*.

- **How much capacity does a public audit log need?** Suppose the log adds one entry per successful write to a public space. During a batch job, four fixed editor accounts each have a quota of 100 successful writes, and no other account can act as editor. The log needs room for at most 400 new entries from writes during the job. The editor quotas alone put no bound on writes by non-editors. The publication rule lets the maintainer leave out all non-editors, however many agents submit requests.
- **After a migration makes private spaces public, must every visible note have been written by an editor?** The rule permits a non-editor to write a private note before the migration. It says nothing about whether the migration exposes that note. The maintainer needs a rule about changes to visibility as well.

## What to compare before the questions are known

The design choice is which premises to make available for reuse. Three comparisons help even when the only recurring concern we can name is publication.

1. **What distinction does the part express, and how does it take effect?** This is its [representational form](./definitions/representational-form.md). The instruction states the policy but leaves compliance to be established. The guard applies the distinction mechanically. A learned filter might implement the same policy without stating it separately, leaving the inspector to recover the rule.
2. **Which event does the rule govern?** If the concern is who makes material public, compare a check on writes with a check on every transition to public visibility. They can coincide today and diverge as soon as spaces can change visibility. If the concern is who wrote the material, the system may also need to preserve authorship.
3. **What would force a maintainer to check the argument again?** A new route to storage calls path coverage into question. Caching roles raises a question about freshness. Replacing a model that can only submit requests changes neither premise.

A [recursive decomposition](./definitions/recursive-decomposition.md) describes parts, their rules and how they combine. In the capacity calculation, the service rule stands in for the service's internals and combines with the quota rule. The agent's internals drop out for a different reason: the service rule holds for *every* request the agent could submit. A designer can arrange both kinds of savings without anticipating the audit log.

## Scope

Choosing which distinctions to preserve is a bet. Existing policy exceptions and independently changing components suggest where another question might arise. A shared check costs work to maintain and can prevent useful exceptions. If the policy is unsettled, exposing the decision for review may be worth more than enforcing today's reading everywhere.

These comparisons suggest where to look for reusable rules. [Decomposition-based answerability](./definitions/decomposition-based-answerability.md) asks whether an inspector can obtain and use rules to answer a particular question within budget, exactly or within a warranted tolerance for exceptions.

---

Relevant Notes:

- [Sound abstractions withhold answers while idealizations accept bounded errors](./sound-abstractions-withhold-answers-while-idealizations-accept-errors.md) — extends: why an exact rule about writes can leave a question about later visibility open without admitting any exceptions.
- [A check can pass without testing what the user needs](./exact-implementation-does-not-validate-a-requirement.md) — extends: how to tell whether the service failed to check a write or the policy targeted the wrong event.
- [Eigenius](../agentic-systems/reviews/eigenius.md#persistence-does-not-imply-a-uniform-verification-history) — evidenced-by: illustrates the limit on path coverage. An institutional check on loads does not cover ordinary program commits.
