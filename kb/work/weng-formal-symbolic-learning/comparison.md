# Which changes can a growing system still afford?

A software team sees a way it might make its system more responsive. It also sees what it would have to prove before shipping that change. It keeps the slower system.

Looking only at changes that shipped, we would miss this cost. The team can keep adding features that fit the proofs it already has. How would we tell that history from one in which it got better at checking whatever change mattered next?

Here is my provisional answer to [how a learner can afford to check which skills still work](../../theory/questions/how-can-a-learner-afford-to-check-which-skills-still-work.md). **When related demands recur, I would sooner bet on the learner finding ways to reuse earlier work than on it finding ways to prove cheaply what still works.** The first advantage can win the next task. The second helps win it when the learner has to establish what survives, and cannot get the same reward more cheaply another way. In the clearest examples below, designers supplied that requirement or the means of meeting it. That leaves open what an autonomous learner would invent.

This [workshop comparison](./ledger.md) deliberately selects contrasts that can change that expectation, not a representative sample. I use each study’s own comparison group. I distinguish what investigators could establish afterwards from what a learner could use to choose its next move.

## What we had not seen

[Commonplace has real maintenance experience](../../reference/case-studies/commonplace-as-an-instrument.md), especially of changing instructions and their executable checks together. Take the guides to topics in this KB. One mark once told readers that the links from a guide reached every member of its topic. [ADR 140](../../reference/adr/140-tag-heads-are-selective.md) records the operator's observation that agents checked membership anyway. We [removed the mark from 21 guides](https://github.com/zby/commonplace/commit/86a676035bdce96441bea028350d55b3cb7676f2). [The separate listing](../../reference/adr/141-list-tag-members-by-collection.md) can still tell readers which documents belong. The question “Is the guide complete?” no longer has to be settled on each change. We dropped a promise, not the ability to get an exact list.

