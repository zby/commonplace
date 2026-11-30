# Reviewing whether an ADR is well-justified

An ADR is well-justified when a later reviewer can understand why this implemented choice followed from the problem, what could have been chosen instead, and where the choice applies. It records a decision, not a proposal. Progress means a clearer, more auditable warrant that a future operator can use to retain, revise, or reverse the choice deliberately—not more detail for its own sake.

Check whether the sections support one another:

- **Context:** Does it state the pressure or problem that forces a choice? Keep recurring forces and decision-relevant evidence here; a before-and-after account is change history, not justification.
- **Decision:** Is the actual choice stated plainly enough to tell what would need to change to reverse it? Does it resolve the problem in Context?
- **Considered alternatives:** For decisions dated 2026-07-25 or later, is this section present? Does it say which options were weighed and why each lost, including deciding forces and free choices resolved or left open? A compressed paragraph per option is enough. “None developed” is admissible and reveals that alternatives were not worked through.
- **Consequences:** Does it say what becomes easier, harder, riskier, or impossible? Is the scope limit explicit and separable from the decision? For decisions dated 2026-07-24 or later, can a reader identify who consumes the decision, through which channel, and with what force (the operativity path)?
- **Evidence and history:** Are measurements retained as a compressed warrant—numbers plus why they mattered—and are claims bounded by what the evidence supports? A revised or superseding ADR should account for decision-relevant evidence in its implementation history. Migration steps and file inventories belong in commits, not the ADR.

Ask: if the decision were challenged or encountered in a changed context, could someone recover its reasons, limits, and live effects without mistaking implementation detail for a reason? Flag missing warrants, unsupported certainty, alternatives without reasons, and consequences with no named consumer. Agreement with the choice, polish, or exhaustive debate does not prove its justification is complete.

Sources: `kb/reference/types/adr.md`; ADR 074; ADR 056.
