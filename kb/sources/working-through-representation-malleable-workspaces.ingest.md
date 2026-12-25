---
description: "MalleableSpace shows how people revise groupings and use them to direct agents. It suggests a handoff test for a shared wiki, not a demonstrated advantage over linked records."
source: https://arxiv.org/abs/2610.30893
captured: "2026-12-25"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 5d3ca9155a646c2eb25d59c1cd5075a86dedb892fea773c7124e092cd5abea00
ingested: "2026-12-25"
occasion: "What does a shared editable wiki add to search, linked records and other ways of organizing open-ended knowledge work across investigators?"
type: types/ingest-report.md
domains: [MalleableSpace, spatial hypertext, representational grounding, human-agent sensemaking]
tags: [architecture, context-engineering, agent-memory, learning-theory]
learning_claims: true
---

# Ingest: Working Through Representation: Malleable Workspaces for Human–Agent Knowledge Work

## Classification

Nan Chen, Long Ling, Luna K. Qiu, Zilong Wang and Yuqing Yang report an HCI study combining a conceptual model, a coded literature comparison and a field deployment of their own prototype. The manuscript identifies itself as an arXiv preprint. Placeholder conference details and inconsistent publication dates do not establish peer review.

## Summary

A conversation records how work unfolded, but a claim may span several turns and the evidence for it may now count against it. Chen and colleagues call the current, editable arrangement of such units and relations the Work Representation. People and agents can revise that arrangement, use it to guide action on a distinct object such as a manuscript, and bring selected results back. Among 61 implementations from 58 papers selected for already using revisable work in agent actions, more supported incorporating outputs locally than reorganizing existing material. In a three-month formative deployment of the spatial prototype MalleableSpace, seven experienced agent users pursued their own projects. Participants described revising agent-proposed groupings and, after integration with their own agents, using organized material to direct changes outside the canvas.

## Contribution assessment (our opinion)

The useful advance over accounts of how people steer generation appears to be a way to diagnose where continuity breaks after generation. An agent can reorganize issues yet leave a person to relay the resulting decisions to a coding tool. That breakdown prompted the authors to distinguish changing the plan from changing the code. The comparison shows that this distinction applies across interfaces; whether independent designers can use it to improve outcomes remains open.

## Quotes

No source quotes have been retained yet.

## Connections Found

The paper gives a concrete example of [active work state rather than chat history](../theory/active-work-state-is-not-retrospective-memory-or-chat-history.md). One participant kept an undecided choice as a text node and selected it with the relevant material to reopen discussion. Another used the same thematic notes with agents in different harnesses. A fresh agent could inherit the question and its organized evidence without inheriting the conversation. The note also asks what evidence would close the question and when to retire it. The prototype leaves those judgments to users. For a wiki, the open question is whether another investigator can act on that organization without the original author's guidance.

## Learning Claims (our opinion)

The adaptation here is in how a person and agents organize work together. In §5.3.2, P5 asked an agent to regroup interview findings by theme. The findings and proposed categories were identifiable content. P5 used the proposed grouping to decide what to revise and criticized the categories as too loose. That judgment directed a further round of consolidation into three themes, with unresolved comments preserved. This is evidence of a retained judgment changing the next action within one episode. It is weaker evidence of criticism of a stated explanation: the paper gives no disputed assignment or counterexample that tested a theme. An editable group need not state a claim.

The workspace persisted locally, and P1 reused notes across agents. That does not show that P5's criticism carried into another project or improved later analysis. Participants could change groupings within the canvas; the researchers, not that regrouping process, changed which external tools the agents could reach.

## Extractable Value

1. **Test what a successor can revise.** Search can recover the interviews and links can trace findings to them. The additional operation in P5's case was to replace an interview-by-interview arrangement with a thematic one while keeping objections visible. A wiki could make that interpretation available for the next investigator to challenge. Editable linked records could do the same, so the comparison turns on what each preserves through regrouping. [experiment]
2. **Trace what reaches the next request.** In MalleableSpace a user selects inputs, the system identifies nearby, linked or same-frame items for inspection, and the agent can search further. A narrow selection can omit a qualification; expanding by proximity can bring in unrelated material. Check which relations the agent actually consulted before crediting the workspace for a decision. [quick-win]
3. **Distinguish export from action.** P7 initially copied proposals to a coding agent. After integration, P7 reported that a repository-connected agent changed code based on discussions of issues organized by architectural layer. A handoff evaluation can distinguish making a plan available from using its dependencies to change a separate artifact. [quick-win]

## Limitations (our opinion)

The corpus counts reported capabilities, not successful uses. Its entry criteria exclude transcript-only systems and require a representation distinct from the final artifact, so it cannot establish that a separate workspace is necessary. The researchers studied participant-selected cases, interviews and group exchanges rather than all workspace activity. They changed agent access during deployment. Access to the repository alone could explain less manual copying; the study did not isolate the effect of spatial organization. Nor did it compare investigators inheriting one another's work through a wiki, search or linked records. A color or grouping meaningful to its author may tell a successor little.

## Recommended Next Action

Draft a handoff test for [Active work state is not retrospective memory or chat history](../theory/active-work-state-is-not-retrospective-memory-or-chat-history.md): give successor investigators the same searchable, linked findings with or without a shared editable synthesis, then check whether they preserve an unresolved objection when new evidence forces them to regroup the findings.
