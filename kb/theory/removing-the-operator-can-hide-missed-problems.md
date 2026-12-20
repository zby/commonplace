---
description: "When investigations are the only record of trouble, even a perfect repair record cannot show how often an agent recognizes when to intervene."
type: types/note.md
traits: [title-as-claim]
tags: [observability, evaluation, warranted-autonomy, improvement-loop, self-improving-systems, learning-theory]
---

# Removing the operator can hide missed problems

An operator who opens an investigation does two things. They direct the agent’s attention to a problem, and they leave evidence that there was a problem to notice. Withhold the first contribution to see whether the agent can take over, and we may lose the second as well.

Suppose a wiki sometimes files drafts among published articles. The operator used to flag misfilings for an agent to investigate. Now the agent must decide when to investigate and whether to change the filing rules. Over a month it opens three cases, identifies three faulty rules and repairs all three. Every repair passes its checks.

Suppose those were the only three misfilings. Now suppose seven other rules each misfiled a draft and the agent overlooked all seven. If only investigations leave a record, **the record is identical whether the agent caught three out of three or three out of ten.** Even a complete transcript of each investigation starts too late to tell the difference.

The [operator-removal test](./computationally-directed-self-improvement-is-a-reallocation.md) asks whether a particular sequence of decisions can run to completion without the operator. The three repairs show that it can. They also show that the agent initiated investigations on its own. What they leave open is how reliably it [recognizes occasions to change its own methods](./questions/what-gaps-remain-in-our-learning-loop.md#unsettled).

## Observing without prompting

The operator could inspect the month’s filings and record suspected errors without alerting the agent. Compare the two lists after the month ends. A misfiling the operator flagged alone gives us a case to investigate. Was the filing wrong? Did the agent overlook it, or notice it and decide that correcting the document was enough? The absence of an investigation alone cannot distinguish those decisions.

Sending the operator’s list to the agent during the month would answer a different question. A good repair would show what the agent can do **once someone points out the problem**. The same limit applies to replaying a past failure: asking an agent to reconsider a draft can test whether it discovers a flaw without being told which one, but the request supplies the decision to take another look.

## Scope

The gap concerns problems that can occur without entering the record used to judge the agent. If the wiki preserves each draft’s intended status and actual destination at filing time, an evaluator can check every filing for that mismatch, including those nobody investigated. Matching those results against the investigation log shows which misfilings never prompted an investigation. It cannot by itself establish [which ones an absent operator would have caught](./causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md).

For a harder judgment, such as whether an article’s central claim needs reconsideration, both readers can miss the same flaw. Comparing their lists can tell us how often the agent raised the operator’s concerns. No amount of agreement reveals what both overlooked.
