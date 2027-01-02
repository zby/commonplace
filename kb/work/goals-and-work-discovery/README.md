# How can Commonplace make more use of goals to discover work?

**Posed by the operator on 2026-12-13.** The operator considers goals one of the highest-leverage ways to improve Commonplace. Investigate where extending their use would change what agents notice, propose and choose to do. Start from two corrections to the initial analysis:

- **Discovery can start from either end.** Given a goal, look for evidence of work worth doing. Given a new source, change or anomaly, ask which goals it bears on and whether it suggests a goal we lack. Keep both routes open.
- **Goals are already here.** The [KB purpose](../../../AGENTS.md#kb-goals-and-scope) guides the whole project. Collections set quality goals, such as [faithful source accounts](../../sources/COLLECTION.md). A [write brief](../../types/write-brief.md) can preserve what one note should accomplish for its reader. Instructions use *Auftragstaktik*: [give the agent intent and boundaries while leaving room to choose the means](../../instructions/cp-skill-write/SKILL.md). Where can these existing statements guide discovery as well as execution? What purpose, if any, is missing between them?

## The case that prompted the question

In [Ashpreet Bedi’s proposal](../../sources/the-proactive-agent-platform-2131797572226351178.ingest.md), a goal such as keeping documentation current survives completion of any one release’s updates. It directs agents to sources where they can find more work. The ingest recommended investigating when a stale review warrants a rerun. Reading the same source with the [unresolved frontier](../../reference/definitions/unresolved-frontier.md) in mind, the operator noticed a different opportunity: organize discovery by goal. Could an agent have surfaced both possibilities? What would it have needed to know?

## Threads to work through

- **Continuity.** When a task or workshop ends, which responsibilities remain? Where can a later agent recover the purpose, what has been tried and what change would make another attempt worthwhile, without maintaining a second backlog?
- **Discovery and reconsideration.** What should an agent look for again when circumstances change? Build on the [existing selection trials](../unresolved-work-reconsideration/README.md) and investigate proactive synthesis below.
- **Focus and overlap.** What evidence does a goal help an agent select, and what does it hide? Can one action serve several goals, or expose a conflict between them? The [local and global thinking workshop](../local-global-thinking/README.md) asks when the relation itself deserves investigation.
- **Choice and authority.** What must an agent report so someone can [compare opportunities across goals](../../theory/context-isolation-for-focus-conflicts-with-global-prioritization.md) without repeating the investigation? Who may propose, adopt, revise or retire a goal? How do we notice when a convenient measure improves at the expense of the purpose? Compare [clarifying an end with changing it](../operationalization-goals-grounded-concepts/README.md).
- **Further borrowing.** Revisit Bedi’s other ideas, including scheduled and event-driven discovery, findings that need no task, and supervision across goals. For each, ask what Commonplace already does, what problem remains and what would justify borrowing more. Separate the author’s proposal from demonstrated results and our own extensions.

## Proactive synthesis: what can we do now that neither source suggested alone?

The operator placed this question here because it concerns the unresolved frontier. In [Bedi’s pilot example](https://x.com/ashpreetbedi/status/2131797572226351178), Sales reports a customer waiting for production credentials. Days later, Engineering reports that a demo environment is live. An agent could connect the reports without waiting for someone to ask. The immediate opportunity is to check whether the customer can test there. Neither report establishes that the demo meets the customer’s requirements.

Look for Commonplace cases where combining independently acquired evidence reveals a previously unrecognized next step, reopens a blocked investigation or rules out work that appeared useful. For example, a workshop might record a judgment agents could not reliably make. A later model evaluation might make it worth comparing the test conditions with the workshop’s requirements. That comparison could be actionable even while delegating the judgment remains unjustified.

For each case, ask what each observation supported alone, what follows only from their combination and who can do what now. Did a standing goal help find the combination, help recognize its value after the fact, or both? Could starting from the incoming evidence reveal something the established goals would have hidden? Keep findings with no present action distinct from frontier work. Even an actionable step still needs authorization.

The operator’s [DayDreaming experiment](https://github.com/zby/DayDreamingDayDreaming) asked whether an LLM-based system could generate a novel idea. Its [known-target test](../../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md) gives us a different question for this workshop: can agents recognize a useful next step **without being given the answer to look for**, at a cost worth paying? In [selection-based learning](../../theory/definitions/generate-and-test-learning.md), synthesis can supply proposals. Choosing a task once is not itself learning; that requires evaluating and retaining a change for later use. General methods for sampling and criticizing combinations are also under investigation in the [conjecture-store workshop](../conjecture-store/research-notes.md#5-connection-discovery-against-isotropy).

## Evidence and closure

Judge additional machinery against what agents can already do: [the current task finder](../../instructions/find-next-straightforward-task.md) accepts an objective. In worked cases, record the starting point, evidence, candidate and what difference the goal made. Look for useful work missed, rediscovered or newly formulated, the cost of finding it and whether the operator would commission it. More candidates alone do not count as progress.

Keep working evidence here and link to decisions owned elsewhere. This framing authorizes investigation, not changing standing goals, starting recurring workflows or executing discovered work. Close when the cases support a recommendation on where to extend goal use and where existing practice suffices, and the remaining borrowing leads have a disposition. Extract durable results and retire the workshop under the [workshop conventions](../COLLECTION.md#closing-a-workshop).
