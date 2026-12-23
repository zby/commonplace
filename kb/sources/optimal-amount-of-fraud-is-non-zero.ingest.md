---
description: "McKenzie argues merchants should accept some payments fraud because stricter screening also turns away good customers; the right level depends on margins and screening cost"
source: https://www.bitsaboutmoney.com/archive/optimal-amount-of-fraud/
captured: "2026-12-23"
capture: trafilatura
capture_scope: full-source
genre: conceptual-essay
snapshot_sha256: d0c0be65cc1e52a1000d878a5ce07cce0e60ce2f1ba53d39314c064a84135ed8
ingested: "2026-12-23"
occasion: "When is it right to accept some failures instead of aiming for none, and does the argument carry over to choosing which uncertain research ideas to develop?"
type: types/ingest-report.md
tags: [goal-prioritization]
domains: [payments-fraud, risk-tolerance, marginal-cost, screening-friction]
---

# Ingest: The optimal amount of fraud is non-zero

## Classification

An argued position supported by an economic mechanism and industry examples. It reports no study, model or worked calculation.
Author: Patrick McKenzie writes the payments and finance newsletter Bits about Money, where this essay appeared in September 2022. From background knowledge, he previously worked at Stripe. His signal is industry familiarity. The essay does not present data from a merchant he observed.

## Summary

McKenzie argues that a business should not aim for zero payments fraud. The measures that stop fraudsters also burden legitimate customers: extra checkout fields, mandatory accounts, phone confirmation and manual review all cost sales. Fraud could be eliminated by never trusting anyone, but that would also eliminate the commerce. A sensible fraud policy therefore weighs the fraud prevented by a further restriction against the legitimate business it loses, and treats remaining fraud as an expense like rent or advertising. The right level differs between businesses. A software or streaming company with margins above 90% can tolerate much more fraud than a seller of low-margin, easily resold hardware, which has to screen more orders. Businesses can also direct checks at riskier cases, such as first-time customers and high-risk orders, instead of tightening everything. McKenzie extends the argument to benefits fraud, tax cheating and identity theft. He notes that such trade-offs are hard to defend openly, and that regulation may be needed where an actor can take risks at other people's expense.

## Quotes

> They want to choose policies which balance the tradeoff of lowering fraud against the ease for legitimate users to transact.
> --- `kb/sources/.snapshots/optimal-amount-of-fraud-is-non-zero.md` @ `sha256:d0c0be65cc1e52a1000d878a5ce07cce0e60ce2f1ba53d39314c064a84135ed8` — on fraud policy

> You could zero fraud by never trusting anyone in any circumstance.
> --- `kb/sources/.snapshots/optimal-amount-of-fraud-is-non-zero.md` @ `sha256:d0c0be65cc1e52a1000d878a5ce07cce0e60ce2f1ba53d39314c064a84135ed8` — on trust

## Connections Found

The source supplies a framing for the question behind this ingest: a zero-failure target can be wrong when avoiding failures also prevents successes. It says nothing about research, knowledge bases or agents, so every application below is our inference by analogy.

For choosing ideas, it **compares with** [A complete record of our choices can hide good ideas we rejected](../theory/a-complete-record-of-our-choices-can-hide-good-ideas-we-rejected.md) on when an option likely to fail is still worth accepting. The note says a trial is worth it when expected benefit exceeds cost. The essay shows how that condition moves with the payoff: a larger gain from success justifies tolerating more failures. The note adds a reason the essay lacks, that a failed trial can teach us about how we choose. It also **compares with** [The Selective Labels Problem](./selective-labels-problem-unobservables.ingest.md) on setting an acceptance threshold. McKenzie asks for a balance between accepted fraud and lost legitimate business. That paper explains why a record of decisions may not show the second quantity.

For KB checks, it **compares with** [Checking retained results trades cost against reliance risk](../theory/checking-retained-results-trades-cost-against-reliance-risk.md) on how much checking is worthwhile. The note weighs the cost of a check against the risk of relying on a bad result. The essay adds the loss from turning away good cases. [ADR 005](../reference/adr/005-quality-check-placement.md) (**see also**) already allows fewer false positives in checks that block note creation, which is a local instance of that concern.