That history suggests looking for obligations that disappear. It cannot tell us how often a maintainer faces demands they **cannot** redefine. Nor does it tell us whether an agent left to improve task scores would invent a separate collector. Our [earlier comparisons](./renewal.md#next-decision) were largely thought experiments. To [seek missing experience](../../theory/questions/how-can-commonplace-tell-what-experience-it-lacks.md), we looked outside this project for records of:

- what changed when old operations had to meet a new requirement;
- how a useful organization arose when nobody asked for an explanation;
- how a learner without readable rules for each skill protected earlier performance;
- what happened to work that was delayed, superseded or never undertaken.

## When old work acquires a new obligation

The opening decision comes from [Klein and colleagues' account of seL4](../../sources/comprehensive-formal-verification-of-an-os-microkernel.ingest.md) (§§6.2 and 7.4). The team developing this operating-system kernel accepted interrupt latencies about an order of magnitude above what they *thought* possible because further reductions would involve costly proofs.

Their other changes show why that decision is credible:

| What changed | What had to be established | Reported proof effort |
|---|---|---|
| A new call bundled a short sequence of existing calls into one operation. | The proof had to cover the combined operation. | Less than a quarter of a person-month. |
| Interrupts, page tables and address spaces were added. | Previous invariants changed little. The *new* invariants had to hold across the whole kernel interface. | 1½–2 person-years. |
| The kernel began creating single-use reply permissions on the fly. | Previous invariants about permissions broke. | About a person-year for a change touching less than 5% of the code. |

The middle case changes the workshop's earlier distinction between adding parts and revising the agreement among them. **The old argument can remain correct and cease to be enough.** Knowing that an operation preserves every previous guarantee need tell us nothing about whether it preserves a new one. We should look for this cost even in histories with few regressions or broken interfaces.

These were different jobs, not two designs tried on the same job. The estimates tell us where to look for expensive work under a proof requirement, not what fraction of software improvements it blocks.

## Many clients need not change together

How often do shared changes take longer? The [Linux driver study](../../sources/keeping-up-with-the-kernel-linux-driver-adaptation.ingest.md) gives us evidence on migration time, not proof effort.

Between Linux 3.0 and 7.2, the median driver file went from referring to 21 interface functions to 19. The median library still served four files. Yet the most widely used library served about 1,800 files at the start and 5,300 at the end, roughly 35% in both versions. Typical interface counts stayed nearly flat while the largest shared dependency acquired nearly three times as many clients. The counts measure exposure, not work per driver.

What happened on actual replacements? Among replacements of one named function by another at 20 or more sites, the authors report finishing in one release update for 70% of the 397 replacements confined to one two-level directory, against about 10% of the 175 reaching at least ten directories. This is a reason to expect a migration spanning many subsystems to survive a release boundary in a similar project. It is not a sevenfold labor estimate. Directories approximate subsystems, and a difficult or larger change could both spread further and take longer. Breadth measured over the whole migration is not information necessarily available at its start.

Even knowing how many users there are misses an important choice. [Google had more than half a million references to an old C++ pointer type](../../sources/google-large-scale-changes.ingest.md). Its use in shared function signatures made independent migration difficult. Making the old name an alias of the new type allowed textual replacements while both names denoted one type. That changed which callers had to move *together*. It didn't make every use visible: engineers still dealt manually with generated code their tools missed and testing exposed.

This practitioner account does not measure the effect of an alias relative to an alternative migration. It changes what I'd look for in the Linux histories. Can the old and new users operate together at each intermediate step? Having to visit thousands of clients, having to coordinate their release and having to make thousands of independent judgments about them are three different costs.

An agent taking over coordination might reduce the second. It would still need grounds for trusting mixed versions. And the whole-kernel obligation in seL4 would still exist for a single developer with unlimited working memory. That does not tell us how much labor better tools could remove. It rules out treating human coordination as the *only* reason an old operation can require fresh attention.

## A missed requirement need not be a lost skill

[SlopCodeBench](../../sources/slopcodebench.ingest.md) gets closer to our population. A coding agent carries its own workspace forward. Earlier tests remain in force. Across 15 models and 36 problems, no run passed every test at every checkpoint. The authors filtered out problems that frontier agents could solve in one shot. This is a reason for caution on demanding sequences, not a rate for everyday software.

An earlier test that never passed can still count against a later submission. To measure loss, first identify the tests that passed before the change. To judge [whether an agent can maintain a system](../../theory/questions/how-could-we-build-maintainability-oracles-for-agentic-development.md), we also need the cost of restoring those successes. The benchmark assigns the next requirement. It cannot tell us whether an agent free to pick the next job would have tried it.

## When the old solution is an ingredient, not a promise

In [Weng's Breakout account](../../sources/learning-beyond-gradients.ingest.md), returning the ball accurately could keep it in a loop. Aiming off centre helped. Later the controller had to let up on that adjustment as the ball approached the paddle. Here the earlier solution is both the starting point for the next improvement and something to override. Protecting all the earlier actions would be a poor way to protect the player's interests.

There is a strong reason to expect reusable work when demands recur. As [DreamCoder's authors](../../sources/dreamcoder-wake-sleep-full-paper.ingest.md) explain, fewer calls to construct a solution can reduce search depth. The practical question is *whose search gets easier*. [LILO](../../sources/lilo-learning-interpretable-libraries.ingest.md) supplies an unusually informative comparison on string editing. Read these as means, not as estimated chances for arbitrary programming tasks:

| Who is solving? | Comparison | Test tasks solved |
|---|---|---|
| A language model during learning, without enumeration | Without library learning → after compression with anonymous functions → with automatic documentation | 76.13% → 53.20% → 62.93% |
| A timed enumerator without language guidance | Original primitives → final library from the anonymous-function condition | 22% → 50.73% |

These are separate conditions, not successive measurements on one agent. I use Table 1 because the prose gives a different size for the first drop. The baseline for the language model alone varied considerably across three runs (standard deviation 12.04 points).

This is why I'd lower my expectation that a library useful in later search will also improve the learning process that produced it. One consumer might struggle to select functions useful to another. The experiments do not isolate that explanation: they change both the search procedure and the comparison baseline. Performance also need not reward a stable interface: LILO can rebuild the entire library from primitives each round. If only solutions matter, [regeneration](../../theory/regenerable-software-splits-continuity-across-durable-carriers.md) can compete with maintenance. Once independent clients call those functions, rebuilding them is a different proposition.

[ReGAL](../../sources/regal-refactoring-programs-for-generalizable-abstractions.ingest.md) gives us a concrete middle ground. The learner reruns stored demonstrations when editing a function. It accepts a higher count of passing cases and can revise tests when the function signature changes. On a crafting task with previously unseen objects, the authors report accuracy of 11.4% with the learned library and 17.2% after further adaptation (Table 4). That contrast neither attributes the gain to the acceptance rule nor counts lost cases. An edit that gains two and loses one can qualify.

### What must the next solution keep?

Earlier work can also repay reuse *because* it remains revisable. In a study of simulated robot tasks by [Wołczyk and colleagues (snapshot required)](../../sources/disentangling-transfer-in-continual-reinforcement-learning.ingest.md), a policy chooses actions and a critic estimates their value. Across 100 task pairs the authors attributed the largest role in learning the next task faster to starting from the earlier critic, measured by the learning curve relative to starting from scratch. But in a separate ten-task sequence, pushing the critic too hard to keep its old judgments hurt performance.

So besides asking *how much* to preserve, ask **at which point in the computation the old result still matters**. In Breakout, keep breaking the loop, not every deviation of the paddle. In the control tasks, using an old estimate to start work on a new one need not entail keeping that estimate true to its old value. In neither case is preservation of every intermediate choice a neutral yardstick.

## A head start on the next task

We can test for useful preparation by varying earlier tasks and then restricting what can change. In [Driscoll and colleagues' recurrent networks (snapshot required)](../../sources/driscoll-multitask-recurrent-networks-shared-dynamical-motifs.ingest.md), a new task required responding opposite to a stimulus after it disappeared. Two earlier tasks exercised those demands separately: respond opposite with the stimulus still present, and remember it but respond in the same direction. Training on that pair prepared the network about as well as training on the full prior set in the authors' comparison. Without the opposite-response experience, subsequent learning could slow or fail.

During pretraining all weights could change. To add the task, researchers trained only the weights for the new task cue. This is stronger evidence for useful organization arising from prior work than merely finding a suggestive pattern in weights: the choice of earlier tasks mattered to what the restricted learner could do next. The *restriction* was the investigators' contribution. On two tasks with more unusual requirements this approach fell short of letting the whole network change.

A second comparison shows how a demand unrelated to future work can alter its prospects. [Clune, Mouret and Lipson (snapshot required)](../../sources/the-evolutionary-origins-of-modularity.ingest.md) evolved networks to detect objects on both sides of an input. With a cost for connections as well as a performance objective, 39% of trials produced a pair of nodes giving perfect answers for the two sides. Without the connection cost, none did.

Now change “both” to “either”. The median time to adapt was three generations with connection costs against 65 without. The authors needed 110 versus 320 trials respectively to get 50 perfect starting solutions for “both”. The descendants started equal on that score, but from selected populations. And the cost pressure continued during adaptation. This is evidence for the advantage of that whole process, not an estimate of the benefit of inheriting a particular structure. The new answer *replaces* the old one.

[Related experiments by Mengistu and colleagues](../../sources/evolutionary-origins-of-hierarchy.ingest.md) make a simple explanation less likely. Even when the low-cost treatment also penalized modularity, the networks adapted faster than controls, showed more hierarchy and solved more component problems by the investigators' test. Both groups faced selection for performance and diversity. The investigators found no statistically significant difference in modularity between them. That does not establish equality, or isolate hierarchy as the cause. It makes me less inclined to use a graph's division into clusters as an indicator of how readily a system can change.

The test itself suggests a sharper distinction. Investigators looked for a threshold on one unit or a sum of units that separated true from false on every input, in either direction. For example, a signal separating “same” from “different” will pass equally well for either question. **Recovering an answer is not yet knowing which answer the rest of the system acts on.** It also took an investigator to do the recovery.

## What weights can protect

[InterContiNet](../../sources/continual-learning-via-weight-interval-constraints.ingest.md) changes the comparison with learning by writing programs. Its designers give each weight an interval. Later intervals must fit inside earlier ones. If an inspector has established a lower bound on accuracy for every setting in the old box, checking containment carries that bound forward without decoding which weight represents which skill.

Where does this leave the [readable-artifact argument](../../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md)? Testing is not the only way to carry this particular guarantee forward after a change in weights. But the calculation matters. The bound concerns training examples, not future inputs. The method estimates its stopping criterion from recent batches; the threshold it aims for isn't itself a certificate for every example. Performance can fall above the floor. The authors report continued acquisition at the end of a twenty-task split of CIFAR-100. In their threshold comparison, the sum of interval radii shrank faster under stronger protection. That sum tells us neither which future tasks fit nor whether useful solutions exist outside the box.

This is itself an argument from parts: containment for each weight establishes containment for the whole network. The designer trades freedom to change the weights for a cheap check. As in seL4, the question matters. Tightening a requirement can force a fresh look at old examples even if the weights do not move. A proof of a weaker floor need not settle the stronger one. And a change can be easily certified as staying in bounds while the improvement worth making lies outside them. The constraints were supplied by the designers. Neither the restriction nor its usefulness shows that ordinary performance rewards discovering it.

## What I would now expect

The evidence for a head start includes comparisons that vary earlier experience or the cost of connections. For checking, we have convincing examples of what a **supplied** rule buys, but no comparable demonstration here of learners repeatedly discovering and renewing such rules. That difference in evidence is not an estimate of how rare discovery is. A study that only scores task performance may never notice it.

This puts conditions on three earlier workshop arguments.

- [Removing recurring interference](../../theory/recurring-interference-can-favour-changing-how-parts-combine.md) is a better bet when independent demands repeatedly need **the same intermediate work**. That is where I would start looking for spontaneously reusable organization. The evidence is stronger for a head start on subsequent work than for the learner discovering that it can eliminate a whole class of future checks.
- [Renewing a useful premise](../../theory/work-with-new-partners-can-renew-a-premise-for-later-revisions.md) looks most promising when a new partner requires a commitment *before* all the combinations can be tried. The reinforcement-learning and interval results moved me away from expecting successful learning alone to preserve the premises an inspector needs. Protected behavior can coexist with revisable internals, and designers can supply the rule that makes a limited guarantee cheap to carry forward.
- [Removing redundant work](../../theory/removing-redundant-work-can-make-the-same-change-harder-to-check.md) can scatter responsibility for a guarantee. The software histories raise my concern about shared changes in general. They do **not** tell me how often the cause was elimination of redundancy. We deliberately looked for that counterpressure and should not count every expensive change as a hit.

## A rival explanation for sustained progress

Suppose a learner can choose among similarly rewarded requests. Adding another client stays cheap, but each new client adds a separate check when a shared rule changes. **As that gap grows, I would expect the completed work to tilt toward additions** if the learner anticipates the cost and chooses accordingly. The seL4 latency decision shows that anticipated proof cost can affect a choice. It does not show a growing bias over time.

There is a second route. Give each attempt the same deadline, abandon unfinished attempts and let the learner draw again. More shared changes can now miss the deadline even if the learner starts them just as often. This explanation needs no foresight. A single queue in which each job runs until done could simply slow down without changing the mix.

Take the Commonplace agent searching for repeated review failures. It can add a new source by checking how that source assigns review identifiers. Now require it to distinguish independent reviews from reruns across *all* sources. Every old search could still return exactly the right identifiers. If each source records reruns differently, someone must establish how to recognize them in each. If none records them, the problem is missing evidence, not expensive checking.

I'd seek histories of requests **before selection**, not just [records of completed work](../../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md). Which requests were declined because of anticipated checks? Which were started, solved and then abandoned during checking? Which failed before anyone found a solution? The first two point to checking costs. Failure to find a solution by itself does not. Compare requests of similar value as the number of clients grows. If shared changes keep getting through at comparable cost because old arguments can be reused or cheaply regenerated, the prediction loses force. If a shared change unlocks many others, the reward may justify reorganizing even at considerable expense.

**No ranking of programs versus weights follows.** The useful comparison is between systems offered the same changes, with the same protection required and access to the same checks. This evidence changes which histories I'd expect and seek. It does not show that continued learning selects for [affordable answers from the parts](../../theory/definitions/decomposition-based-answerability.md), or even that the cost of checking rather than the cost of finding an improvement is usually decisive.
