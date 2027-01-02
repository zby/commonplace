# Learning by revising executable rules

Posed by the operator on 2027-01-01. Use Jiayi Weng’s experiments to develop the underexplored **formal-symbolic** part of Commonplace’s account of learning. What can an agent change by revising an executable rule, and what can the next investigator work out from the resulting program?

Keep the whole system in view. An agent can follow a written search instruction, change a rule a program executes, and leave the program to fit numerical parameters. [Representational form](../../theory/definitions/representational-form.md) concerns how a consumer uses each distinction. [Decomposition-based answerability](../../theory/definitions/decomposition-based-answerability.md) concerns what an inspector can derive from the parts and their interaction for a particular question within budget. Neither follows from the file extension.

**Start with [How can a learner afford to check which skills still work?](../../theory/questions/how-can-a-learner-afford-to-check-which-skills-still-work.md)** Ordinary performance can reward changes that push checking costs in opposite directions.

- [Recurring interference](../../theory/recurring-interference-can-favour-changing-how-parts-combine.md) can favour removing a requirement future additions would otherwise have to meet.
- [Work with new partners](../../theory/work-with-new-partners-can-renew-a-premise-for-later-revisions.md) can keep a useful restriction in force across replacements.
- [Removing redundant work](../../theory/removing-redundant-work-can-make-the-same-change-harder-to-check.md) can leave a later investigator with a separate question about each program that used to be protected.

**[Which changes can a growing system still afford?](./comparison.md)** Software histories and learning studies give stronger reasons to expect reuse that speeds acquisition than reuse that makes old guarantees cheap to check. The [earlier comparison](./renewal.md#next-decision) distinguished growth under a stable agreement from changing it. In seL4, the old guarantees could also remain intact but cease to suffice.

## Fourth pass summary

The most useful evidence came from cases in which *the same earlier work* had different consequences:

- Bundling seL4 operations required less than a quarter of a person-month of proof effort. New requirements reaching old operations took much longer. The team also left a latency improvement unmade because of the proof work it anticipated.
- LILO's learned functions helped a timed search compared with the starting primitives. The language model working alone did worse with anonymous functions than without library learning. A reusable result need not help the process that produced it.
- Earlier training can prepare a network to learn a new combination. Designers can also restrict later weight changes so a limited guarantee survives. Those are different achievements. Evidence for the first does not show that learning will discover the second.

These contrasts change what we should expect under specific conditions. They do not establish how often checking dominates the cost of improvement, or whether constructing programs scales better than fitting weights. See the [comparison](./comparison.md) for the populations and competing explanations.

## Fifth pass summary

**[Which improvements became worth attempting?](./selection.md)** Checking a design can suggest what to build. The SCION team credits work on a proof with suggesting a stronger protection that developers implemented. In seL4, knowledge from verification shortened one patch, while expected proof costs discouraged another improvement.

Cheaper checks could expand the work a learner attempts, or draw effort away from important changes outside the family it knows how to check. More trials inside that family do not distinguish the two. The [METR recount](./selection.md#appendix-completion-after-submission) shows how a comparison of completion rates can change with the developers represented.

**Next:** Follow a previously stalled request across a change in how a team checks its work. Did the new reasoning make the old solution acceptable, suggest a new one, or leave the request untouched? Track what happened to other demands under the same budget.

**[What to update in the research program and supporting notes](./ledger.md#which-existing-texts-should-change).** Keep the two bets. Ask how retaining a method changes which questions the team pursues and therefore how often it uses that method.

The [renewal investigation](./renewal.md) continues the [scaling inquiry](./scaling-plan.md). The [working argument](./argument.md) and [selection decisions](./decisions.md) record earlier drafts, now superseded by the library notes. See the [integration plan](./plan.md), [thread map](./threads.md) and [ledger](./ledger.md#third-pass-two-opposing-pressures) for review obligations, prior coverage and evidence. Keep raw runs in workflow state.

Close when every thread has a supported destination or an explicit reason to set it aside, the new contributions are integrated into the library, and every new note has both named comments, full review, editorial decisions and final validation. Preserve open research questions in durable destinations before removing this workshop and its navigation entry. Missing reviews block closure.

The commission covers ingestion, discovery, writing, review and editorial integration. It does not authorize changing production procedures, running benchmark experiments or treating the speculative extensions as findings.