[Maintenance capacity must match harmful-artifact inflow](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md) **compares with** the essay on tolerating some defects, and supplies a counterpoint. A merchant's fraud loss is mostly absorbed once. A harmful retained artifact can be reused and cause further errors, so the tolerance does not transfer directly from one to the other.

## Extractable Value

1. **When accepting some failures is right** -- the argument needs three conditions: the same policy affects good and bad cases, further tightening costs more than it saves before failures reach zero, and the losses can be absorbed. If a cheap check separates the cases perfectly, or one failure could be ruinous, zero can still be the right target. We state these conditions more explicitly than the essay does. This has high reach because it depends on the structure of the choice, not on payments. [quick-win]
2. **A break-even rule for uncertain ideas (our derivation)** -- suppose developing an idea costs `C` whether or not it works, and success is worth `V`. Developing it pays, on average, when its chance of success exceeds `C/V`. An idea worth twenty times its cost needs better than a 5% chance, so most such ideas could fail and the policy could still be right. The margin argument has the same form: if a fraudulent order loses only the cost of the goods, accepting an order pays while the chance of fraud is below the profit margin. The inputs are usually unknown for research ideas, but the rule shows which estimate a disagreement turns on. [quick-win]
3. **What does not carry over to research ideas** -- a merchant sees many similar orders, knows its margins and learns of much of its fraud through chargebacks. Research ideas are few and dissimilar, and both `V` and the chance of success are guesses. Development effort is also limited, so clearing the break-even rule is not enough: an idea must also beat the best alternative use of that effort. In the other direction, a failed idea can teach something, which adds to its value. [just-a-reference]
4. **Tolerating failed attempts is not tolerating wrong conclusions** -- a failed exploration can end with the effort spent, while a wrong idea accepted into a KB can mislead later work. The argument supports a loose threshold for trying ideas more directly than a loose threshold for adopting them. This distinction is ours. [just-a-reference]
5. **Spend checking where risk is higher** -- customer history and extra confirmation for risky orders reduce fraud without burdening everyone. For ideas, the analogue is a small, cheap first test before full development, which lowers the cost of being wrong. A comparison of staged and all-or-nothing development on the same ideas could test whether this helps. [experiment]
6. **Ask who bears the accepted failures** -- the cost-benefit argument is weaker when the party choosing the tolerance does not pay for the losses. For a KB, an author who gains from a permissive gate may leave readers or maintainers with the cost. [just-a-reference]

## Limitations (our opinion)

- **The conclusion is weaker than it sounds.** "Greater than zero" does not say how much fraud is right, or whether a given business now accepts too much or too little. Without estimates of the marginal costs, the slogan can excuse almost any level.
- **The central trade-off is asserted, not measured.** The essay says that removing checkout fields nearly always raises conversion and that high-margin firms tolerate more fraud, but gives no data, citation or worked case for either. Its $10 to $20 billion annual loss figure is also unsourced, and it does not show that this loss is near an optimum.
- **The wording can mislead about where the benefit comes from.** The return comes from the legitimate orders a looser policy admits, not from the fraud. If the two could be separated at no cost, the case for accepting fraud would disappear.
- **The generalization is brief.** Benefits fraud, tax cheating and identity theft get a paragraph. They differ from merchant fraud in who bears the loss, whether tolerance encourages more offending, and whether fairness matters apart from cost. The essay acknowledges ethical considerations but does not work through them.
- **Observed practice does not establish an optimum.** That firms accept fraud fits McKenzie's account, but it also fits firms being unable to prevent it or failing to measure it. The examples do not separate these explanations.
- **One legal detail looks wrong.** The essay cites Regulation E for the $50 limit on US credit card liability. From background knowledge, that limit comes from the Truth in Lending Act and Regulation Z, while Regulation E covers electronic fund transfers such as debit card payments. The main argument does not depend on this, but the essay should not be cited for the rule.

## Recommended Next Action

Update the section "When to try ideas we would otherwise turn down" in [A complete record of our choices can hide good ideas we rejected](../theory/a-complete-record-of-our-choices-can-hide-good-ideas-we-rejected.md): add the break-even rule, that an idea can be worth developing while more likely to fail than succeed if its chance of success exceeds its cost divided by its value, with the limit that it must also beat the best alternative use of the effort. Present the rule as our own derivation and cite this ingest only for the comparison with accepted fraud.
