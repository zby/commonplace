---
type: types/note.md
description: "Standing query on whether proposal-selection loops over natural-language and formal-symbolic artifacts around fixed model weights can originate needed new concepts and abstractions, or hit a ceiling requiring weight updates."
traits: [has-external-sources]
tags: [learning-theory, continual-learning, discovery]
---

# Can fixed-weight systems form new concepts in localized forms?

## Stakes

Even if recognizing when an existing concept applies and applying it in context were costless and infallible — removing [the recurring use-time cost case for continued weight updates](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — an open-ended learner with fixed model weights would still stall if new concepts and abstractions could only be formed by updating `distributed-parametric` weights.

Richard Sutton and Khurram Javed frame concept and abstraction formation as a central reason to keep updating weights after deployment: "Well, so think of all the structuring and generation of new concepts that went into creating the large language models. All that is the weight learning. And you want to be able to continue doing that." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim) They connect that capability directly to world modeling and planning: "there’s no instances of learning the model and then planning with the model in our field." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim) — "At least not with self-discovered abstractions." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim)

This query asks how far search, criticism, and retention in [localized forms](../definitions/representational-form.md#applying-the-labels) (`natural-language` claims and instructions paired with `formal-symbolic` code, schemas, and checks) around fixed weights can originate new concepts, and where weight plasticity becomes necessary. It stays open while fixed-weight loops lack clean demonstrations of autonomous concept origination outside human-framed search skeletons or human-assisted inquiry.

## Current answer

[Search with a good oracle reaches any concept without gradient descent](../search-with-a-good-oracle-reaches-any-concept-without-gradient-descent.md) argues that every concept with a finite encoding is reachable given a good oracle. The system is composed: a search process and an oracle that judges candidate concepts, with nothing trained by gradient descent during the search. The base argument needs no LLM. LLMs enter as a candidate for the oracle and as a guide for the search. Fair enumeration produces the encoding, and a good oracle selects it. That note says what a good oracle is, answers the objections raised so far and gives no estimate of cost. It claims that the concept is reached, not that the system then uses it.

The argument is wider than this question. It covers concepts held as parameters as well as those in localized forms. For localized forms alone, it covers only concepts that have a localized statement. It does not show that every needed concept has one. For large networks, exhaustive search over parameter settings is impractical. This question is about the localized kind, where a candidate can be read and criticized and an LLM's guidance has something to work on.

[Arguments that LLMs cannot form new concepts are about the model alone](../arguments-that-llms-cannot-form-new-concepts-are-about-the-model-alone.md) replies to the manifold and interpolation arguments: they bound what a model generates, not what a system containing it can reach.

The base argument leaves two questions about LLMs. A third question is whether a needed concept has a localized statement that the fixed-weight system can use; it is held under [Further open items](#further-open-items). Whether an LLM is a good oracle is not only practical: for some concepts no judging procedure built on a pretrained model may accept the right candidate. Whether an LLM makes the search fast enough is a question of cost.

Three further pieces bear on how the system could form a concept, without settling the ceiling.

- **Search over localized forms vs. fixed formal grammars.** [The Bitter Lesson selects production methods, not representational forms](../the-bitter-lesson-selects-production-methods-not-representational.md) separates compute-driven search and selection from whether the retained product is weights, prose, or code. However, [learning inside a fixed decomposition inherits its mistakes](../learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): searching inside a pre-declared symbolic grammar selects among expressions that grammar already admits rather than inventing distinctions outside it.
- **Natural language as a pre-formal prototype stage.** [Improvements outside the admitted formal language need a pre-formal stage somewhere](../unformalized-improvements-need-a-pre-formal-stage-in-the-loop.md) argues that natural language can state, criticize, and revise candidate distinctions before any formal schema admits them. Once a distinction stabilizes, naming it can [amortize later recognition of shared structure](../recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) and [codification](../definitions/codification.md) can turn formalizable parts into mechanical rules or checks.
- **Compositional uptake is not origination.** Suppose a fixed-weight agent can apply a novel definition supplied in context when the definition composes primitives it already has. Following an authored definition demonstrates compositional uptake; it does not show that an autonomous fixed-weight loop will notice the shared structure across episodes and coin the concept on its own.

## Unsettled

The base argument leaves two questions about LLMs: what they can judge and how much they can speed up search. Tests can answer them for a named procedure and class of concepts. A claim that no judging procedure would work also needs an argument.

### Is an LLM a good oracle for new concepts?

Can an LLM whose weights are not trained during the search tell a valuable new concept from a plausible one when nobody has supplied the answer? This is judging a proposal. It differs from recognizing when an existing concept applies, which [the cost case for continued weight updates](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) treats. For natural-language synthesis, the working diagnosis in this KB is that [generating candidates is easy and evaluating them is the hard part](../automated-synthesis-is-missing-good-oracles.md), though formal checks can make verification cheap where a formal oracle applies. In the KB's terms the question is about the oracle's [domain](../warranted-autonomy-is-bounded-by-oracle-domain.md): the range of candidates its discrimination suffices to warrant. Unlimited search range does not widen it.

The reasons the question is open, each with what it gets right, the reply and what stays open:

**"The same model proposes and judges. The system will find only what its priors already favor."**
Right: this can be a hard limit and not only a slow search. Search by another process removes the model's priors from generation, but not from judgment. If the oracle rejects the right concept every time it is shown, no budget reaches it. [Checks that share one model's bias converge on the bias](../error-correction-works-above-chance-oracles-with-decorrelated-checks.md), and [a judge that holds the field's prior cannot tell an original claim from a wrong one](../reviewers-share-the-fields-prior-so-interpret-findings-by-stance.md). Reply: the judgment is not fixed by the weights alone. New observations, retained criticism and checks change what the system accepts, and a candidate can be developed or tested before it is judged. Open: whether that is enough.

**"An LLM can judge as good only what resembles its training data."**
Right: this is what survives of the arguments that a model only interpolates or recombines, once [they are seen to be about the model alone](../arguments-that-llms-cannot-form-new-concepts-are-about-the-model-alone.md). Reply: no argument settles it. It can be tested: put before the model a concept that appeared after its training, among rivals, and see whether it selects it. The operator's [DayDreaming](https://github.com/zby/DayDreamingDayDreaming) project shares the structure of generating combinations and having LLMs judge them; this KB holds no record of its protocol or results, so it is not cited as such a test. Open: what such tests show, and whether a concept that postdates training is new enough to stand for the concepts that matter.

**"The judge already contains the answer. The search is theater."**
Right: an oracle that holds the target supplies the knowledge the search is supposed to produce. Reply: a good oracle is defined as working without an answer key on targets it was not given. Open: how to show, for a pretrained model, that a concept it accepts was not already present in its training.

**"Demonstrations rediscover a known answer. They show nothing about discovery."**
Right: [a test against a known target shows that the target is reachable, not that the system would have selected it prospectively](../known-target-discovery-benchmarks-show-reachability-not-discovery.md). Reply: what matters is who holds the answer. A target held by the evaluator and withheld from the system can test selection among candidates if the system's own judge must choose among rivals before the evaluator compares the choice with the target. It still does not test which problems the system would pursue. Open: how LLM judges perform on tests where the target is withheld from them.

**"A concept can be judged only by a system that already has its prerequisites."**
Right: if the oracle can understand B only after the system has A, and B is shown first and never again, a single pass fails. Reply: rejected and pending candidates get a fresh trial when the evidence or accepted concepts change. Open: what it costs to revisit candidates as the set of accepted concepts grows.

**"The available evidence cannot tell rival concepts apart."**
Right: if two environments give the same result for every permitted probe and need opposite decisions later, no judge using those results selects correctly in both. Reply: a learner that updates weights on the same evidence faces this too. Open: whether a system without weight learning chooses informative probes as well as a weight learner does.

Occasional success says little about reliability. Tests should report both how often good candidates are rejected and how many poor ones survive among very many.

### Does an LLM make the search fast enough?

Can an LLM's judgment of where new concepts are likely make the search fast enough to matter, without closing off the lines it disfavors? Guidance keeps reachability as long as at least one acceptable statement of each concept still gets a trial after finitely many steps. If a model proposes only what lies near its training data, its guidance may give no help with distant concepts. That is a risk, not a deduction: nearby proposals do not guarantee a useful ordering, and distant concepts may be reached through intermediate steps. One way to preserve coverage is to reserve trials for fair enumeration. How many to reserve is part of the question.

Two tests, for two different things:

- **Speed.** Compare guided and unguided search with the same judge and the same budget, and count successes that are verified independently of that judge.
- **Missed opportunities.** Reserve some trials for randomly sampled candidates that the judge rejected, and others for candidates from outside the guide's proposals, develop them further, and compare the results with favored candidates at equal total cost. Score both groups by outcomes that do not depend on the same judge, where such outcomes exist; a biased judge scoring both would miss every valuable rejection. This tests whether the guide or the judge closes off valuable lines. It does not measure speed.

### Further open items

- **Expressive and evaluative span of pretrained primitives.** Which needed abstractions in software, research, and system operation can be constructed by recombining a frozen base model's linguistic and formal repertoire, and which domains (such as dense sub-symbolic regularities or unfamiliar formalisms where intermediate candidates look unpromising to pretrained priors) require weight updates to form usable internal features?
- **Originating concepts without human problem framing.** Six reported self-improvement paths leave consequential parts of the method, including objectives or evaluators in most of them, outside what the system can revise ([six reported self-improvement paths expose bounded redesign surfaces](../evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md)), while human-assisted KB loops still rely on an operator to decide [what is worth understanding next](./what-gaps-remain-in-our-learning-loop.md). What selection signal warrants keeping an unfamiliar distinction that initially lengthens an account before its downstream reach appears?
- **Separating formation ceilings from delivery and context ceilings.** When a fixed-weight system fails to develop a unifying abstraction across many runs, what diagnostic test separates an inability to form the concept in localized artifacts from retrieval misses, context interference, or premature commitment to an earlier framing?

---

Relevant Notes:

- [Search with a good oracle reaches any concept without gradient descent](../search-with-a-good-oracle-reaches-any-concept-without-gradient-descent.md) — grounds: argues the in-principle answer and replies to the common objections, leaving the two research questions held here
- [One case for continued weight updates rests on the recurring cost of using retained experience](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — contrasts: isolates the recurring per-decision cost of recognizing and applying existing concepts from this open question of originating new ones
- [The Bitter Lesson selects production methods, not representational forms](../the-bitter-lesson-selects-production-methods-not-representational.md) — grounds: separates compute-driven search and selection from whether the retained product is weights, prose, or code
- [Improvements outside the admitted formal language need a pre-formal stage somewhere](../unformalized-improvements-need-a-pre-formal-stage-in-the-loop.md) — grounds: explains how natural-language prototyping states and criticizes candidate distinctions outside a loop's current formal vocabulary
- [Learning inside a fixed decomposition inherits its mistakes](../learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) — grounds: bounds purely formal localized search when the required distinction lies outside the admitted representation
- [Automated synthesis is missing good oracles](../automated-synthesis-is-missing-good-oracles.md) — grounds: locates the difficulty of producing new connections in evaluating candidates, not in generating them
- [What gaps remain in our learning loop?](./what-gaps-remain-in-our-learning-loop.md) — contrasts: tracks the broader autonomy gaps in fixed-weight proposal-selection loops, including originating new inquiry when nothing has failed
- [Representational form](../definitions/representational-form.md) — defined-in: defines distributed-parametric and localized forms on the consumption path
