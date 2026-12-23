---
description: "Google SRE chapter: past some point more reliability costs more than it returns, so teams set an explicit non-zero failure target and let an error budget govern releases"
source: https://sre.google/sre-book/embracing-risk/
captured: "2026-12-23"
capture: trafilatura
capture_scope: full-source
genre: practitioner-report
snapshot_sha256: afe4676fa4c13e275a67b1f433cf695d2af960f725aa5d1dca8ba4e535e5cb01
ingested: "2026-12-23"
occasion: "Why would an organization deliberately accept some failures instead of aiming for none, what does it have to assume to set the acceptable level, and does that reasoning carry over to choosing which uncertain research ideas to try?"
type: types/ingest-report.md
tags: [goal-prioritization]
domains: [site-reliability-engineering, error-budget, availability-target, risk-tolerance]
---

# Ingest: Embracing Risk

## Classification

A book chapter by practitioners describing how their own organization sets and uses reliability targets. It explains a practice and gives illustrative arithmetic. It reports no study of the practice's effects.
Author: Marc Alvidrez wrote the chapter and Mark Roth wrote its section on error budgets, both for *Site Reliability Engineering*, Google's book about its own operations. The authors have direct access to the practice, and an interest in presenting it well.

## Summary

The chapter argues that 100% is almost never the right reliability target for a service. Each further improvement can cost far more than the last, in redundant equipment and in engineers who are not building features. Users also stop noticing the gain, because their own network and devices fail more often than the service does. Google therefore sets an explicit availability target for each service and tries to exceed it only slightly. Product owners and reliability engineers choose the target from user expectations, revenue, competitors, the kinds of failure involved and the cost of doing better. In a worked example, moving a service with $1M revenue from 99.9% to 99.99% availability is worth $900, so it pays only if it costs less than that. The gap between the target and perfect service becomes a quarterly "error budget". Releases continue while budget remains, and slow or stop when it is used up. The authors say this gives developers, who are rewarded for speed, and reliability engineers, who are rewarded for stability, a shared measure in place of negotiation. Some failures are treated differently: if private data is being shown to the wrong user, taking the whole service down is appropriate.

## Quotes

> maximizing stability limits how fast new features can be developed and how quickly products can be delivered to users, and dramatically increases their cost
> --- `kb/sources/.snapshots/google-sre-embracing-risk.md` @ `sha256:afe4676fa4c13e275a67b1f433cf695d2af960f725aa5d1dca8ba4e535e5cb01` — opening paragraph

## Connections Found

The source is a practitioner case of deliberately accepting failures, with a stated way to set the level and a rule for acting on it. It concerns online services. It says nothing about research ideas, agents or knowledge bases, so every application to them below is our analogy.

It **is evidence for** [Zero failures is rarely the right goal when caution costs successes](../theory/aiming-for-zero-failures-ignores-what-caution-costs-us.md), as an illustration and not as a test. The note already uses the chapter as an example. The chapter adds three things: a chosen target above zero failures, a calculation for one further improvement, and a rule for spending the allowed failures. Its private-data case fits the note's assumption that a failure must have a limited, absorbable cost.

Two notes mark where the practice may not transfer. [Reliability dimensions identify different verification questions](../theory/reliability-dimensions-identify-different-verification-questions.md) **compares with** the chapter on whether failures can be added together. The chapter counts failed requests as a reasonable approximation, while admitting that equal counts can differ greatly in impact. The note keeps severe harm as a separate gate. [Maintenance capacity must match harmful-artifact inflow](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md) **compares with** it on holding harm within a declared bound. A failed request is usually over once it happens. A harmful retained artifact can be reused and keep causing errors, so a quarterly count would understate it.

[A guard can hide the evidence that would show it is unnecessary](../theory/a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md) **compares with** the chapter on how the cost of caution gets noticed. The note expects harm from a missing precaution to be traced more readily than the cost of an unneeded one. An error budget gives the people slowed by caution an agreed measure to argue from. It does not identify which precautions are unnecessary.

