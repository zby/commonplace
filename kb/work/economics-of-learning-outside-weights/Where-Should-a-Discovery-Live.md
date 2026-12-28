# Where should a discovery live?

*Research note for the Commonplace discussion · 27 December 2026*

**A model that gets better at learning from text and writing reliable programs could make it economical to keep more of its subsequent discoveries outside its weights.** The two abilities matter at opposite ends of the scale. An agent can try an idea cheaply by writing a note. If the idea becomes a frequently used method, a program might apply it even more cheaply than a model could.

This conjecture concerns the cost of the next advance. It leaves open how much training was needed to make the advance possible.

The argument rests on four premises:

1. Every discovery is first recorded outside the weights (§3).
2. A method that can be stated exactly is better held in a program than in weights, and a large share of frequently used methods can be stated that way, alone or with narrow model calls (§2).
3. Checking a note or a program gets cheaper as models improve. Checking a weight update remains a check on the whole model (§2).
4. Most versions of a method get few uses before they are revised (§4).

If these hold, we should expect most **revisions** to stay outside the weights. That is a reasonable expectation, not a proof. Whether those revisions account for most research progress is a further question, which only the last test in §5 addresses.

## 1. When does exact execution buy something?

Consider a research system that rejects a proposed change as soon as any required check fails. Suppose the checks have independent outcomes, known failure probabilities and fixed positive costs. Assume they run one at a time, and that finding the first failure is sufficient.

For two checks A and B the expected costs of the two orders are

$$
C_{AB}=c_A+(1-p_A)c_B,\qquad C_{BA}=c_B+(1-p_B)c_A.
$$

A should go first when its failure probability per unit cost is higher. Swapping an adjacent pair leaves the probability of reaching the rest of the checks unchanged. Removing every inversion therefore gives an optimal order for any number of checks.

Suppose A costs 1 unit and fails 10% of the time. B costs 10 units and fails 50% of the time. A first costs 10 units in expectation and B first costs 10.5. If an agent reverses the order on 20% of independent runs, it wastes 0.1 units per run. Over 10,000 runs that is 1,000 units. This is the value of avoiding those mistakes alone, before accounting for the difference between calling a model and running a sort.

The agent can discover this method, estimate the inputs, write the sorter and investigate departures from independence. A small program can compare the ratios exactly by cross-multiplication on rational inputs. If the estimates are wrong, exact sorting still optimizes the wrong model. If the team needs every failure, every check runs and ordering saves no work.

