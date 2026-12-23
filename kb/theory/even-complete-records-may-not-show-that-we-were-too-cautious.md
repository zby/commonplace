---
description: "Why unneeded precautions and wrongly rejected ideas can leave the same evidence as sound ones, and four ways to learn more, from existing knowledge to a deliberate trial"
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [evaluation, learning-theory, goal-prioritization]
---

# Even complete records may not show that we were too cautious

If we write down every decision, the reason for it and what followed, we might expect to notice our mistakes in the end. That can fail when the mistake is being too cautious. When we avoid a risk and no harm follows, it may be because we avoided it, or because the harm was never coming. The record can look the same either way.

So we can keep careful records for years without finding out that we gave up too much. Meanwhile, harm that is easy to see pushes us to be stricter, and [what caution costs us](./aiming-for-zero-failures-ignores-what-caution-costs-us.md) is easy to ignore.

Two kinds of decision show this:

- **Rejecting an idea** avoids the risk of wasted work. If nobody develops the idea, we may never learn that the work would have paid off.
- **Adding a guard**, a precaution against something going wrong, avoids the risk of that harm. If the guard works, we may never learn that the harm wouldn't have happened, or wouldn't have mattered.

We were too cautious if, on what could be known at the time, the harm wasn't likely or bad enough to justify what the caution cost. For a rejected idea, that cost includes the value it might have had. One outcome rarely settles this. A 1% risk does no harm in most trials, yet may be worth avoiding. An idea that failed may still have been worth trying. But seeing what happens without the caution helps us check our estimates and improve the next ones, and that is the evidence we can lose.

## Why the record can look the same

Suppose a wiki team receives twenty proposals for improving search. It develops five, and four of them help. Perhaps none of the other fifteen would have helped. Perhaps six would have. The team can record every proposal, decision, reason and result. If nothing it learned bears on those fifteen, the record is the same in both cases.

Now suppose the wiki rebuilds its search index after every edit. Once an hour would be cheaper, but the implementer worried that an editor who couldn't find a new note would write it again. With the guard, an editor searches for a note added five minutes ago, finds it and moves on. Without it, the editor might have written a duplicate, or might have checked the list of recent additions and found the note there. Even a log of every search that benefited may not tell us which.

Machine-learning researchers call one form of this the **selective labels problem**: "the decision-maker’s choices—the very decisions we wish to compare the algorithm to—determine which instances even have labels at all" ([Lakkaraju et al.](../sources/selective-labels-problem-unobservables.ingest.md), verbatim). A label here is a recorded outcome. One of their examples is startup funding: "we only learn the success or failure of the startup proposals that were in fact funded" ([Lakkaraju et al.](../sources/selective-labels-problem-unobservables.ingest.md), verbatim).

What would have happened stays open only while everything we know fits both answers. We suggest four ways to learn more about it. There may be others. To judge the original decision, we'd also ask whether its estimates were reasonable on the evidence available then.

## Work it out from what we already know

Sometimes other knowledge tells us what would have happened.

- **An idea.** Two proposals for recovering missing publication dates both need the original timestamps. The team develops one and discovers that an import destroyed every timestamp. That settles the other proposal too.
- **A guard.** A checkout uses a cached price, and a guard substitutes the amount currently owed before billing. The log shows a cached price of $20, an amount owed of $15 and a charge of $15. We know from the code that billing charges exactly the price it receives, and that without the guard it would have received the cached one. Suppose this is the first checkout since the guard was installed, and the guard changed neither the request nor either price beforehand. Then without it this customer would have paid $5 too much. The log can't tell us whether the shop would have lost the customer, because that depends on how a person would have responded.

How we chose can help too. If the team had picked its five proposals by lottery, their results would be evidence about how many of the other fifteen would succeed, though not which. If it picked the five it liked best, we need a separate reason to expect the rest to turn out similarly.

### When zero is informative

Seeing no sign of a problem is evidence only as far as we know how the problem would have become visible.

Suppose a lock counts every attempt to enter a handler while another call is inside. Over a fixed workload the count is zero. If the lock and counter don't affect the timing of calls before the first conflict, there would have been no overlap on that workload without the lock. If taking even an uncontested lock shifts the timing enough to prevent an overlap, zero no longer settles the question. A positive count shows that calls overlapped, not that any data would have been lost.

### How a guard can make itself necessary

Replaying a log without the guard can mislead, because people adapt to the guard. Suppose a publisher replaces an old cached file as soon as a new format appears. A reader application then retires the old decoder because it has gone unused. Replaying a later request against the old file makes the file look unreadable. Yet without immediate replacement the application might have kept the decoder.

So adding or omitting a guard can change what people need. Once clients depend on immediate replacement, removing the guard can break them even if adding it was unnecessary. Clients that have learned to cope with stale files may no longer need a guarantee they once lacked.

## Look where someone took the risk

When someone else tries what we turned down, their result can supply some of the evidence we lack. Journals are an example, because a rejected paper can be published elsewhere. One study followed 1,008 papers submitted to three medical journals. The journals rejected 946, and "we identified 757 manuscripts eventually published in another venue" ([Siler, Lee and Bero](../sources/siler-lee-bero-scientific-gatekeeping-20261223.ingest.md), verbatim). Those publications showed what the journals' own records couldn't: "our three focal journals rejected the 14 most highly cited articles" ([Siler, Lee and Bero](../sources/siler-lee-bero-scientific-gatekeeping-20261223.ingest.md), verbatim). That doesn't show that the journals chose badly. They accepted only 62 papers, and citations are only a rough measure of a paper's worth. A paper may also have been revised before it appeared, so we learn what happened elsewhere, not what the first journal would have achieved with it. The other 189 rejected papers were never published or had changed too much to recognize.