[The optimal amount of fraud is non-zero](./optimal-amount-of-fraud-is-non-zero.ingest.md) **compares with** this source on why the best failure rate is above zero. McKenzie's cost of caution is honest customers turned away. Here it is mainly money and engineering time that could have gone elsewhere. The chapter also supplies the worked case and operating rule that the essay lacks.

## Extractable Value

1. **Two different costs make zero failures the wrong goal** -- the chapter names the direct cost of prevention, which can rise steeply, and the opportunity cost of work not done. It adds that the benefit shrinks once users cannot notice the improvement. This argument works even when caution turns away nothing good directly, so it widens the case made by the fraud example. It has high reach because it depends on rising costs and falling benefits, not on web services. [quick-win]
2. **What must be assumed to set a level** -- we read six assumptions out of the method; the chapter does not list them together. Failures can be counted. They are similar enough in value to add up. The benefit of fewer failures can be estimated. The cost of the next improvement can be estimated. No single failure is intolerable. Someone has authority to choose the target and enforce it. The chapter itself relaxes some of these: it excludes private-data exposure from ordinary tolerance, and suggests users' background network error rate as a reference where revenue is unknown. [quick-win]
3. **What carries over to choosing research ideas, and what does not** -- the general reasoning carries over: ask what the next bit of caution costs and what it returns. The numerical method mostly does not. A service handles millions of similar requests and learns quickly which failed. Research ideas are few and unlike one another, and their value is unclear for a long time. The accepted failure also differs: a failed request harms a user, while a failed idea mainly uses up effort and may teach something. [just-a-reference]
4. **Compare the next step, not the whole** -- the $900 example asks only whether one further improvement repays its cost. For ideas, the matching question is whether one more round of screening saves more wasted effort than it costs in checking and in good ideas lost. This is our derivation. It needs a rough estimate of the change, not of the total value of research. [quick-win]
5. **An agreed allowance for trying things (our proposal)** -- a group could set aside a fixed amount of effort for uncertain ideas and treat leaving it unspent as a reason to ask whether it is too cautious. This borrows the chapter's view of a target as both a minimum and a maximum. The stopping rule should not be copied unchanged: with few trials, a run of failures may be bad luck, and halting would stop the trials that could show it. A workshop could try the allowance and record what was attempted because of it. [experiment]
6. **Agree the allowance before the dispute** -- the budget is set jointly, measured by a neutral monitoring system and backed by authority to stop launches. For ideas there is no equally neutral measure of success, so only the first part transfers easily. [just-a-reference]

## Limitations (our opinion)

- **The benefits are claimed, not shown.** The chapter gives no comparison of teams with and without error budgets, no figures before and after, and no case where the practice failed. Statements that it removes politics or makes developers police themselves are the authors' account.
- **The context is unusual.** Google has very large request volumes, good monitoring and reliability teams that can stop launches. The chapter admits the last condition is necessary. It does not discuss how the method fares without the others.
- **The worked example is the easy case.** It assumes every request has equal value and that lost requests translate directly into lost revenue. It leaves out lost trust and customers who leave, although the chapter lists such effects elsewhere. A low answer of $900 partly reflects these omissions.
- **A budget does not show that its target is right.** It makes decisions consistent with the target. If the target was poorly chosen, or simply negotiated, the disagreement has moved to an earlier step and has not been settled by data.
- **The cost claim is loose.** The chapter says a further improvement may cost 100 times more than the last, without data or a worked case. The argument needs only that costs eventually exceed benefits, so the exact factor should not be reused.
- **The budget limits total risk but does not choose among risks.** It says whether another release is allowed, not which release is worth its risk. That gap matters most for the question of which ideas to try.

## Recommended Next Action

Update [Zero failures is rarely the right goal when caution costs successes](../theory/aiming-for-zero-failures-ignores-what-caution-costs-us.md): point its reliability example at this ingest instead of the bare web address, and add to that example that the cost of caution can be effort diverted from other work as well as good cases turned away. Present the chapter as an illustration, not as evidence that the practice works.
