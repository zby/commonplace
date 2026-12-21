---
description: "Did a wiki review tool improve on a simple reminder, help repair damage the team caused, or hide faults by reassuring reviewers? How to tell from later work."
type: types/note.md
traits: [has-comparison]
tags: [evaluation, learning-theory, self-improving-systems, improvement-loop, continual-learning, observability]
---

# What would count as a better improver?

Suppose a team of agents improves the way it reviews a wiki. Then it improves the review procedure again. Did the team get better at improving it?

Look for something the first investigation left behind that made the second one more productive. Then ask **who thought to open the second investigation**. The answers can come apart.

## The edits that came back

Reviewers spend hours qualifying claims that authors later delete altogether. An agent suggests a change: before adding qualifications, ask whether the argument needs the claim. Another agent wonders what else reviewers spend time on that authors subsequently undo. It builds a tool that flags reversals of approved edits.

Soon the tool shows authors *restoring* claims. Reviewers have been deleting premises that other notes depend on. A successor revises the question: “Which arguments, here or elsewhere, would fail without this claim?”

An objection: the team broke its review procedure and then congratulated itself on fixing it.

The first investigation left two things behind: a new review question and a tool. Vary them separately.

- **Keep the question, remove the tool.** Do successors discover the dependency problem at all? If they do, how much work does it take to find and fix it?
- **Replace the tool with a reminder to inspect reversals.** If that works just as well, the team needed a prompt to look, but could have spared itself the programming.
- **Keep the original procedure, with neither change.** Did the team save enough work on unnecessary qualifications to justify the mistaken deletions, the repairs and the cost of building and maintaining the tool?

The tool could [make a later improvement cheaper](../theory/improvements-can-accumulate-without-compounding.md) relative to the broken procedure even if the team would have been better off leaving well alone.

Now suppose the report shows authors restoring qualifications cut under a long-standing rule that rewards brevity. The team didn’t create this fault. We still need to know whether the tool earns its upkeep or a reminder would do.

And who spotted the pattern? The report lists hundreds of reversals. If a human editor picks out the disputed cuts and asks agents why authors keep restoring qualifications, the agents can demonstrate a good diagnosis without ever having to decide which reversals deserve investigation.

## The edit that never came back

An agent answering a reader’s question struggles through three paragraphs of exceptions. The edit history shows that a reviewer shortened a definition by removing a qualification. The author kept the shorter wording and added the three paragraphs to explain when it applied.

The reversal report is silent. **How often do authors work around a bad edit instead of undoing it?**

Suppose the agent asks that question and leaves successors a way to compare shortened definitions with later additions to the notes that use them. They find the same exception explained in six places. Restoring one qualification lets them remove all six explanations without costing readers anything they need. The reviewers now check what a proposed simplification would oblige other authors to explain.

The reviewer saw a shorter definition that nobody reversed. The agent answering the reader’s question paid the cost of that brevity. What difference did the report make?

- The agent expected to see the troublesome edit in the report. Investigating its absence led the agent to look for workarounds.
- The agent would have asked the same question from the edit history alone. That shows initiative, but gives us no reason to think the tool made the team a better improver.
- The agent took the silence of the report as reassurance that the brevity rule worked. Without that reassurance it would have investigated. The tool made this kind of fault *harder* to notice.

## Scope

These are hypothetical histories. To [test whether noticing improved](../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md#paired-replay-cannot-test-changes-to-noticing), give teams comparable streams of ordinary work and equal time to investigate, before anyone points out a disputed edit. Give one team the tool, another the reminder and a third neither. Compare what each notices and what each corrects, counting false alarms, upkeep and human judgment.

Have editors [record problems independently](../theory/removing-the-operator-can-hide-missed-problems.md). Their records can expose faults the agents missed, but not those everyone overlooked.

One last catch: give agents this example and you have already suggested looking for workarounds. They might devise a brilliant investigation. You’ll need another case to see who thinks of the question.