The same distinction matters for [Schmidhuber’s Gödel machine, Theorem 4.1](https://people.idsia.ch/~juergen/gmweb4/node11.html). Under the encoded assumptions, a proved switch beats continuing the current search, including the later switches that search might find. The theorem gives no assurance that a useful proof will be found in time. A learned proposer might be excellent at suggesting changes. Preserving the guarantee requires that the proof check and the switch actually satisfy the theorem’s conditions, including which program runs and when.

An alternative implementation with the same relevant behavior also qualifies. Even a learned circuit could qualify if its conformance were established. A tiny example is a threshold unit with weights 1 and 1 and threshold 2, which computes Boolean AND exactly. The economic issue is how cheaply we can establish and preserve the behavior we rely on. A prose instruction in a wiki still requires interpretation.

## 2. A threshold where training loses its cost advantage

Start with one new method. Assume three feasible ways to preserve and use it at the required quality. Price the *additional* resources each consumes over the same base system. Include the tasks elsewhere that gain or lose from the change. When benefits cannot be separated, compare whole systems.

Let $F_j$ be the one-time cost of preparing, integrating and checking a version. Let $c_j$ be its mean cost per use, including routing, retrieval, model calls, execution, checks and repairs. Let $n$ count uses before replacement or retirement across all users. With constant costs and a decision made once for this version, minimize

$$
C_j(n)=F_j+n c_j.
$$

The same rule applies to expected uses when costs are fixed and the future use count is uncertain. Waiting to see which ideas catch on can improve on committing at the outset. If exactness is required, exclude options that cannot supply it. If occasional mistakes are acceptable, charge their expected losses or compare at equal error limits.

| Route | Fixed cost | Cost per use | Total at 20 uses | Total at 100 uses |
|---|---:|---:|---:|---:|
| Read a note | 1 | 5 | 101 | 501 |
| Update weights | 31 | 2 | 71 | 231 |
| Write and check a program | 81 | 1 | 101 | 181 |
| Same program, cheaper to produce | 41 | 1 | 61 | 141 |

These are illustrative cost units. The last row replaces the third in a second scenario. Assume every option meets the quality target. No claim about present-day prices is implied.

With the initial costs, notes win below 10 uses, weights between 10 and 50, and code above 50. At each boundary there is a tie. Lower the cost of producing checked code to 41 and the interval where weights win disappears. At 10 uses all three cost 51. Below 10 the note wins, and above 10 code wins.

### The general result

Write T for text, W for weights and P for a program. Suppose $F_T<F_W$ and $c_T>c_W>c_P$. Weights beat text only after $n_0=(F_W-F_T)/(c_T-c_W)$ uses. If code already matches or beats weights there, it stays cheaper thereafter. Thus weights are never uniquely cheapest when

$$
F_P \le F_W+(c_W-c_P)\frac{F_W-F_T}{c_T-c_W}.
$$

This is a sufficient condition for integer uses and an exact boundary for continuous expected uses. The argument works even if weight updates stay just as cheap as before. Better agents could lower the cost of making a trustworthy program. They might also lower the cost of finding and applying a note, postponing the point at which training can beat text.

### Why a program is the stronger route for an exact method

The result depends on $c_P<c_W$ at equal quality. For a method that can be stated exactly, five considerations support it. Only the last two paragraphs of this section limit it.

**Errors.** A model applies a rule with some error rate. The agent in §1 that reverses the order on 20% of runs cannot meet a tighter target. A correct program has no such rate. Where exactness is required, the weights route is excluded unless its conformance is established, which §1 treats as a cost of its own.

**Composition.** Suppose each of $k$ steps succeeds independently with probability $1-\epsilon$. The chain succeeds with probability $(1-\epsilon)^k$. At $\epsilon=0.01$ and $k=100$ that is about 37%. Programs that meet their specifications compose without this loss. A discovery held in a program can therefore become one step in a later method, and that method one step in another.

**Checking.** A program can be checked once, by proof or by test. The result holds for every later use while the program and its assumptions stand. The behavior of weights on a method can only be sampled. Where an error matters, each use by a model needs its own check, and that check adds to $c_W$.

**Recognition.** Someone must decide that a method applies. When one program calls another, its author made that decision once, when writing the call. A use that comes from another program costs no recognition at all. A model that must notice the occasion pays each time, on every route. For a program the cue is a short tool description. For a note the agent must find it and act on it, and [stored knowledge is not reliably activated](../../theory/knowledge-storage-does-not-imply-contextual-activation.md). The equal-quality assumption is therefore harder to satisfy for a note than for a program.

**Precedent.** People learn continuously, with no wait for a training run. They still moved arithmetic, sorting, search and bookkeeping into machines once programs became cheap enough to write. The preference for programs does not depend on the training interval in §3.

What stays open is coverage. Many methods need judgment at each use. Deciding whether two events refer to the same rule is an example. No program alone meets the quality target there, and weights still win above $n_0$. A fourth route covers part of this range: a program fixes the steps and asks a model [narrow questions with supplied alternatives](../../theory/language-models-for-bounded-judgments-form-an-emerging-category.md). Its cost per use is the program’s plus those calls. The calls draw on general ability the model already has, so the method itself need not be trained in.

Stating a method exactly is the expensive part, and it is work a model can do. Coverage therefore grows as $F_P$ falls. How much intellectual work can be stated this way is the open quantity. It decides how far the result extends beyond algorithms like the one in §1.

### Why would better models help notes and programs more than training?

Writing and checking a note or a program is work a model can do. Its cost falls as models do more per unit of computation. The check can also be narrow: a program affects the tasks that call it. That holds only while [its dependents are few and recorded](../../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md).

A weight update can change any behavior. Checking it means testing the model across the tasks it serves. Better models can write and run those tests, but they do not reduce the number of behaviors to test. We therefore expect $F_T$ and $F_P$ to fall faster than $F_W$. A selective update method that confines the change, such as the sparse memory updates in §5, would weaken this premise.

### Where could the savings come from?

An agent might need a long investigation to discover the ordering rule in §1. Once it has done so, a program can order the checks on thousands of jobs without another model call. If all jobs supply validated probabilities and costs, the team can check the ordering argument once and reuse it while the implementation and assumptions hold. On each new job it still has to warrant the inputs. This is a way to reduce both execution and verification costs.

The update loop can also get shorter. If a team revises its probability estimates, it can replace the estimates and keep the verified sorter. If it discovers that checks are correlated, it has to reopen the optimality argument. Explicit control pays when the system can identify what depends on the revision and leave enough other results alone. Keeping a dependency record costs work too.

**What could reverse the prediction?** One weight update could teach a general ability that transfers to many future methods. If a model is already running and can make the decision in the same pass, the incremental cost of using its skill could be close to zero. Where occasional errors are acceptable, $c_W$ could then fall below $c_P$ and the result above would not apply. Checking the specification might absorb nearly all the effort saved by generating code. Some distinctions may require expensive judgment every time. Each possibility changes a cost or removes a route.

## 3. Which discoveries can reach the weights?

§2 treats the three routes as available at the same moment. In current practice they are not. An agent can write a note or a program during an investigation. It cannot update its own weights. Assume weights change only at training runs separated by an interval $L$.

A discovery made between runs is first written down. Until the next run, a note or a program serves every use. Training is therefore a **promotion**: at each run, which recorded versions are worth training in? Three conditions must hold.

- The version is still current. A version revised more often than once per $L$ is out of date before the run that would have included it.
- Its uses after the run repay the added cost of training and checking. The note already exists, so only the added cost counts.
- No program does the same work at lower cost.

This is the sense in which the loop outside the weights is tighter. Consider a chain of discoveries in which each uses the one before. Outside the weights, the chain advances as fast as agents can write and check each step. If each step had to be trained in before the next could use it, the chain would advance one step per run.

Faster investigation shortens the time between revisions. Unless $L$ shrinks as fast, a growing share of versions fail the first condition. Shorter training intervals would reverse this, but each run still needs the broad check from §2.

## 4. Why scale might matter

### More discoveries than opportunities to reuse them

Suppose an investigation generates $V$ independent versions of methods, with $U$ relevant uses in total over their useful lives. Count a group learned together as a unit where appropriate. Suppose internalizing any version costs at least $a>0$ extra over the cheapest feasible way to record it and can save at most $b>0$ per use. Assume additive costs and no uncounted transfer. Each version worth internalizing requires at least $a/b$ uses. Consequently,

$$
\text{fraction worth internalizing}\leq \min\left(1,\frac{bU}{aV}\right).
$$

This says something about the **number of revisions**. A few learned skills might account for most applications or most of the value. Faster research favors external learning through this mechanism only if the number of independent revisions grows faster than the demand for them, or the relative costs move in its favor. Counting files would let an editor manipulate the result by splitting notes.

Why expect few uses per version? Javed and Sutton’s [Big World Hypothesis](../../sources/big-world-hypothesis.ingest.md) gives one reason. If the world is much larger than the agent, the agent can “learn aspects that are important for decision-making at the current time and discard them when they are no longer useful.” A research system in that position would hold many lessons about one codebase, one dataset or one stage of an investigation. Such lessons get few uses however large the system grows. Javed and Sutton propose tracking through continual learning. Our argument is that a lesson with few uses is cheapest to track in a note. This is a reason to expect many low-use versions. We have not measured the distribution.

### A smaller active model

For dense transformers, [Sardana et al., equation 3](https://arxiv.org/html/2401.00448v2) approximate training and inference work as 6 and 2 times the parameter count per token, respectively. If a model of size $P$ uses $T$ tokens and a smaller model of size $p$ needs another $R$ tokens for external knowledge, the smaller model saves inference arithmetic when

$$
2p(T+R)+H < 2PT,
$$

where $H$ is the extra work of searching and running tools in the same units. At half the size and negligible extra work, the smaller model can spend almost twice as many total tokens. This estimate omits long-context attention, memory traffic, caching and latency. It assumes equal results. Training, storage and maintenance still enter the full system comparison.

§2 also omits a cost. In a dense model every token passes through every weight. Knowledge held in the weights adds to the work on each token, whether or not the token uses it. In a model of fixed size it competes with what is already stored. Knowledge held outside is paid for when it is fetched. Pricing by use therefore understates the cost of training in a rarely used lesson.

How large is this charge? A [separate calculation](./what-does-a-lesson-in-the-weights-cost.md) finds it small for stored facts at reported storage rates and unknown for usable concepts. It also estimates the compute needed to train a lesson in, which is the larger cost.

Rarely used knowledge is the first candidate to move out. The weights would keep what is used often, changes slowly and cannot be stated as a program. That is closer to general ability than to stored facts, and it is the route from these economics to a smaller active model. It fails where ability depends on stored knowledge that cannot be separated from it.

The number of weights that must be used together matters more here than total storage. A large learned memory can have sparse access. Even if a small active core is economical, its memory could consist of learned parameters. Rising [frontier training costs](https://epoch.ai/trends) alone tell us little about the cost of adding one discovery to an existing model.

## 5. What evidence would change the argument?

| Evidence | What it tells us |
|---|---|
| [Yang et al., Memory³, §2 and Appendix A](https://arxiv.org/html/2407.01178v1) | A close precedent for assigning knowledge to different forms by write and read costs. Their analysis covers weights, encoded memory and retrieved text. Its illustrative estimates assume one training step suffices. Here the additional option is a program that executes a discovered method. |
| [Shao et al., NeurIPS 2024, §§4.2–4.3](https://papers.nips.cc/paper_files/paper/2024/file/a5d8aba27dfef4e849e8cb03fb87a954-Paper-Conference.pdf) | Retrieval let a 7B model beat its unaided 13B counterpart on two factual benchmarks. The size ranking held on two more reasoning-intensive tasks. The compute comparison excluded inference. |
| [Pouransari et al., ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a3cc50126338b175e56bb3cad134db0b-Abstract-Conference.html) | A 160M-parameter model fetched 18M parameters from a learned 4.6B bank. Selective access is compatible with parametric learning. |
| [Lin et al., §§5.1–5.2](https://arxiv.org/html/2510.15103v1) | Sparse memory updates reduced forgetting in factual learning experiments. Include a strong selective update method when testing whether explicit revisions cause less disruption. |

### A comparison using Commonplace

The [memory study](https://github.com/zby/commonplace/blob/52e78f533c9bb7cc1e91b41c1d1d47f42a98c3cc/kb/articles/research-program.md#who-decides-what-an-agent-remembers) distinguishes who approved a rule from who can subsequently change it. Consider the next question. Can software change a specific approved rule without fresh approval?

1. **Fix the evidence first.** Supply verified event records with rule identities, version histories, approvals and changes. Include missing information. Test a note, a trained method and an executable check on the same fresh histories. Require the same treatment of uncertainty. A program can follow explicit version links exactly.
2. **Restore the judgment.** Give the systems raw evidence instead. Does the cost of deciding which events refer to the same rule erase the saving? Track errors in constructing the records separately from errors in combining them.
3. **Vary reuse and revision independently.** Compare a few uses with frequent reuse. Change the treatment of edits that preserve meaning. Count all work until new answers hold up and earlier unaffected conclusions still pass. Track computation, elapsed time and human attention separately.
4. **Test the larger conjecture.** Let agents choose the method and representation on a new investigation, including hybrids. Give competing systems the same development resources. Compare new conclusions that survive independent review at matched budgets. Estimate the marginal contribution of each route by withholding it and letting the remaining system reallocate its resources. Interactions mean these contributions need not add up.

The first two steps price execution. Only the last begins to test whether outside-the-weights learning accounts for most research progress. The crucial observation would be a growing range of methods for which agents can produce and maintain checked programs cheaply enough to bypass training, even against improving alternatives.

### What the argument supports

| Premise | Where it is weakest | What would test it |
|---|---|---|
| Discoveries start outside the weights | Training intervals could become short enough to update during an investigation | Elapsed time in step 3, with training included |
| Exact methods belong in programs, and many methods can be made exact | The preference is well supported. The share of valuable work that can be stated exactly is not known | Step 2, where the systems build the records themselves |
| Checks on notes and programs get cheaper faster | Selective weight updates could confine what must be rechecked | Step 3, against a strong selective update method |
| Most versions get few uses | A few general skills could account for most uses | The count of uses per version in step 4 |

If the premises hold, most revisions stay outside the weights and the versions worth training in are frequently used, stable and not expressible as programs. The argument does not show that revisions outside the weights account for most of the value. One trained skill could matter more than a thousand notes. Nor does it show that the weights worth keeping are few.

### Connections to Commonplace

- [Learning in several forms may retain an advantage as compute grows](https://github.com/zby/commonplace/blob/52e78f533c9bb7cc1e91b41c1d1d47f42a98c3cc/kb/theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) introduces uses between revisions and the possibility that a cheap executable check wins even for a stable rule.
- [Rules can support questions we have not yet thought to ask](https://github.com/zby/commonplace/blob/52e78f533c9bb7cc1e91b41c1d1d47f42a98c3cc/kb/theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md) explains how a verified rule can become a premise in later arguments.
- [Gödel machines are a proof-governed case of reflective self-modification](https://github.com/zby/commonplace/blob/52e78f533c9bb7cc1e91b41c1d1d47f42a98c3cc/kb/theory/goedel-machines-are-a-proof-governed-case-of-self-modification.md) separates the admission rule, the adequacy of the assumptions and the practicality of proof search.
