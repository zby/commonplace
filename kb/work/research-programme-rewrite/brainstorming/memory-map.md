# What should an author record now to make a later correction cheaper?

We replaced Commonplace’s lead article. Another article linked to it once and referred to it twice more without a link. **One link was enough to find the article. Was it enough to tell us what to change?**

This is a second case for [how agents pass discoveries on](./passing-on-questions.md). The first concerned when to ask a reviewer whether a claim was needed. Here the author knew what a passage owed to an earlier article. By the time the earlier article was replaced, an editor had to recover that knowledge. Would it have paid to record more of it?

## Three different uses of the same source

Compare the [bootstrap article before replacement](https://github.com/zby/commonplace/blob/33257abac00ca0fcec2e9d7fe180d13b00492633/kb/articles/bootstrapping-autonomous-selection-based-learning.md) with the [edits](https://github.com/zby/commonplace/commit/ed825bf67b6b81cf405538229c7fc099e23f2800).

| Earlier passage | What the editor needed to check | Result |
|---|---|---|
| Line 46 linked to the lead for the question about progress at fixed weights. | Does the new lead still ask that question? | Yes. Point the link at the new lead. |
| Line 70 credited the lead with a distinction between receiving a bug report and letting a person choose the repair. | Does the new lead still state that distinction? Does the bootstrap argument need it? | Keep the distinction but remove the attribution. |
| Line 184 introduced a filing example as a case from the lead. | Will a reader find the example there? Can the example stand alone? | Keep the example without sending readers elsewhere for it. |

A search for the old filename at `33257abac` found six lines in five files under `kb/articles/`, including the catalogue and a brief. A case-insensitive search for “lead article” found eleven lines in seven files. It found both unlinked references, but also passages where “lead article” meant [a different article](../../../articles/what-does-a-learning-system-gain-by-retaining-a-theory.md). These are matches, not counts of errors. Neither search could decide what to keep.

The strong alternative to recording every use is **find the document once and read it**. In this example that would put all three passages in view. The extra links would have to save enough reading or prevent enough mistakes to justify writing and maintaining them. The edits tell us what changed, not which search was cheapest. We chose the search terms knowing the result.

## What the memory comparisons add

The [comparison of correction mechanisms](../../../agentic-systems/comparisons/memory/correction-propagation.md#repairing-standing-prose) suggests a choice we missed when we asked only how to find the dependent passage: **what should remain available while we work out the correction?**

- In the inspected OpenKB path, removing one source from a page with several sources can leave the page’s prose intact. A reader could still see a claim attributed to the removed source.
- In Hindsight’s inspected PostgreSQL path, withdrawing one source removes a mixed-source observation and makes the remaining sources eligible for consolidation again. This can take supported material out of circulation too. It is not a guarantee that every later copy is repaired.

These are different kinds of records. The comparison documents how the software handles them, not which treatment improves later work. Had we withdrawn the whole bootstrap article, readers would have lost a useful distinction and example. Had we merely redirected the link, the attributions would have misled them. For an instruction that authorizes an irreversible action, even a short period of relying on obsolete advice might cost more than suspending it for review.

The [memory landscape](../../../agentic-systems/comparisons/memory/agent-memory-landscape.md#read-back-unsolicited-supply-need-not-infer-relevance) also changes **who might need the information**. A-MEM supplies selected neighboring notes to a model maintaining memory when a note arrives. A Hindsight hook uses a user’s prompt to retrieve material for the current interaction. Neither finding shows that the recipient follows the advice. In our case, showing the editor the old and new passages once could spare every later reader a warning about the change.

## Where would we spend the work?

| Choice | What has to happen first? | What recurs? | What could defeat it? |
|---|---|---|---|
| Read each referring document when the source changes. | Keep one usable reference per document. | Editors read the whole document for each relevant change. | Long documents, many unrelated changes or an unlinked copy. |
| Record what each passage uses. | Authors identify the borrowed claim, example or instruction when writing. | Keep those references accurate through edits and check affected passages. | Most sources never change, or the next edit creates a new dependency nobody records. |
| Search for likely uses when a correction arrives. | Retain searchable text and enough history to recognize the old advice. | Editors investigate matches, including unrelated ones. | A paraphrase hides the connection or a familiar phrase refers to something else. |

These choices can be combined. Take the second one. An author writes “this example comes from the lead.” A reader interprets the prose. If a program uses a source identifier to queue the passage for review when that source changes, the identifier now has a [formal-symbolic use](../../../theory/definitions/representational-form.md#applying-the-labels). The program still cannot decide from that identifier whether the example stands alone. [Changing how parts work together](../../../theory/treat-continual-learning-as-representational-form-coevolution.md) can save the editor a search while giving authors a new maintenance duty.

Compare [total costs](../../decomposition-and-search/techniques-for-finding-a-better-system.md#the-statement) over the same sequence of work. Include authors’ time on documents that never need repair, editors’ time on false alarms, readers’ time working around mistakes and the cost of checking the repairs. A cheaper edit is a loss if it leaves more consequential errors for readers.

## What would we look for next?

Use the [four requirements for using memory](../../../theory/agent-memory-needs-discoverable-composable-trusted-knowledge-under.md#four-tests-for-remembered-knowledge) to investigate a missed correction before prescribing another link:

1. **Discoverable:** did the editor find the document and recognize the second use?
2. **Loadable:** could the editor read the old claim, its replacement and the affected passage together [without displacing other necessary evidence](../../../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md)?
3. **Composable:** could the editor tell which claim the example illustrates? A short excerpt may omit the premise that makes the example useful.
4. **Trusted:** did the editor know which version now governs the task and whether a different rule was a deliberate exception?

An editor might receive the entire document and still overlook a use. [Fitting into the window doesn’t guarantee reliable use](../../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md). Compare a full read with selected passages that the editor can expand. Check both missed uses and mistaken changes to passages that should have stood.

**The next question is whether agents can learn when the cheap option is enough.** Suppose a team concludes from this case that one link per short article usually suffices. Later it finds that instructions are copied into checklists read without the surrounding article. Would it notice that the copies need a different treatment? Would it change what authors record for independently used instructions while leaving ordinary examples alone?

Keep the team’s proposed rule before the next change arrives. Compare it with always reading referring documents and always recording individual uses. Look for an occasion where the team correctly declines to add a reminder or a link, as well as an occasion where a missing one costs real work. If we hand the team the distinction between examples and independently used instructions, we can test the rule, not who would discover it.
