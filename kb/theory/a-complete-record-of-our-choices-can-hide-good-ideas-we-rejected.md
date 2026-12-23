---
description: "Why results from chosen candidates may not reveal worthwhile but rejected ones, where the missing outcomes can come from, and when to test our choices by trying ideas we would otherwise turn down"
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [evaluation, learning-theory]
---

# A complete record of our choices can hide good ideas we rejected

When we choose which ideas to develop, we also choose which results we'll see. We learn how the chosen ideas turned out and often nothing more about the rest. Even a complete record of every proposal, the decision on it, the reason and the results of the ideas we developed can therefore leave us unable to tell whether we passed over something worthwhile.

Suppose a wiki team receives twenty proposals for improving search. It develops five, and four of them help. That is evidence about the five. Perhaps none of the other fifteen would have helped. Perhaps six would have. If nothing the team learned bears on those fifteen, its record is the same in both cases.

Machine-learning researchers call this the **selective labels problem**: "the decision-maker’s choices—the very decisions we wish to compare the algorithm to—determine which instances even have labels at all" ([Lakkaraju et al.](../sources/selective-labels-problem-unobservables.ingest.md), verbatim). A label here is a recorded outcome. One of their examples is startup funding: "we only learn the success or failure of the startup proposals that were in fact funded" ([Lakkaraju et al.](../sources/selective-labels-problem-unobservables.ingest.md), verbatim).

## When pursued ideas do tell us about rejected ones

The record leaves the question open when what we know fits both possibilities: that developing a rejected idea would have produced something worthwhile, and that it wouldn't. Sometimes a result rules one of them out, or makes it less likely.

Suppose two proposals for recovering missing publication dates both need the original timestamps. The team develops one and discovers that an import destroyed every timestamp. That settles the other proposal too.

How the ideas were chosen can also help. If the team had picked five of the twenty proposals by lottery, the results would be evidence about how many of the other fifteen would succeed. They wouldn't say which. If the team instead picks the five it likes best, extending the results to the rest needs a separate reason to expect them to turn out similarly.

## Where the missing outcomes can come from

When the evidence we have leaves the question open, we can look for results of work that went ahead despite the rejection, look at similar ideas that someone else accepted, or try the idea ourselves. There are at least three ways. The first and third can show what happened to a particular rejected idea. The second tells us about ideas like it.

**Someone else pursues the idea.** One study followed 1,008 papers submitted to three medical journals. The journals rejected 946, and "we identified 757 manuscripts eventually published in another venue" ([Siler, Lee and Bero](../sources/siler-lee-bero-scientific-gatekeeping-20261223.ingest.md), verbatim). Measured by later citations, those publications exposed misses that a record of accepted papers would not contain: "our three focal journals rejected the 14 most highly cited articles" ([Siler, Lee and Bero](../sources/siler-lee-bero-scientific-gatekeeping-20261223.ingest.md), verbatim). This doesn't show that the journals chose badly. They accepted few papers. The analysis covers 808 published papers, including the 51 accepted ones with complete data. By our calculation, picking 51 of the 808 at random would have missed all fourteen about 40% of the time. The authors judge that "on the whole gatekeepers appeared to make good decisions" ([Siler, Lee and Bero](../sources/siler-lee-bero-scientific-gatekeeping-20261223.ingest.md), verbatim). The other 189 rejected papers were never published or had changed too much to recognize, so their outcomes stayed hidden even here. And citations are only a rough measure of a paper's worth.

**A less strict selector accepts similar ideas.** Suppose several people judge ideas, and some accept more than others. If they rank ideas the same way and differ only in where they draw the line, the lenient ones supply outcomes for ideas that fall between the two lines. Ideas must also reach the judges as if at random. Otherwise the lenient judges may simply have seen better ones. Lakkaraju and colleagues use such differences in strictness to evaluate prediction models. None of this tells us about ideas that everyone rejects.

**We try some of the ideas we would otherwise turn down.** The purpose is to test how well we choose. This reaches ideas nobody else would try, and it costs us the effort.

Work inside one project often has only the third route. Finding no missed ideas in its own records then doesn't show that its choices were good. For example, in December 2026 we searched this wiki's log, decision records, design proposals, retained reports and the commit messages that mention rejected or revived work. We found no rejected research idea that later proved valuable, though we didn't count how many had been rejected. We'd expect that result if every rejection had been right. We'd also expect it if nobody had ever tried the rejected ideas.

## When to try ideas we would otherwise turn down

Such a trial is worth it when the expected benefit exceeds the cost. The benefit has two parts: what the idea itself might yield, and what the result would teach us about choosing.

