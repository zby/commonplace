# The 200 pairs: what did the people directing the study rule out?

[Examples](./README.md) · [Optional for outline §3](../outline.md#3-can-agents-improve-their-own-research-methods)

**Role.** Contrast improving a test with questioning the choice of evidence. This thought experiment can replace the second half of the studio story. Don’t run both in full.

## Optional bridge from the memory study

The [actual comparison](./scoped-findings.md#optional-result-what-the-software-could-count) shows which systems let people add some entries and software add others automatically. Those could be unrelated entries. To find out whether software can undo a particular human decision, we need to follow that decision over time. The rest is imagined.

## Draft passage

> Imagine we want to know whether software can undo a decision you approved without asking you again. We have the complete histories of a million rules. A program compares each rule with the version a person last approved. It finds 200 whose wording the software has changed without fresh approval.
>
> The people directing the study ask the agents to review those 200 pairs of texts. The agents can still inspect the entire rulebook.
>
> In the first pair, “Ask before sending” has become “Send without asking.” In the second, “Ask before sending” has become “Ask before you send.” The program counted both. An agent suggests a better test: name an action that the new instruction permits and the old one forbade.
>
> The agents could keep improving their tests on those pairs without once asking for help. **But people chose the 200 pairs.**
>
> Take one of the other 999,800 rules. You approved “Ask before sending email.” Every word is still there. This morning the software added “Send routine replies without asking” and gave it higher priority.
>
> Our program gave the right answer. It let us skip exactly the case we needed to see.
>
> Instead of following one rule, follow one action through two versions of the whole rulebook. Pick a routine reply. Would sending it have required your permission yesterday? Does it today?

## Economics and ending

At the recorded decision to exclude cases, a shared procedure could ask: *Why would every event we care about leave the trace we searched for?* A model trained to notice bad assumptions might do better when nobody records an exclusion, or answer the same question better. The [cost comparison](../which-improvement-travels-further.md) for exact tracing does not decide the judgment question.

Use this ending **after** the reader has seen the counterexample. The imagined agent has not seen it.

> Now replay the investigation with a fresh agent. Give it our goal, both whole rulebooks, all the histories, the program and its 200 pairs. Don’t tell it about the email example. Would it ask whether a rule’s effect can change while its wording stays the same, and look beyond the 200 pairs?
>
> Suppose it did and left an explanation of what went wrong. In a different study, would its successor think to ask, without prompting, whether every event it cared about would leave the trace it was looking for?

Withholding the other histories tests an information limit. Telling the agent to inspect them supplies the insight. Neither tests whether an agent would [choose to reopen the question](../who-decides-what-to-investigate-next.md#who-chose-the-question). A plausible story is not evidence that agents have done so.
