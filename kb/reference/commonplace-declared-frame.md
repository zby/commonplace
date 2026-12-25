---
description: "Which people, tools and services count as Commonplace when assessing self-improvement or autonomy, and how to distinguish an operator’s contribution from what agents can do unaided."
type: types/note.md
tags: [self-improving-systems, learning-theory]
---

# The Commonplace system boundary

**An improvement by Commonplace need not be something its agents could have achieved alone.** Earlier records call this system boundary the *declared frame*.

## The boundary

**Inside:** the repository and its contents, the software and agents that use them, and designated maintainers in their improvement roles. The software includes commands, validators and the review store. The operator directing the agents is one of the maintainers.

**Outside:** other contributors, readers and advisers, the model provider and its weights, inference infrastructure and hosting. We can change which model we request, not the provider’s weights.

## Attributing improvements

Report who noticed the problem, evaluated the repair and decided to adopt it. Distinguish maintainers’ work from what agents and software did. Both count as part of Commonplace.

**Equal time spent on human assistance need not mean equal contributions.** In ten minutes, an experienced operator might recognize a recurring failure and suggest the decisive test. A newcomer might only report a symptom.

Can agents diagnose the failure from the shared record without the operator’s hint? [Pointing out the problem](../theory/removing-the-operator-can-hide-missed-problems.md) still leaves untested whether they would notice it.

Credit an outside adviser who supplied the diagnosis, even if Commonplace implemented the repair. Don’t credit the shared record for gains due to a model upgrade.

## Using this boundary

State any departure from this boundary. For example, the [whole software house](../theory/definitions/software-house.md) includes an adviser while they fill a required production role.

For a [self-improvement claim](../theory/definitions/self-improving-system.md), specify the period assessed and what counts as improvement. A local criterion may be narrower than the research program’s [practical objective](../articles/research-program.md).

---

Relevant Notes:

- [Commonplace as a reflective self-improving system](../theory/evidence/commonplace-as-a-reflective-system.md) — see-also: identifies who decided how to classify and validate tag guides
- [Methodological and computational closure track different changes](../theory/methodological-and-computational-closure-track-different-changes.md) — see-also: distinguishes what a method settles from who executes it
