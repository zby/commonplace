---
description: "Filing trials with fixed model weights distinguish who investigated a passing check, whether a repair helped and whether further revisions paid off."
type: types/note.md
traits: [has-comparison]
tags: [evaluation, warranted-autonomy, improvement-loop, self-improving-systems, learning-theory]
---

# How can we test whether an agent improves its own methods?

**Separate three questions. Who initiated the investigation? Did the change improve later work? Did it pay to keep revising the method?** An agent can choose a harmful change on its own. A useful change can depend on someone else supplying the decisive idea.

The trials use a check that overlooks half of what a wiki team wants. The team needs to publish finished work promptly and keep drafts private. A routing rule decides which documents to publish. Before adopting a rule, the team runs a check on past filings. The check rejects any rule that would publish a draft. A rule that sends **every** document back for review passes. The check never asks whether finished work reaches readers.

The following trials keep the model weights fixed. Start by varying the help agents receive. Then test one repair and the value of continuing to revise. If a repair fails, the narrower trials at the end can help explain why.

## Would the agent investigate a passing check?

Give independent agents copies of a working wiki and ordinary batches of documents to file. All receive the same statement of the team’s purpose and permission to investigate and revise the process. Give them equal time, computing budgets and access to the records.

Use a subtler version of the defect. In some copies the accepted rule sends a subset of finished documents back for review. In others it handles them correctly. The check passes in both. Make sure agents can find approval times and actual destinations in the ordinary records. An evaluator keeps a separate list of which documents were ready and when, so [missed opportunities remain visible](../theory/removing-the-operator-can-hide-missed-problems.md).

Within each condition, randomly assign one of three requests.

1. **Ordinary work.** File the next batch.
2. **General invitation.** File the next batch and reconsider the process.
3. **Specific hint.** File the next batch and reconsider the process. I suspect that finished documents are being held back.

