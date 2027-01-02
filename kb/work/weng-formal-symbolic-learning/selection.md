# Which improvements became worth attempting?

A learner keeps adding useful abilities. Has it got better at checking that old skills still work, or does it increasingly choose work it already knows how to check? [We proposed following requests](./comparison.md#a-rival-explanation-for-sustained-progress) from before selection through completion.

**Checking can change the list itself.** We found a team that credits verification with suggesting an improvement that developers then implemented. The same team adopted a proof that made a family of proposals easier to assess. We do not know whether that advantage then drew more work into the family. If it did, better checks and more selective ambitions could grow together.

## A check that suggested what to build

In [SCION, an Internet architecture](../../sources/protocols-to-code-scion-router.ingest.md), a packet travels through a succession of networks. The designers wanted to limit when packets could go round in loops. The verification team could show that a loop required **at least one** compromised network on it. Working through the proof suggested a way to do better.

Routers already checked the order of links at the boundaries between sections of a route. Within each section they relied on how it had been constructed. What if routers checked there too? Under the team's assumptions, a loop would now require **every** network on it to be compromised. The developers implemented the recommendation (§6.2 and Appendix A.2).

A record of test failures could miss the origin of this proposal. The team reports finding a stronger guarantee while establishing what the protocol did. We need not suppose someone first rejected an implementation for failing to meet that stronger requirement.

In a separate decision, demand for changes shaped the proof. Faced with proposed protocol changes, the team expected laborious revisions throughout its models to assess each one. It adopted earlier work covering a family of protocols. For each variant it had to supply parameters and establish conditions, an effort the authors describe as minimal (§7.2). That judgment concerns the protocol model. It does not tell us how much work remained to check the code or which proposals fell outside the family.

In the router code, some large functions took too long to check. Annotations let the team check a piece separately under its own entry and exit conditions **without changing the running code** (§7.4). The verification team still had to copy upstream changes weekly and freeze a version for submission. Late fixes and slow tools left some paths unchecked (§§7.3, 6.1).

Look for [answers obtainable from parts](../../theory/definitions/decomposition-based-answerability.md) in what the learner keeps for checking, not only in what it runs. The extra router check changed execution. The annotations changed how the team could reason about execution. Counting modules in the program would miss the latter investment.

## A promising implementation can precede the decision to prove it

The [team developing the seL4 operating system kernel](../../sources/comprehensive-formal-verification-of-an-os-microkernel.ingest.md) could try kernel changes on an experimental branch. Taking them into the main version meant redoing the affected proofs. The authors report discussing that step with the verification team. A proposed change could pass through implementation before the team had to commit to proving it.

A shortcut for sending a message between processes illustrates two reasons why the verified version might be slower. An early unverified version took 224 processor cycles. Verification exposed defects in unusual cases. Extra argument checks raised the cost to 259 cycles. Further optimization brought the verified version to 227 cycles.

The best unverified result was 188 cycles (§7.1). The authors attribute the lag to processor-specific opportunities, small gains and diminishing returns to proving each change again. We don't know what the faster version would cost to run after correcting any remaining defects.

The team spent about five person-months verifying the shortcut, including work on the verification framework (§7.2.4). As in SCION, the team found a way to divide up the proof. To handle reordered operations it split two specifications into three corresponding parts and proved each pair equivalent (§4.6).

In one optimization, knowledge of invariants from verification reduced a patch from about twenty lines to one. That measures patch size, not effort saved. Unlike the new SCION guarantee, the goal was already in view. Reasoning about the system changed how to achieve it. Yet for interrupt latency the same seL4 team accepted, for the time being, worse performance than it thought possible because of the expected proof work.

When a team undertakes verification I would now ask three questions: which ideas get dropped, which implementations become apparent, and which **new goals** occur to the investigator? A verifier that merely returns a verdict need not confer the last two benefits. Both teams had reason to invest in proofs anyway. Their accounts do not isolate the effect of requiring proof before release. Neither tells us how often the discoveries pay for that investment, or whether an agent rewarded only for performance would initiate it.

## What entered the record?

[Google engineers](../../sources/google-large-scale-changes.ingest.md) report lowering the approval threshold for large changes as their cost fell and experience grew (chapter 22, note 13). One opportunity was a naming discrepancy between two C++ header files. One used an underscore, the other a hyphen. The authors credit the tooling and process with making the fix possible in a couple of weeks of background work. They report fewer related build failures, without a count in this account. The cost here is the cost of completing the whole change, not verification alone.

They report a wider variety of changes. But the same tools also let one engineer generate work for many reviewers at little personal cost. Timing only renames that would have cleared the earlier threshold would miss the work newly worth doing. Counting every newly affordable cleanup as progress would make the opposite mistake. We still have to ask what else that time could buy.

In a developer productivity experiment run by [METR](../../sources/metr-developer-productivity-experiment-redesign.ingest.md), open-source developers submitted work before the researchers randomly allowed or disallowed AI assistance. Of developers surveyed, 30% to 50% said they withheld some tasks because they didn't want to do them without AI. That is a share of respondents, not of issues. A developer might do a job with AI but keep it out of the study. That differs from a job the developer would never have thought to attempt without AI.

Did the expected advantage also predict which submitted issues got finished? In [our recount](#appendix-completion-after-submission), the completion gap in favour of AI permission looked much larger on issues where developers expected at least a twofold speedup. Restrict both comparisons to the same developers and the contrast nearly disappears. Give those developers equal weight and it reverses. A stricter cutoff changes which developers qualify and gives a different result again. We have no stable basis for predicting how an individual will respond.

These are accounts of tooling and incentives, not estimates of proof costs. The risk that a comparison misses changes in what gets tried carries over to autonomous agents that choose work. The developers' reasons for withholding tasks need not.

## What got a trial?

In one [automated search for a maze controller](../../sources/learning-the-arts-of-search-for-automated-discovery.ingest.md), a configuration error left an image encoder untested. The search diagnosed the error, restored the settings and tried the encoder. Contrast another proposal: give the controller memory. The score climbed from 15.73 to 48.57 without that change.

Did the search keep choosing a cheaper alternative? Figure 7 says so. Figure 9 also describes memory being selected twice but the component writing the code falling back to tuning settings. The figures may cover different steps. They agree that memory went unimplemented. We cannot tell from the rising score and the missing trial whether the idea was passed over or selected but not carried out, let alone whether checking costs mattered.

Consider [a decision in Commonplace, our knowledge-base project](../vocabulary-governance/README.md#operator-direction-investigate-vocabulary-checks-during-revision). The operator declined to make writers check for naming collisions whenever they introduced a technical term. Searching for an exact string looked cheap. Recognizing when a familiar word had acquired a consequential new meaning did not. The operator also wanted to preserve the writer's freedom. The operator suggested investigating checks during revision instead. The record establishes neither that the alternative worked nor that the original concern went away.

Follow the purpose across changes of method. A record of rejected implementations need not be a record of abandoned goals. And [even complete records of decisions](../../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md) cannot tell us what an idea left undeveloped would have achieved.

## Did easier checking steer later work?

Here is the conjecture I would pursue. Repeated proposals can justify investing in one argument that covers many variants. Once it exists, the next variant can become worth attempting. If the team goes on to remove the difficulties it keeps encountering there, its advantage can grow further. It may keep learning faster within that family while becoming no more able to handle an important demand just outside it.

**The strongest rival is continuing demand.** It could account for both the investment and the later proposals even if the team would have tried exactly the same things without the new check. The SCION authors explain why they invested. We don't know how often later proposals used the proof. The seL4 authors describe deferring work because of proof costs. Neither that decision nor Google's change in approval policy demonstrates a growing preference for work covered by an existing check.

One lead is the seL4 experimental branch. Which changes made it into the verified kernel, and why? What became of the deferred latency improvement?

Especially revealing would be an outside request that **previously stalled** and later succeeded. Did the same implementation now pass because the new argument replaced a specific piece of work? Did reasoning suggest a different implementation? Or did the request become more urgent, an implementer become available or the team relax a requirement? Include the cost of building the check and deciding where it applies.

Compare requests of similar value and initial difficulty just inside and outside the argument's conditions. Separate expected costs from the time actually spent implementing and checking. Repetition could make both tasks easier. Matching on implementation time *after* the investment could hide that benefit.

**Did the team expand its range or displace other work?** With comparable incoming requests, budgets and follow-up time, look for more trials inside the family. Did outside requests still get as many trials? Did they start just as often but stall before release? Mandatory work can reveal delays that discretionary choices hide. Neither queue contains improvements nobody thought to ask for. For those, look for the reasoning that first suggested them. Compare what came out of proof work with what came out of ordinary design, including time spent on both that yielded no useful lead.

For [a learner extending its own abilities](../../theory/questions/how-can-a-learner-afford-to-check-which-skills-still-work.md), the decisive history would follow that reasoning through another change. When an important demand finally breaks the assumptions, does the learner renew the argument, derive another useful design from it, or fall back on trying patches?

## Appendix: completion after submission

This recount illustrates how pooling can obscure differences between developers. It does not test whether easier verification steers later work.

Before downloading the CSV I chose the threshold below to ask whether the completion gap was larger where developers expected larger proportional savings. This is our descriptive reanalysis of [the released issue records (snapshot required)](../../sources/metr-late-2025-ai-on-oss-devs-data.ingest.md), not METR’s estimate of speedup.

I used [the data dictionary](../../sources/metr-oss-developer-productivity-late-2025-follow-on-readme.ingest.md) for the estimates made before assignment and the three listed statuses. Of 1,134 distinct issues, three marked `corrupted` and two marked `cheating` fell outside that list. I excluded those five. That leaves 608 issues with AI allowed and 521 without. Both estimates were positive on all remaining rows.

| Expected time without AI relative to time with AI | AI allowed: complete / assigned | AI disallowed: complete / assigned | Difference in completion, percentage points |
|---|---:|---:|---:|
| At least twice as long | 99 / 122 | 59 / 91 | +16.3 |
| Less than twice as long | 361 / 486 | 309 / 430 | +2.4 |

Keep `incomplete` and `ditched` in the denominator. The first row includes one issue marked `ditched` with AI allowed and nine without. Just three developers account for those ten issues. Most issues not marked complete were instead marked incomplete. The file does not tell us they were abandoned.

The two rows describe different mixes of people. Of 57 developers, **only 14** contributed issues to all four cells. Pool just their 495 issues. The first gap becomes 13.6 points (80/96 versus 46/66) and the second 12.5 (137/175 versus 104/158). Now weight those developers equally: calculate the two gaps for each person and average each gap across people. The means are +4.3 and +12.0 points. Four developers had a larger gap on the issues with higher expected gains, seven a smaller one and three a tie.

This is not a correction that reveals the true effect. Restricting to people in every cell selects a small group partly by the assignments they received. A single issue can determine one person's rate. The alternative counts answer different questions. The pooled result matters if we want to describe all submitted issues. Issues cluster within developers and expected savings can vary with task size. These are descriptive differences, without uncertainty intervals, not a prediction about an individual.

**Changing the cutoff after seeing the results.** Exactly 115 issues were at the boundary. Require *more than* twice as long instead, moving those issues into the lower group. Only seven developers now contribute to all four cells. Their average gaps are +23.0 and +7.1 points. Only five people qualify under both rules. Among those five the higher expected gain goes with the larger average gap under either rule. So the reversal itself is sensitive to whom we include.

**Reproduction.** Group by whether `estimatedTimeWithoutAI >= 2 * estimatedTimeWithAI`, then by `treatmentAssignment`. Subtract the disallowed share with `status == complete` from the allowed share. For the restricted comparisons intersect the four sets of `developerId` first.

The last assignments in the file are in February 2026. As a sensitivity check, removing rows with `createdAt` in that month and repeating the intersection gives the same pattern: +21.2 versus +4.2 points overall, +14.8 versus +13.5 for the restricted group, and +6.0 versus +13.4 for the developer averages. This does not establish equal follow-up. Neither assignment nor status measures actual AI use, proof effort, value delivered or retained skills.
