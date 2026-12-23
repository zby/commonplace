---
description: "Why a goal of zero failures leaves out lost opportunities, time and effort, what to check before allowing some failures, and which further assumptions a simple break-even calculation needs"
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [evaluation, learning-theory]
---

# Aiming for zero failures ignores what caution costs us

A shop can prevent all payment fraud by refusing every customer. The payments writer Patrick McKenzie puts it this way: "You could zero fraud by never trusting anyone in any circumstance" ([McKenzie](../sources/optimal-amount-of-fraud-is-non-zero.ingest.md), verbatim). The shop would also sell nothing. If stopping a little more fraud means turning away honest customers whose business is worth more, the shop does better by accepting some fraud.

The same reasoning can apply wherever preventing failures uses up something else we value:

- **Reliability.** Google's engineers accept some downtime, because "maximizing stability limits how fast new features can be developed and how quickly products can be delivered to users, and dramatically increases their cost" ([Site Reliability Engineering](../sources/google-sre-embracing-risk.ingest.md), verbatim).
- **Travel.** A familiar saying, often credited to the economist George Stigler [without a known original source](https://barrypopik.com/blog/if_youve_never_missed_a_plane), holds that if you've never missed a plane, you've spent too much time in airports.
- **Research.** A group that develops only ideas certain to work will have few failures. It will also pass over uncertain ideas that may have been worth trying.

The price of caution can be good things turned away, or the time and effort that preventing failures takes. A goal of zero failures leaves that price out.

When the price is a lost opportunity, it's easy to overlook, because we usually see our failures and not what we missed. The shop sees the fraud. It seldom hears from the honest customer who gave up. In the same way, [rejecting an idea can keep us from learning whether it was good](./even-complete-records-may-not-show-that-we-were-too-cautious.md). If we respond only to the failures we see, each one is a reason to be stricter and nothing pushes back.

## When allowing failures is better

Allowing some failures is better when **at least one policy that risks them beats the best policy that doesn't, once we count every cost.** Such a policy doesn't always exist. From here on we use the example of trying uncertain ideas. We suggest checking four things:

| We assume that | If that's wrong |
|---|---|
| **We can pick out a group of uncertain ideas that is worth trying on average,** even counting the safer work we'd give up. | One good idea among ten may not repay the cost of trying them all. Trying them one at a time and stopping at the first success may still pay, if we can recognize a success. If no such plan pays, turn them all down. |
| **We can't cheaply tell the good ideas from the bad ones in advance.** | If a cheap test separates them, use it. We can then avoid failures without losing successes. |
| **We've counted all the harm a failure does.** | A failure may hurt other people, or be ruinous. Then a much stricter rule may be right, and sometimes zero is. |
| **Our rule doesn't change what comes in.** | If being lenient attracts worse proposals, as lax checks can attract fraud, count that cost too. |

The third check separates trying an idea from adopting it. A failed trial can end with the effort spent. A wrong conclusion that others rely on can keep causing errors, so adopting an idea may need a stricter rule than trying one.

## What a simple calculation also needs

Suppose trying an idea costs *C* and a success is worth *V* before subtracting that cost. A failure loses *C*, and nothing more. On average we gain by trying it when its chance of success is above *C* ÷ *V*. If a trial takes a day and a success saves ten, the line is 10%. Just above it, about nine trials in ten will fail and we still expect to gain.

What goes into the calculation needs more care than the arithmetic:

- **The cost includes what we give up.** When effort is limited, *C* must include, once, the net value of the best other use of it. Otherwise an idea can clear the line and still displace a better one.
- **We care only about the average.** If a loss would hurt us more than an equal gain would help, the line should be higher. Many small, independent trials make the average more predictable. One large bet doesn't, and neither do several ideas that would all fail for the same reason.
- **Each success adds its full value.** If two ideas would give the same result, the second adds little.
- **A failure teaches nothing.** If the result could change a later choice, trying the idea is worth more, and the line is lower.
- **The chance of success is a judgment.** We can check it over time: ideas a judge calls 10% likely should succeed about one time in ten.

The calculation follows from choosing the option with the lower expected cost, as Charles Elkan does in a paper on classifying cases by machine: "the optimal prediction is class 1 if and only if the expected cost of this prediction is less than or equal to the expected cost of predicting class 0" ([Elkan](../sources/elkan-foundations-of-cost-sensitive-learning.ingest.md), verbatim). For us, class 1 means trying the idea and class 0 means turning it down.

We'll rarely know the numbers, but the calculation can still show which disagreements matter. If a success is worth between 5 and 20 days, the line for a one-day trial lies between 20% and 5%. We needn't settle the exact value to see that an idea with an even chance is worth a day.

## What follows for choosing ideas

**A long run without failures is a reason to look again.** Having had no failures isn't the same as allowing none. We may have had good ideas or good luck. But it's worth asking what we turned down.

**Judge an early check by what it loses as well as what it stops.** A strict check can pass a better mix of ideas and still leave us worse off, if it stops too many of the good ones.

**How we combine judges is also a choice between the two errors.** Requiring two judges to agree turns down more good ideas. Letting either one approve accepts more bad ones. Economists Raaj Sah and Joseph Stiglitz call the first arrangement a hierarchy and the second a polyarchy: "A polyarchy accepts a larger proportion of good as well as bad projects compared to a hierarchy" ([Sah and Stiglitz](../sources/sah-stiglitz-hierarchies-polyarchies.ingest.md), verbatim). If each judge is equally strict under both rules, the rules differ only when the judges disagree. The better one then depends on whether the ideas they disagree about are worth trying on average. If the judges [tend to make the same mistakes](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md), as agents running the same model may, they'll disagree less often, and the choice may matter less.

## Scope

- We object to choosing zero without counting what it costs. After counting, zero can be the right goal, for the reasons in [the table](#when-allowing-failures-is-better) or because a loss would hurt us much more than a gain would help.
- The table is our own list and may be incomplete.
- The argument doesn't say how many failures are right. A high failure rate isn't a sign of a good policy. It might only mean that we choose badly.

---

Relevant Notes:

- [The optimal amount of fraud is non-zero](../sources/optimal-amount-of-fraud-is-non-zero.ingest.md) — abstracted-from: the fraud case this claim generalizes
- [Automated implementers add unneeded guards when only omissions are penalized](./automated-implementers-add-unneeded-guards-when-only-omissions-are.md) — contrasts: this note is about what caution costs; that one is about why penalties may push coding agents towards it
- [Checking retained results trades cost against reliance risk](./checking-retained-results-trades-cost-against-reliance-risk.md) — contrasts: weighs a check's cost against the errors it prevents; here caution also costs the successes it stops
- [Ad hoc explanation can be rational when error is cheap and local](./ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md) — contrasts: a narrower case, in which a rough guess is acceptable because a wrong one costs little and nothing later depends on it
