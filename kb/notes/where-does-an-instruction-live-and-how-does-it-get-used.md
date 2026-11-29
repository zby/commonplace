---
description: "Worked cases for deciding where to put agent instructions and diagnosing why a rule did not reach or change a decision."
type: types/note.md
traits: [has-comparison]
---

# Where does an instruction live, and how does it get used?

When deciding where to put an instruction, try the cases below from both sides: where would you write the rule, and what would bring it to the agent’s attention before the decision? The release and invoice cases are thought experiments, not observations of agent behavior.

### One rule, two tasks

“The approver must not be the author.” An agent deciding whether to release sees the author’s signature. The rule changes what that signature counts for. Tomorrow an agent opens the same checklist to fix the spelling of “approval.” The rule is just as specific, and the file is just as relevant, but supplying the rule does nothing for the edit. [The original example](../theory/whether-to-supply-a-reference-up-front-depends-on-the-task.md) makes task, not filename, the useful signal. Putting the policy in every session buys availability for the release decision at a repeated cost to unrelated work.

### An instruction that can only be found after it is needed

Suppose a release skill starts with “Run this review before publishing.” Someone asks the agent to publish a patch. It can call the publish tool directly. Moving that sentence to the top of the skill changes nothing if the agent never opens the skill. The [four places in the loading catalogue](../theory/instruction-specificity-should-match-loading-frequency.md) suggest different things to write:

| Place | Example text | What it does in this case |
|---|---|---|
| Project instructions | “Before publishing, run release review.” | Puts the trigger where it can be seen before the agent chooses a tool. |
| Skill description | “Check whether a build is cleared to ship.” | Helps an agent looking for a ship decision choose the right skill. |
| Skill body | “Compare the author with the approver.” | Tells the reviewer what to do once the skill is open. |
| Approval policy | “Emergency releases require sign-off by the duty manager.” | Gives the review step a maintained source for the exceptional case. |

These need not be four stages. An agent asked who can approve an emergency release can open the policy directly. Nor do all four places need copies of the exception: if the duty manager is replaced by the incident commander, which files should have to change?

### Same release, different way to publish

Now suppose the publish tool itself shows the author and approver before asking for confirmation. The trigger in project instructions is no longer the only way for the rule to arrive in time. If instead the tool *refuses* self-approval, the release can be protected even when the agent never learns the rule. Those are different outcomes. Add a second publishing route that bypasses the tool: which protection still holds? This case is easier to reason about by tracing backward from publication than by starting with a list of files.

### The rule arrived. Why did the release still fail?

A reviewer opens the policy, notices the author signed the build, requests independent approval, and receives “permission denied.” Moving the policy into the system prompt would not grant permission. The [debugging example](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) asks whether denial was expected before blaming the checklist. Contrast that with a reviewer who never opened the policy, or who read it and accepted the author’s signature anyway. A failed release alone does not distinguish those cases; a recorded file read distinguishes only the first.

### The preference is rare; the cost of missing it is not

A client requires a purchase-order number on invoices. Putting the preference in project instructions would expose it during every status-email draft. Leaving it in a client note works only if the invoice writer knows to look there. An invoice template with a required purchase-order field offers a third route, but only for invoices made from that template. Try a one-off invoice drafted in chat. Here the questions are not just “how often?” and “how specific?” but “which routes do people actually take?” and “what happens on the route we missed?”

### A path is configured, but has the instruction been read?

In a [Commonplace installation](../reference/architecture.md#where-the-library-is-read), init writes a skill stub pointing to the canonical skill. Resolving that path, listing the skill description, opening the canonical body, and acting on a step are distinguishable events. A correct path makes the body reachable; it does not put the body in every session. The [survey of context mechanisms](../theory/always-loaded-context-mechanisms-in-agent-harnesses.md) is useful here as a catalogue of possible routes, not evidence that every configured value reaches the model.

## Scope

These cases distinguish possible failures; they do not measure which placement works best. To investigate a real miss, compare what the agent could have opened with what it actually saw before choosing its next action.
