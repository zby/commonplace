---
description: "When deciding whether to serve another team, distinguish work a tool speeds up from work nobody would do without the new promise."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [evaluation, goal-prioritization, kb-maintenance, curation]
---

# Savings over manual upkeep can grow as the case for expansion weakens

A service promise can create a recurring task. Suppose a tool cuts the time each task takes but still leaves some work for staff. Each extra task then adds to both the savings over manual upkeep and the work of providing the service. When the added work costs more than the added benefit is worth, the case for extending the service weakens.

**To judge the tool, compare two ways to keep the same promise. To judge the extension, compare serving the next team with stopping at the current scope.** Declining the extension may eliminate the task altogether.

## Which team should get a local search index?

Suppose two teams want local copies of their search indexes so they can search during outages. For each team we serve, we promise to update its copy after every change to its main index. Including checks, each update takes us ten minutes by hand or two with our tool.

Each team would save 50 minutes of staff time a month during outages. The second team's index changes four times as often. These are invented figures. Count all staff minutes equally and assume nothing else changes.

| Team | Monthly updates | Upkeep by hand | Upkeep with tool | Tool saves over manual upkeep | Net time saved with automated copy versus no copy |
|---|---:|---:|---:|---:|---:|
| First | 10 | 100 min | 20 min | 80 min | 30 min |
| Second | 40 | 400 min | 80 min | 320 min | −30 min |

Each extra update adds eight minutes to the tool's savings over manual upkeep and two minutes to the work we still have to do. For the second team the tool would save four times as much, yet we'd spend 80 minutes to save 50. We'd turn down that extension even though the service meets a real need.

Would the tool actually free up 320 minutes? Only if we'd otherwise do all 40 updates by hand. Given the choice, we'd serve neither team by hand and only the first with the tool. Compared with offering no copies, we gain 30 minutes a month.

## Which work would disappear?

A discovery can make an experiment worthwhile even if we retire the tool we tested. If we can keep the discovery either way, the research case for extending the experiment depends on what else we expect to find.

The Commonplace knowledge base illustrates this distinction. Its validator once checked [two kinds of coverage promise](../reference/adr/superseded/026-tag-readme-type-with-completeness-and-coverage-marks.md) on topic pages. The [early record](./evidence/tag-readme-trace-observed-causal-connection.md) shows what each check prompted:

- **Direct links.** Maintainers added entries to a page that promised to link every document with its tag. Dropping the promise makes those links optional. Editors may still want them.
- **Coverage through child tags.** Checking that every member also carried a listed child tag exposed a flaw in the search instructions. The search pattern missed a note whose tags were written as a YAML block list. The warning added to the instructions could help anyone using that pattern, even without the coverage rule.

[ADR 090](../reference/adr/superseded/090-one-completeness-mark-reaches-members-in-one-hop.md) combined the two rules and let readers skip the search for the page's own tag. They might still need to look up members of linked tags. In the operator's experience, agents checked membership anyway. [ADR 140](../reference/adr/140-tag-heads-are-selective.md) retired the promise and kept selective pages and a separate membership lookup. The records show work the rule required, but give no count of searches saved or evidence of the numerical reversal above.

## Scope

The table counts only the new team's outage savings and the maintainers' time. If the second copy saved its users more than 80 minutes a month, it too would pay for itself. Joining can also benefit existing teams. For example, adopting the same format may let teams exchange records without translation. Include that [coordination value](./definitions/coordination-value.md) and any extra work the new arrangement imposes on others.

When we decline to serve another team, existing users keep their service. Withdrawing a promise can disrupt work that [now depends on it](./even-complete-records-may-not-show-that-we-were-too-cautious.md#how-a-guard-can-make-itself-necessary). The withdrawal decision must account for the cost of moving users to an alternative and respect commitments still in force.