A less cautious judge can supply the same kind of evidence. If two judges rank cases the same way but one accepts more, the lenient one supplies results for cases like those the strict one would have dropped. The two must have received comparable cases, for example because cases were assigned as if at random. If the lenient judge also gives more help, the results describe the help as well as the choice. This tells us nothing about cases that everyone rejects.

Inside one project there may be nobody else to look at. In December 2026 we searched this wiki's log, decision records, design proposals, retained reports and the commit messages that mention rejected or revived work. We found no rejected research idea that later proved valuable, though we didn't count how many had been rejected. We'd expect that result if every rejection had been right. We'd also expect it if nobody had ever tried the rejected ideas.

## Collect evidence while staying protected

When the harm would be expensive, we can sometimes find out without anyone suffering it. A publisher could keep serving the old file until a reader reports that it can't open that format, then switch to the new one before serving that reader. The first switch identifies a reader the old file would have failed. If there is no switch, nobody who asked for the file in that period would have been unable to read it because of its format.

Two sets of conditions apply:

- **For the conclusion to hold,** every request must reach the check, and every reader must report correctly before being served. The check must not change what readers ask for or which formats they support. If it puts off people using older software, for example, a clean record misses the very people at risk.
- **For readers to stay protected,** the new file must be readable and equivalent, and the publisher must not have promised anyone the newest version.

A stand-in that reproduces the harm, such as a test copy of the system, may also do. If neither is possible, it can be reasonable to pay for protection and leave the question open.

## Take the risk on purpose

Taking a risk to learn is worth it when what we expect to gain, plus what we'd learn, exceeds the cost, including any harm and the best other use of the effort. When [a mistake is cheap, observable and reversible](./ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md), leaving out the guard or trying the idea may be the simplest test. One trouble-free run still says little if the occasion for failure never arose.

**To find out how many good ideas we reject**, we can try a sample of the ones we'd otherwise turn down:

- **Keep the proposals.** Record each one as first written, with the date, the reason and the alternatives. If we keep only the memorable ones, the sample is biased before we draw it.
- **Fit the sample to the question.** A random sample estimates what share of rejected ideas would have been worthwhile. A targeted one can find a particular kind of miss, but doesn't show how common it is.
- **Expect weak evidence from a small sample.** If ten ideas drawn at random from a large pile all fail, about a quarter of the pile could still be good: if 26% were, ten draws would all fail about 5% of the time.
- **Make the trial fair.** Decide in advance how much effort each idea gets and what counts as success. Otherwise an idea may fail only because we gave it little effort, or we may bend the standard to fit the result.
- **Use a different judge if possible.** The person who rejected the idea may make the same mistake again when judging the result.

A rejected idea that works was not necessarily a mistake to reject. The idea chosen instead may have looked better on what could have been known at the time. And if we only want to compare two ways of choosing, we don't need these trials. We can give both comparable problems and the same effort, judge the results by the same standard, and see [what each brings forward](./a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md).

**Before adding a guard**, ask what would persuade us to drop it later, and whether that evidence would still arise. Record [the reasons that can't be recovered from the guard itself](./design-rationale-must-preserve-unregenerable-decision-premises.md): which harm was feared, what the evidence ruled out, what protection costs and which risks were accepted. Distinguish "we saw no occasion for this guard" from "we saw the condition and it did no harm". Recording a risk we accepted also gives whoever revisits the decision a reason not to add the guard back.

## When there is no decision to go back to

A larger gap opens when nobody notices a problem at all, as can happen when [the person overseeing a system is removed](./removing-the-operator-can-hide-missed-problems.md). The same holds for [ideas that nobody ever comes up with](./false-positive-generation-is-filtered-before-retention.md). There we don't even have a record of the problem or the idea.

## Scope

- The advice on guards concerns precautions that nobody required. A stated commitment still binds us even if we doubt its reasons.
- Rejection means that development stops. If a rejected idea can still be tested cheaply, much of the missing evidence is within reach.
- Whether an idea was worthwhile, or a harm mattered, is itself a judgment and can be wrong.
- A conclusion about one case or workload doesn't establish a future failure rate, or show that the caution was worth its cost.

## Open Questions

- When can a parallel run without the guard reproduce how clients would have adapted, rather than replaying their responses to the guarded path?

---

Relevant Notes:

- [Competing causal theories can guide distinguishing experiments](./competing-causal-theories-can-guide-distinguishing-experiments.md) — mechanism: a test tells two explanations apart only where they predict different outcomes
- [Causal layer and claim modality jointly determine which tests bear](./causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md) — grounds: the extra assumptions needed to infer an unobserved outcome from a record
- [Open-ended improvement must allocate search before decisive evaluation is available](./open-ended-improvement-allocates-search-before-evaluation.md) — grounds: explains why ideas must be chosen before the evidence that could judge them exists
- [Backtracking keeps lightweight search control provisional](./backtracking-keeps-lightweight-search-control-provisional.md) — contrasts: that note keeps the state before a branch recoverable; here the original proposal must be kept so that a rejected idea can be tried later
- [Current-task fit alone does not warrant costly structural entrenchment](./current-task-fit-alone-does-not-warrant-costly-entrenchment.md) — contrasts: that note asks what justifies a commitment that is costly to undo; this one shows how a guard can become costly to undo because people come to rely on it
- [Automated implementers add unneeded guards when only omissions are penalized](./automated-implementers-add-unneeded-guards-when-only-omissions-are.md) — contrasts: explains why coding agents lean towards adding guards; this note explains why we may not find out which ones were unneeded