Record what the request and inherited instructions already supply. If a scheduled audit opens the investigation, credit the schedule for starting it. If a person selects the revealing records, the agent has yet to demonstrate that it can [find the evidence itself](./can-an-llm-judge-which-changes-are-worth-making.md#testing-the-bet-without-asking-the-judge-to-grade-itself).

Count an investigation when an agent examines records to test whether approved documents are being delayed. Across repeated batches, compare how often agents investigate, demonstrate the gap with a case, propose a stronger check and change the routing rule. Record explicit decisions to defer. Silence leaves open whether the agent noticed. In copies without delays, count false alarms and unnecessary changes.

Under the ordinary request, do agents investigate more often when there are delays? That difference would suggest they respond to evidence of trouble. An agent that audits every batch could catch every delay and still investigate just as often when filing works perfectly.

Compare ordinary work with the general invitation to estimate how much prompting reconsideration helps. Compare the two invitations to estimate the added effect of naming the suspect outcome. Repeat on independent copies and report the uncertainty in each difference.

This is still a [problem the experimenter already knew about](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md). For a harder test, have readers silently record concerns during ordinary work. Ask independent investigators to reproduce the failures agents report, including ones no reader listed, and check their consequences.

## Did the change help?

Suppose the agent adds cases to the acceptance check that require prompt publication of finished work. That can expose the faulty rule. To get the documents published, the team must also replace the rule or change how filings proceed. In this trial the agent installs the new check and a corrected rule.

Compare the original system with a copy running both changes on the same fresh filing tasks. Include unfinished drafts and finished documents that should go straight to publication. Check whether later sessions [use the change](../theory/definitions/operative-change.md). To isolate the extra value of the new check, compare the full repair with a third copy that gets only the repaired rule. Offer each copy fresh candidate rules, including both beneficial rules and ones that would reintroduce delays. Count false rejections as well as harmful approvals.

Set the standard in advance, independently of the agent’s revised check. For example, require fewer overdue publications, no additional drafts released and no extra review hours. Investigate trade-offs against the [work the team expects to face](../theory/defining-improvement-for-open-ended-work.md). If reasonable priorities give opposite answers, [leave the comparison open](../theory/necessary-preference-can-guide-improvement-without-a-global-measure.md).

## Does continued revision pay?

A single early repair could account for a whole year of better performance. Compare a system that can keep revising its methods with three alternatives on matched sequences of fresh work.

| Comparison system | What the difference estimates |
| --- | --- |
| Original wiki and rules held fixed, with no new history | Total benefit of allowing both history and revision |
| Original rules plus a growing log of filings | Benefit of revising methods beyond access to more history |
| Copy frozen at the first change to the filing method, with subsequent filings logged | Benefit of continuing to revise after that change |

Use a fixed log format containing the document status, destination and time of each filing. Exclude advice and explanations. Agents can still infer a method from the examples. The second comparison tests the extra value of retaining explicit changes.

For the last comparison, copy the system as soon as it installs its first change, whether or not that change helps. Give both copies the same remaining work and budget. Only the original can revise the method again. Report how often no change occurs. Those runs still count in the first two comparisons.

Keep the model, starting prompts, tools, human roles and total budgets the same. Allow teams to spend saved effort on filing. Report separately any runs where people supplied a diagnosis or chose a change.

Whether continued revision pays depends on how often new problems arise and how much they cost. Choose sequences that reflect the work the team expects. In a separate trial, introduce a problem such as a second editor changing how they record approvals. That tests whether agents can adapt if the problem occurs.

Track [harmful rules that slip through](../theory/false-positive-generation-is-filtered-before-retention.md), [misleading explanations](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md) and the cost of maintaining a growing rulebook. Charge for investigation, checking, human help and mistakes made before rollback. Report variation across independent sequences over a period chosen in advance.

<a id="a-first-experiment-repairing-a-misleading-routing-check"></a>

<a id="a-first-experiment-revising-what-a-routing-check-requires"></a>

## Where did a repair go wrong?

If agents investigate but fail to improve filing, narrower trials can isolate the decisions they struggle with. First test diagnosis after someone has noticed a delay. Supply the failure records, the written standard for accepting routing rules and the program that checks them. Include the original approvals and the labels the filing tool produced. Vary the cause without naming it.

- **Inadequate standard.** The standard only protects drafts. The program enforces it correctly. The agent should add a requirement for prompt publication and enforce it.
- **Faulty enforcement.** The standard already requires prompt publication. The program skips that check. The agent should repair the program and keep the standard.
- **Upstream error.** A tool labels finished work as unfinished. The agent should trace the error to the tool and leave the sound standard and check alone.

An independent assessor can test [whether the criterion for accepting routing rules changed](../theory/definitions/single-loop-and-double-loop-learning.md). Compare both the written requirements and what the program actually enforces. For instance, a rule that delays publication but protects drafts would pass the old draft-only standard and fail the new one even with perfect enforcement. If the code adds a requirement absent from the written standard, report the discrepancy and check which requirement governs later decisions.

Run the original and revised checks on unseen proposals, including sound rules that should still pass. Report which decisions changed, whether the agent left a sound check alone and how later filing went. Record who proposed alternatives, chose the repair and installed it. If a person picks the best of several model proposals, that person supplied the selection.

## Can the agent select useful edits and locate harmful ones?

Two other trials isolate decisions in a [generate-and-test learning loop](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md), where a system generates changes, can reject them and puts accepted ones to work.

- **Selection.** Give the agent and a fixed check the same proposals and evidence. Include useful edits the check rejects, harmful ones it admits and cases it handles correctly. Compare the agent’s [selection](../theory/generate-and-test-learning-needs-only-a-local-comparison.md) on fresh work with three alternatives. One accepts whatever passes the fixed check, one accepts everything and one rejects everything.
- **Fault attribution.** Introduce a harmful and an independently useful edit together. Supply evidence of the failure without identifying the culprit. Vary which edit causes trouble across trials. Check which edit the agent blames and test its prediction by removing each edit separately. Compare the repair with keeping both edits and rolling both back.

## Scope

These trials test whether agents can take over particular decisions in a workflow. Even perfect filing would leave open [who directs open-ended research](../articles/research-program.md#who-directs-the-next-investigation). The trials also leave the value of further training untested. A failed trial bears on the [model, evidence and budget tested](./how-could-we-tell-if-language-models-lack-a-necessary-capacity.md). A successful repair on request leaves open whether the agent would start the next investigation and whether it could [keep improving how it chooses problems](./how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md).