**An idea can be worth trying even if it will probably fail.** Suppose a trial costs one day, a success would save ten, and a failure costs nothing more than the day. The trial breaks even at a 10% chance of success. Just above that, about nine such trials in ten will fail, and we still expect to gain by running them. More generally, if failure does no further harm, an idea is worth trying when its chance of success is above (*C* − *L*) ÷ *V*:

- *C* is the cost of the trial, including the value of the best other use of the effort.
- *V* is the extra value of a success.
- *L* is the expected value of what we'll learn, whether or not the idea works. It counts only if it could change a later choice, because otherwise we'd go on to do the same things without it.

If *L* is greater than *C*, what we learn justifies the trial by itself. The rule comes from comparing expected costs. In a paper on machine learning, Charles Elkan states the same comparison for classifying cases: "the optimal prediction is class 1 if and only if the expected cost of this prediction is less than or equal to the expected cost of predicting class 0" ([Elkan](../sources/elkan-foundations-of-cost-sensitive-learning.ingest.md), verbatim). Applying it to ideas and adding *L* are our steps.

We will rarely know any of these numbers, but rough ranges can be enough. If a success is worth between 5 and 20 days and we ignore *L*, the line lies between 20% and 5%, so an idea with an even chance is clearly worth a day.

**Having no failures can be a warning.** When an idea we chose fails, we see it. When we turn down a good one, we usually don't. If each visible failure makes us stricter and missed ideas never count against that, we can end up rejecting ideas worth trying. The payments writer Patrick McKenzie makes a similar argument about fraud: "You could zero fraud by never trusting anyone in any circumstance" ([McKenzie](../sources/optimal-amount-of-fraud-is-non-zero.ingest.md), verbatim), but honest customers would then be unable to buy. A long run of successes doesn't prove that we're too strict, though. We may have had unusually good ideas, or a trial may cost nearly as much as a success is worth.

Accepting failed trials doesn't mean accepting wrong conclusions. A failed trial can end with the effort spent, while a wrong conclusion can mislead later work.

If we only want to compare two ways of choosing, we don't need these trials. Give both ways comparable problems and the same effort, and judge the results by the same standard. Then [what each brings forward](./a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) can show which is more useful without identifying anything either missed.

When we do try rejected ideas, some care makes the results more useful:

- **Decide what the sample of rejected ideas is for.** A random sample estimates what share of our rejected ideas would have been worthwhile. A targeted sample can look for a particular kind of miss, such as good ideas that arrive as rough notes. Finding some shows what we miss, not why we miss it.
- **Expect weak evidence from a small sample.** Suppose we try ten ideas drawn at random from a large pile we had turned down, and all ten fail. About a quarter of the pile could still be good: if 26% were, ten draws would all fail about 5% of the time.
- **Give them a fair trial.** Decide in advance how much effort each idea gets and what would count as success. An idea developed halfheartedly may fail for lack of effort, and a standard chosen after seeing the result can be bent to fit it.
- **Use a different judge if possible.** If the person who rejected an idea also judges the result, the same blind spot can hide the miss twice. A judge with the same standards may share it.
- **Judge the choice, not just the outcome.** A rejected idea that works was not necessarily a mistake to reject. The idea chosen instead may have looked better on what could have been known at the time.
- **Keep what a later trial needs.** Record every rejected proposal as it was first written, with the date, the reason and the alternatives. If we keep only the memorable ones, the sample is biased before we draw it.

## Other ways a decision hides its own evidence

[A guard can hide the evidence that would show it is unnecessary](./a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md) for the same reason: acting on a judgment removes the observation that would test it. There the judgment is that a precaution is needed. Here it is that an idea isn't worth pursuing.

A larger gap opens when nobody notices a problem at all, as can happen when [the person overseeing a system is removed](./removing-the-operator-can-hide-missed-problems.md). Then there isn't even a rejection to go back to. The same holds for [ideas that search never generates](./false-positive-generation-is-filtered-before-retention.md).

## Scope

- "Worthwhile" means that the idea would have produced a useful result under stated conditions of development. That is itself a judgment, and it can be wrong.
- Rejection here means that development stops. If a rejected idea can still be tried or tested cheaply, much of the missing evidence is within reach.

---

Relevant Notes:

- [Open-ended improvement must allocate search before decisive evaluation is available](./open-ended-improvement-allocates-search-before-evaluation.md) — grounds: explains why ideas must be chosen before the evidence that could judge them exists
- [Backtracking keeps lightweight search control provisional](./backtracking-keeps-lightweight-search-control-provisional.md) — contrasts: that note keeps a tried branch recoverable; here the original proposal must be kept so that a rejected idea can be tried later
