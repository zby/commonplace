# What does it cost to keep a lesson in the weights?

*Calculation draft, 28 December 2026. Posed by the operator: knowledge held in dense weights is a cost on every operation, forgetting has its own problems, and usable knowledge may not compress as far as raw capacity suggests. Can we put numbers on that?*

**Result so far.** Three costs can be estimated from first principles. The cost of **writing** a lesson into weights is large and depends on one number, the exposures training needs. The cost of **carrying** a stored fact is small. The cost of carrying a usable **concept** is unknown within about four orders of magnitude, and that unknown decides the argument. The operator’s conjecture is about that third number.

All figures marked *unverified* are recalled from the literature. We could not reach the papers from this session. Ingest them before any library note relies on them.

## Units

Use the approximation already in [Where should a discovery live?](./Where-Should-a-Discovery-Live.md#a-smaller-active-model): a dense model with $P$ parameters does about $2P$ operations per token at inference and $6P$ per token in training. Take a lesson that a note can state in $t$ tokens. Reading the note costs about $2Pt$ per use. This ignores cached prefixes, which make reading cheaper, and long-context overhead, which makes it dearer.

## 1. Writing: how many uses repay the training?

Suppose training needs $E$ exposures to the lesson, in varied wording, before the model applies it reliably. The compute is about $6PtE$. One read of the note costs $2Pt$. Training compute alone repays after

$$
n_0 \approx \frac{6PtE}{2Pt} = 3E
$$

uses, even if using the trained lesson is free and writing the note costs nothing. The result does not depend on the size of the model or the length of the lesson.

If $E$ is between 100 and 1,000, a version must be used 300 to 3,000 times before its next revision. The cost of checking what else the update changed comes on top. *Unverified:* Allen-Zhu and Li (arXiv 2404.05405) report that facts reach full storage density after about 1,000 exposures and about half of it after 100.

A cached read at a tenth of the normal price multiplies $n_0$ by ten. Methods that insert a fact in a few gradient steps lower $E$, at the price of a larger check.

## 2. Carrying a fact

Suppose the lesson occupies $k$ parameters. Every token the model processes then costs $2k$ more, whether or not it uses the lesson. Carrying is cheaper than reading while the model processes fewer than

$$
N^{*}=\frac{Pt}{k}
$$

tokens between uses. Let the note carry $h$ bits per token and the weights store $\beta$ bits per parameter. Then $k=th/\beta$ and

$$
N^{*}=\frac{P\beta}{h}.
$$

A parameter stored in $b$ bits holds at most $b$ bits, so $\beta\le 16$ at half precision. *Unverified:* Allen-Zhu and Li report about 2 bits per parameter for memorized facts, and Morris et al. (arXiv 2505.24832) about 3.6. Take $P=10^{10}$, $\beta=2$ and $h=3$. Then $N^{*}\approx 7\times10^{9}$ tokens.

**At that rate, carrying a fact is cheap.** A 700-token lesson would occupy about 1,000 parameters. It is cheaper to carry than to read unless the model uses it less than once in several billion tokens. Stored this densely, a million such lessons fit in about a billion parameters. The per-token charge on dense weights is real, but for facts it is too small to carry the argument.

### Where carrying still loses: knowledge local to a few users

$N^{*}$ counts all tokens the model processes, for every user. Suppose a lesson matters to one team that produces a share $f$ of the traffic and uses it once per $m$ of its own tokens. Then the model processes $m/f$ tokens between uses. Carrying loses when

$$
f<\frac{m}{N^{*}}.
$$

With $m=10^{6}$ and $N^{*}=7\times10^{9}$, that is a team with less than about one part in 7,000 of the traffic. A model shared by tens of thousands of teams should not carry any one team’s lessons, even at the dense rate. A separate adapter per team avoids the shared charge and keeps the write cost of §1.

## 3. Carrying a concept

A stored fact answers a fixed cue. To use a concept, a model must recognize instances in wording it has not seen and apply the concept in each. Nothing we know of measures the parameters this takes. Three considerations suggest it is far more than the fact rate.

- **Recognition multiplies associations.** If the model must respond to $r$ distinct kinds of cue and stores each separately, the cost is $r$ times the fact rate. Generalization reduces $r$. We do not know by how much.
- **Engineered skills are large.** Low-rank adapters that teach a model a new skill typically hold $10^{6}$ to $10^{7}$ parameters (*unverified, order of magnitude*). Adapters are not minimal, so this is an upper estimate. At $k=10^{7}$ and $t=700$, $N^{*}=Pt/k=7\times10^{5}$ tokens. Carrying such a concept then costs as much as reading its note once every 700,000 tokens.
- **Dense packing depends on rare activation.** Features can share dimensions when few are active at once (*unverified:* Elhage et al., “Toy Models of Superposition”). Packing more of them raises interference among all of them. A concept that must be active often needs capacity of its own.

Between the fact rate ($k\approx10^{3}$) and the adapter estimate ($k\approx10^{7}$), $N^{*}$ moves from billions of tokens to under a million. **The argument that weights are an expensive place for concepts depends on where real concepts fall in that range.**

### A measurement that would narrow it

Take a concept stated in a note. Find the smallest adapter with which the model applies the concept to fresh cases as reliably as it does with the note in context. That gives $k$ for one concept. Repeat across concepts of different kinds, and record how reliability falls as the adapter shrinks. The exposures needed give $E$ for §1 at the same time.

## 4. What forgetting costs

A model of fixed size that is already full cannot add a lesson without displacing something. The cost then appears as errors elsewhere, not as arithmetic per token. Two options remain, and each has a price.

- **Grow the model.** Every later token pays for the added parameters. This is the charge in §2 and §3.
- **Forget.** Choosing what to give up needs a record of what is used, and weights offer no way to delete one item. The loss is found only by testing for it, which is the broad check that makes weight updates costly.

A note that is no longer read costs storage and nothing else. It can be deleted, and the deletion can be reversed.

## What this changes in the workshop

- The carrying cost alone does not show that knowledge should leave the weights. The earlier paragraph in the main draft overstated it for facts.
- The write cost in §1 gives the break-even $n_0$ a first-principles estimate: about three times the exposures training needs.
- Locality in §2 gives a second reason for most lessons to stay outside a shared model: few teams, not few uses.
- The operator’s conjecture that usable knowledge compresses poorly is the open quantity. §3 says what to measure.

## Sources to ingest before extraction

- Allen-Zhu and Li, *Physics of Language Models: Part 3.3, Knowledge Capacity Scaling Laws*, arXiv 2404.05405. For bits per parameter and exposures.
- Morris et al., *How much do language models memorize?*, arXiv 2505.24832. For a second capacity estimate.
- Elhage et al., *Toy Models of Superposition*. For the dependence of packing on sparse activation.
- A source for typical adapter sizes and what they teach.
