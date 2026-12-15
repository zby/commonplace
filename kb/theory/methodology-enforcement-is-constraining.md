---
description: "Compares enforcement along activation and response, and distinguishes more reliable compliance from a change in what the methodology permits."
type: types/note.md
traits: [has-comparison, title-as-claim]
tags: [learning-theory, constraining, method-guided-action, llm-reliability]
---

# Methodology enforcement can constrain activation or response

Methodology enforcement is [constraining](./definitions/constraining.md) when it narrows or ranks permitted choices, or settles a disputed boundary. An **activation rule** says when a requirement applies. A **response rule** says what satisfies it and what follows if it is not satisfied. An enforcement design can change what either rule permits without changing the other. It can also make compliance more reliable without changing either rule.

Enforcement strength is a partial order over activation and response, not an inherent instruction → skill → hook → script ladder. Those names describe different packages and runtime surfaces. A design can enforce activation more reliably while imposing a weaker response to the same violations. A skill can preserve the same natural-language procedure as an instruction while adding more reliable discovery or explicit invocation. A hook can attach a fixed trigger to an interpreted warning or to a symbolic rejection. A deterministic command can assign exact consequences yet remain optional because nothing requires it to run.

| Surface | Activation | Response | Remaining latitude |
|---|---|---|---|
| Routed instruction | A model or human decides that the rule applies | A model or human interprets the guidance | The consumer interprets both rules; either can already settle what is permitted |
| Explicitly invoked skill | Invocation is fixed for that run | The skill body is usually interpreted natural language | Invocation is settled, but compliant execution may still vary |
| Event hook with a warning | A runtime assigns the triggering event | A model or human interprets the warning and chooses a repair | Detection is fixed; response and recovery remain open |
| Event hook with a rejection | A runtime assigns the triggering event | The attempted operation is rejected | Detection and blocking are fixed; repair remains open |
| Optional validator or command | A caller decides whether it runs | A formal consumer assigns consequences to the encoded rule | The checked predicate is fixed, but coverage depends on invocation |
| Required validator or command | A runtime requires it at the relevant boundary | A formal consumer assigns consequences to the encoded rule | Both activation and the encoded acceptance condition are fixed |

The table classifies configured combinations, not artifact types in isolation. A mixed artifact must be split by operative part, [since representational form follows how the consumer uses each part](./definitions/representational-form.md). Skill routing metadata may be symbolic while its procedure remains natural-language. A hook is a scheduling attachment; its handler determines whether the response is interpreted or symbolic. A script supplies symbolic response semantics, but its caller determines activation.

## Stronger enforcement can leave permission unchanged

Compare the rules before and after the change on the same path. A required gate constrains activation if reviewers could previously skip the check. If the check was already mandatory, a trigger can improve coverage without narrowing activation. A validator can likewise reject a Markdown wrapper already forbidden by a JSON-only rule. That is [codification](./definitions/codification.md), a rewrite for mechanical application, not further constraining of the response. More precise prose can constrain the response without codifying it. An always-running warning hook has stronger activation than a manually run validator, but a weaker response if the validator blocks what the hook only flags.

This separation explains what the familiar maturation trajectory gets right. A practice can begin as interpreted guidance while its useful meaning is unsettled. Repeatedly missed checks give reason to improve activation. Stable response patterns give candidates for an explicit rule, but the applicable requirement must warrant adopting it. A required symbolic check can then improve enforcement on both axes, with or without changing permission. This is one path through the two-axis space, not a ranking built into the words *instruction*, *skill*, *hook*, and *script*.

A required validator applies its encoded predicate wherever the runtime routes the operation through it. That does not show that every relevant operation reaches it or that the predicate captures the requirement. Codifying a proxy can enforce the wrong rule consistently. Judgment-heavy practices may therefore remain natural-language even when their activation is made reliable, [because the boundary of automation is the boundary of verification](./the-boundary-of-automation-is-the-boundary-of-verification.md).

## Scope

- The claim concerns activation and the immediate response to a requirement. Recovery after detection or rejection is a separate design dimension.
- The table describes idealized configurations. A particular harness may combine routing, triggering, and response semantics differently.
- Stronger enforcement is not automatically better. A narrower rule can exclude useful options, and enforcing an unchanged rule still depends on the accuracy and coverage of the check.

---

Relevant Notes:

- [Constraining](./definitions/constraining.md) — defined-in: distinguishes changing what either rule permits from enforcing it more reliably
- [Representational form](./definitions/representational-form.md) — defined-in: separates natural-language and symbolic operative parts inside mixed enforcement artifacts
- [Prompting changes failure diagnosis with the semantic reference](./prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — mechanism: explains why interpreted response rules retain several valid executions even when activation is fixed
- [Skills are instructions plus routing and execution policy](./skills-are-instructions-plus-routing-and-execution-policy.md) — grounds: shows why skill packaging can strengthen activation without changing the procedure's representational form
- [Progressive constraining commits only after patterns stabilize](./progressive-constraining-commits-only-after-patterns-stabilize.md) — grounds: separates evidence that a response pattern recurs from evidence that the rule fits the requirement
- [Moving the interpretation–enforcement boundary requires cross-form coverage](./moving-the-interpretation-enforcement-boundary-requires-coverage.md) — extends: develops the governance requirements for transferring responsibility between interpreted and symbolic responses
- [Enforcement without structured recovery is incomplete](./enforcement-without-structured-recovery-is-incomplete.md) — extends: adds the post-response dimension deliberately excluded from this two-axis account
