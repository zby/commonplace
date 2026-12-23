---
description: "Why results from chosen candidates may not reveal worthwhile but rejected ones, where the missing outcomes can come from, and what makes a sample of rejected ideas informative"
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [evaluation, learning-theory]
---

# A complete record of our choices can hide good ideas we rejected

Choosing which ideas to develop can go wrong in two ways: we can pursue a bad idea or turn down a good one. We usually see the first mistake, because the idea fails. We often never see the second. That makes it easy to become too cautious, because [aiming for zero failures ignores what caution costs us](./aiming-for-zero-failures-ignores-what-caution-costs-us.md).

Better records don't necessarily solve this. When we choose which ideas to develop, we also choose which results we'll see. Even a complete record of every proposal, the decision on it, the reason and the results of the ideas we developed can leave us unable to tell whether we passed over something worthwhile.

Suppose a wiki team receives twenty proposals for improving search. It develops five, and four of them help. That is evidence about the five. Perhaps none of the other fifteen would have helped. Perhaps six would have. If nothing the team learned bears on those fifteen, its record is the same in both cases.

Machine-learning researchers call this the **selective labels problem**: "the decision-maker’s choices—the very decisions we wish to compare the algorithm to—determine which instances even have labels at all" ([Lakkaraju et al.](../sources/selective-labels-problem-unobservables.ingest.md), verbatim). A label here is a recorded outcome. One of their examples is startup funding: "we only learn the success or failure of the startup proposals that were in fact funded" ([Lakkaraju et al.](../sources/selective-labels-problem-unobservables.ingest.md), verbatim).

## When pursued ideas do tell us about rejected ones

The record leaves the question open when what we know fits both possibilities: that developing a rejected idea would have produced something worthwhile, and that it wouldn't. Sometimes a result rules one of them out, or makes it less likely.

Suppose two proposals for recovering missing publication dates both need the original timestamps. The team develops one and discovers that an import destroyed every timestamp. That settles the other proposal too.

How the ideas were chosen can also help. If the team had picked five of the twenty proposals by lottery, the results would be evidence about how many of the other fifteen would succeed. They wouldn't say which. If the team instead picks the five it likes best, extending the results to the rest needs a separate reason to expect them to turn out similarly.

## Where the missing outcomes can come from

When the evidence we have leaves the question open, there are at least three ways to get more.

**Someone else pursues the idea.** One study followed 1,008 papers submitted to three medical journals. The journals rejected 946, and "we identified 757 manuscripts eventually published in another venue" ([Siler, Lee and Bero](../sources/siler-lee-bero-scientific-gatekeeping-20261223.ingest.md), verbatim). Those publications showed what the journals' own records couldn't: "our three focal journals rejected the 14 most highly cited articles" ([Siler, Lee and Bero](../sources/siler-lee-bero-scientific-gatekeeping-20261223.ingest.md), verbatim). That doesn't show that the journals chose badly. They accepted only 62 of the 1,008 papers, and citations are only a rough measure of a paper's worth. Even here, the other 189 rejected papers were never published or had changed too much to recognize.

**A less strict judge accepts similar ideas.** If two judges rank ideas the same way but one accepts more, the lenient one supplies results for ideas the strict one would have dropped. This works only if ideas reach the two judges as if at random. Otherwise the lenient judge may simply have seen better ones. It tells us nothing about ideas that everyone rejects.

**We try some of the ideas we would otherwise turn down.** This reaches ideas nobody else would try, and it costs us the effort.

Work inside one project often has only the third way. Finding no missed ideas in its own records then doesn't show that its choices were good. For example, in December 2026 we searched this wiki's log, decision records, design proposals, retained reports and the commit messages that mention rejected or revived work. We found no rejected research idea that later proved valuable, though we didn't count how many had been rejected. We'd expect that result if every rejection had been right. We'd also expect it if nobody had ever tried the rejected ideas.

## Learning from a sample of rejected ideas

Trying a rejected idea is worth it when what we expect to gain from it, plus what we'd learn about our choices, exceeds the cost, including the best other use of the effort. A single success already shows that we passed over something worthwhile. To judge how well we choose, we need more:

- **Keep the proposals.** Record each one as first written, with the date, the reason and the alternatives. If we keep only the memorable ones, the sample is biased before we draw it.
- **Fit the sample to the question.** A random sample estimates what share of rejected ideas would have been worthwhile. A targeted one can look for a particular kind of miss.
- **Expect weak evidence from a small sample.** If ten ideas drawn at random from a large pile all fail, about a quarter of the pile could still be good: if 26% were, ten draws would all fail about 5% of the time.
- **Make the trial fair.** Decide in advance how much effort each idea gets and what counts as success. An idea developed halfheartedly may fail for lack of effort, and a standard chosen after seeing the result can be bent to fit it.
- **Use a different judge if possible.** If the person who rejected the idea also judges the result, the same blind spot can hide the miss twice.

A rejected idea that works was not necessarily a mistake to reject. The idea chosen instead may have looked better on what could have been known at the time.

If we only want to compare two ways of choosing, we don't need these trials. Give both comparable problems and the same effort, and judge the results by the same standard. Then [what each brings forward](./a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md) can show which is more useful without identifying anything either missed.

## Other ways a decision hides its own evidence

[A guard can hide the evidence that would show it is unnecessary](./a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md) for the same reason: acting on a judgment removes the observation that would test it. There the judgment is that a precaution is needed. Here it is that an idea isn't worth pursuing.

A larger gap opens when nobody notices a problem at all, as can happen when [the person overseeing a system is removed](./removing-the-operator-can-hide-missed-problems.md). Then there isn't even a rejection to go back to. The same holds for [ideas that search never generates](./false-positive-generation-is-filtered-before-retention.md).

## Scope

- The record can be informative when [something else we know bears on the rejected ideas](#when-pursued-ideas-do-tell-us-about-rejected-ones).
- "Worthwhile" means that the idea would have produced a useful result under stated conditions of development. That is itself a judgment, and it can be wrong.
- Rejection here means that development stops. If a rejected idea can still be tried or tested cheaply, much of the missing evidence is within reach.

---

Relevant Notes:

- [Open-ended improvement must allocate search before decisive evaluation is available](./open-ended-improvement-allocates-search-before-evaluation.md) — grounds: explains why ideas must be chosen before the evidence that could judge them exists
- [Backtracking keeps lightweight search control provisional](./backtracking-keeps-lightweight-search-control-provisional.md) — contrasts: that note keeps the state before a branch recoverable; here the original proposal must be kept so that a rejected idea can be tried later
