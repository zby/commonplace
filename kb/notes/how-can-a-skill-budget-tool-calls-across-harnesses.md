---
type: types/note.md
description: "Use this comparison when a research skill must work across harnesses but only some can stop a worker before it makes another tool call."
traits: [has-comparison]
---

# How can a skill budget tool calls across harnesses?

A research skill can give every worker the same instruction: “Make at most ten research calls. Then return the findings you checked and the gaps that remain.” What the skill can promise its caller depends on the harness that runs the worker.

| Budget | What the caller can rely on |
|---|---|
| **Requested** | The worker receives the limit and must keep its own count. The instruction alone does not show whether it complied. |
| **Observed** | The harness can attribute research calls to the worker and count them. A record made after dispatch can reveal an overrun but cannot prevent it. |
| **Enforced** | The harness checks the worker’s remaining allowance before dispatch and refuses any research call beyond the limit. |

One design option is to keep the budget and the return instruction in the skill, and let each harness adapter report which promise it can keep. To enforce the example budget, the adapter must refuse the eleventh **research call**, not terminate the worker after the tenth. The worker still needs to deliver its findings, even if delivery itself uses a tool.

## Scope

A call count bounds the named operations, not research effort. If one harness searches and opens a page in one call while another needs two calls, both can enforce ten calls without buying the same amount of research. Define which operations count before comparing budgets across harnesses.
