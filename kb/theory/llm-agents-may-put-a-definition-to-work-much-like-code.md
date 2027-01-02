---
description: "A definition that states what decides a case may let an agent audit and redesign unfamiliar systems without a separate implementation for each task. Test what it can do beyond reproducing labels."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, constraining, method-guided-action, evaluation]
connected: "2026-12-16"
---

# LLM agents may put a definition to work much like code

Develop a definition once and an existing LLM agent may be able to do work repeatedly that would otherwise require a person or a new program. The conjecture is about **how much work can proceed autonomously**. One distinction might guide an audit, a redesign and a criticism of an analogy, without anyone writing a separate algorithm for each.

What matters is *what we make precise*. A list of verdicts can be exact but say nothing about a new case. A general rule such as “a score decides” covers new cases but may miss the point of the distinction. The useful definition identifies the condition that matters for the work. An agent that can recognize that condition in an unfamiliar account can reason about what would change the verdict.

The author saves implementation work only because the agent does intellectual work at each use. It interprets the criterion, finds relevant facts and works out consequences. [Codification](./definitions/codification.md) would instead rewrite a decision as a rule a mechanism applies directly.

## One distinction changes both an audit and a design

[Check 19](./definitions/generate-and-test-learning-checks.md#stipulated-cases) supplies the example and its verdict, including what would reverse it. Consider how to implement that reversal. A code review bot automatically writes a new rule straight into its handbook on the fifth report of the same kind of missed bug. It uses the handbook in later reviews. Does the threshold mean the bot selects which rules to keep?

A [selection-based account](./definitions/generate-and-test-learning.md) can ask what favors keeping the new rule. To establish a proposal-selection loop, a proposed change to what the system retains must face an evaluation of whether it makes later work better. That evaluation must be able to reject the change. Here the reports trigger a direct update. They establish that the bot missed a recurring bug, but say nothing about whether the new rule would flag correct code.

- **Auditing a claim of selection**, an agent can ask what happens if the fifth report arrives and the drafted rule flags every file. If the rule goes straight into the handbook, raising the threshold to fifty would still leave the claim false. If the account ends at drafting, the agent needs evidence about admission before deciding.
- **Redesigning admission**, the agent can propose replaying the rule on known bugs and correct files, discarding it if it catches no missed bug or flags any correct file. The report count can still trigger drafting. Now even a fully automatic test can reject the proposed addition. Whether the test cases represent future reviews is a separate question.

Suppose a maintainer offers to count only reports that two reviewers independently confirm. That improves the evidence for the bug. It still cannot stop a bad rule drafted in response to a real bug. The definition explains why to put a check *after drafting*. It does not supply the replay test, which a competent engineer might propose without it.

## Recognition gives the author a partial test

A promising opportunity for [constraining](./definitions/constraining.md) arises when people readily distinguish examples but struggle to say how. Their judgments point to a boundary that the current wording leaves open. They also supply a partial test of proposed wording: look for a case where following it would lose the benefit of drawing the distinction.

For example, “a score decides” admits both the report count and the replay test. “A person exercises judgment” excludes both. Neither preserves the ability to tell whether a bad rule can be stopped on its merits. A definition that simply lists which bots belong on each side could reproduce every familiar label and still give a designer no reason to prefer replay over a higher count.

The initial judgments can be wrong too. Someone who intuitively excludes all automatic decisions may reconsider once they see the replay test reject the very rule they wanted stopped. Sometimes the definition itself needs revision. In [check 12](./definitions/generate-and-test-learning-checks.md#case-12-keeping-a-current-decision), requiring permanence had excluded a schedule used throughout a session and then forgotten. Asking how long the system keeps the change gave two answers: the schedule qualifies within the session but not across sessions. That was a change in what the definition counted, not a mistake applying a fixed rule.

## An agent can also challenge the author's use of the definition

The contrasting cases give an agent a way to test an author's formulation. Can it invent a case that the author has classified two different ways?

In a two-model review, a reviewer found just such a conflict. A draft excluded changes in relative abundance when all variants persist, yet included natural selection without qualification. What if one variant leaves more descendants but neither disappears? The [revised comparison](./generate-and-test-learning-turns-on-rejection-not-covariance.md#natural-selection-plausibly-satisfies-the-definition-for-one-class-of-changes) limits the proposed analogy to establishment and loss of variants. The objection changed the scope of an argument. Whether supplying the definition made the objection more likely is a different question.

## What work did the definition make possible?

Ask fresh instances of the same agent to audit and improve unfamiliar systems. State the goal without using the term being tested. Give one group the definition, another familiar labeled examples alone and a third neither. Hold tools, evidence and budget fixed. Include systems that already meet the requirement through an automatic check, as well as failures and cases with missing evidence. Count needless repairs as errors alongside missed defects.

If only one comparison can be run, compare the definition with labeled examples alone. An agent that does as well from examples shows that the criterion added nothing those cases did not already carry.

Does the definition help the agent invent a discriminating case, identify missing evidence or repair a defect without further prompting? To distinguish the criterion from a hint about where to look, give another group the same topic cue without the criterion. Across tasks, compare the human work saved with the effort of developing and maintaining the definition.

Where an implemented check exists, compare the two on their shared task, including cases where an assumption changes. Success on that comparison would not establish transfer to open-ended redesign. Conversely, success at redesign would not establish the reliability of a mechanical check.

## Scope

Supplying a definition in a test bypasses the problem of finding it when needed. Even when every run receives it, interpretations can diverge. If a later step depends on a stable verdict, that is a reason to consider codifying the settled part.

The agent must [already have the means to apply the definition](./a-fixed-model-house-must-retain-missing-procedures-for-theory-use.md). And the definition leaves some decisions open. An agent draft linked the definition of selection-based learning but assigned the model work a script could do. The loop allows automatic rejection; it does not allocate the work. [Replaying the drafting task](../reference/adr/143-split-authoring-into-write-edit-and-revise-with-connect-marks.md) tested the effect of supplying architecture notes, not the definition.

A program can enforce an agreed replay threshold on every run. If the bot starts reviewing a new language, the old examples may no longer represent the code it sees. An agent reconsidering the test can notice that change where a threshold check alone cannot. It can also miss it. Code can check language coverage too, once someone thinks to require it. The trade is which assumptions still get examined when the decision becomes routine.

---

Relevant Notes:

- [Rules can support questions we have not yet thought to ask](./rules-can-support-questions-we-have-not-yet-thought-to-ask.md) — extends: how to compare rules by the inferences they support before the particular questions are known.
- [Codify-versus-LLM decision heuristics](./codify-versus-llm-decision-heuristics.md) — extends: supplies the considerations for deciding when the settled part of a definition should become code, which the Scope section leaves open.
- [LLM-executed methodologies are metacircular interpreters, not compilers](./llm-executed-methodologies-are-metacircular-interpreters.md) — extends: the general account of agents re-interpreting natural-language rules at each use, of which applying a definition is one case.
- [A compact cue can activate a methodology already in model weights](./a-compact-cue-can-activate-a-methodology-already-in-model-weights.md) — contrasts: explains why the group given only a topic cue may succeed without the criterion, which is the alternative the proposed test must separate.
- [A check can pass without testing what the user needs](./exact-implementation-does-not-validate-a-requirement.md) — contrasts: separates a faulty check from a requirement that no longer tests what is needed, the case in the last Scope paragraph.
