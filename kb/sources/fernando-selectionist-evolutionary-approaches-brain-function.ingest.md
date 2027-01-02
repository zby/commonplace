---
description: "Fernando, Szathmáry and Husbands separate Price-style selection from Darwinian search with copying between candidates, and report one robot-controller task where copying beat hill-climbers at equal evaluation count"
source: https://users.sussex.ac.uk/~philh/pubs/fncom-Fernandoetal2012.pdf
captured: "2026-12-15"
capture: pdftotext
capture_scope: full-source
doi: "10.3389/fncom.2012.00024"
genre: scientific-paper
snapshot_sha256: 78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443
ingested: "2026-12-15"
learning_claims: true
type: types/ingest-report.md
tags: [learning-theory, self-improving-systems, improvement-loop]
domains: [price-equation, units-of-evolution, hill-climbing, population-search]
---

# Ingest: Selectionist and evolutionary approaches to brain function: a critical appraisal

## Classification

A peer-reviewed "Hypothesis and Theory" article in Frontiers in Computational Neuroscience (2012). Most of it is conceptual argument and literature review. It also contains one original computational comparison of search algorithms and an appendix with a simulation of a proposed copying mechanism.
Author: Chrisantha Fernando (Queen Mary, Sussex), Eörs Szathmáry (Eötvös University; co-author with Maynard Smith of the major-transitions work the paper cites) and Phil Husbands (Sussex; co-developer of the GasNet controllers used in the experiment). The authors are the proponents of the neuronal replicator hypothesis that the paper argues for, and the experiment uses their own task, encoding and evolutionary algorithm.

## Summary

The paper asks which brain theories called "Darwinian" deserve the name. It distinguishes two senses of selection. In Price's sense, selection is any process in which the amounts of entities in a later set covary with a property of the entities; nothing has to reproduce. In Maynard Smith's sense, natural selection needs units of evolution: entities that multiply, inherit and vary, so that information is copied from one unit to another. Edelman's neuronal group selection, Changeux's synaptic selection, Seung's hedonistic synapse and standard reinforcement learning satisfy Price's sense only. The authors show that Hebbian (Oja) learning, reinforcement learning and Bayesian updating share the form of replicator equations, and they insist that this formal match does not make a process an evolutionary algorithm. They then classify generate-and-test search into four classes: solitary search, independent parallel search, parallel search with competition for evaluations, and parallel search with competition plus information transfer between units. They argue the last class searches sparsely sampled spaces better. Their support is in vitro molecular evolution and one evolutionary-robotics task, with a fixed encoding, mutation operators and fitness function, in which mutation-only evolutionary algorithms reached perfect or near-perfect fitness while hill-climbing variants given the same 8 million evaluations did not. The final sections sketch candidate neuronal replication mechanisms and state that their existence is an open empirical question.

## Contribution assessment (our opinion)

The problem is real: "selection" was used for decades in neuroscience without a shared account of what it commits a theory to, and the Crick, Michod and Edelman disagreement the paper opens with shows the cost. The paper's main contribution, as far as we can judge, is the conceptual separation itself: Price's covariance formulation covers all the reviewed theories and is deliberately non-algorithmic, while the units-of-evolution formulation prescribes operations and so can be compared with other search algorithms. That separation is clear, uses established evolutionary theory, and turns a naming dispute into a question about search mechanisms that can be tested. We guess this is the durable part. The claim that replication gives an algorithmic advantage is less well supported. The paper offers one author-run task chosen for its difficulty and admits the advantage has no accepted explanation. The neuronal replicator hypothesis is presented as toy models with circumstantial evidence, and the authors list its refutation ("nothing beyond the synapse level undergoes Darwinian evolution") as a possible outcome, which is to their credit. We cannot assess priority for the Price versus units-of-evolution framing from this capture; the paper cites earlier work by the same authors and by Van Belle for parts of it.

## Quotes

> Except for the last two, the proposed mechanisms are selectionist but
> not truly Darwinian, because no replicators with information transfer to copies and hereditary variation can be identiﬁed in them. All of them ﬁt, however, a generalized selectionist
> framework conforming to the picture of Price’s covariance formulation, which deliberately
> was not speciﬁc even to selection in biology, and therefore does not imply an algorithmic
> picture of biological evolution. Bayesian models and reinforcement learning are formally
> in agreement with selection dynamics.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — abstract

> If it is possible to describe a trait (e.g., activation of a neuronal
> group) and the covariance between that trait and its probability
> of it occurring again in the future, then Price’s equation applies.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Some issues with “Neural Darwinism”", Price-equation discussion

> Note that there is no reference to
> reproduction here, except through implication by the term “ﬁtness” that is not necessarily reproductive ﬁtness in general.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Some issues with “Neural Darwinism”", Price-equation discussion, after Eq. 1

> Clearly, Price’s approach
> does not give an algorithmic view of evolution. Price’s equation is
> dynamically insufﬁcient. It is a very high level (a computational
> level) description of how frequencies of traits should change as
> a function of covariance between traits and their probability of
> transmission, and other transmission bias effects that alter traits.
> It does not constrain the dynamical equations that should determine transmission from one generation to another, i.e., it is not
> an algorithmic description.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Some issues with “Neural Darwinism”", Price-equation discussion

> In fact, Price’s aim was to have an entirely general, nonalgorithmic approach to selection. This has its pros and cons. In
> a paper published well after his death, Price (1995) writes: “Two
> different main concepts of selection are employed in science. . .
> Historically and etymologically, the meaning select (from seaside + legere to gather or collect) was to pick out a subset from
> a set according to a criterion of preference or excellence. This we
> will call subset selection. . . Darwin introduced a new meaning
> (as Wallace, 1916, pointed out to him), for offspring are not subsets of parents but new entities, and Darwinian NS. . . does not
> involve intelligent agents who pick out. . .
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Some issues with “Neural Darwinism”", Price-equation discussion, quoting Price (1995)

> Whereas Eq. 3 is a Bayesian calculation, Eq. 4 is not an evolutionary calculation, it is a model of a
> population doing, potentially, an evolutionary calculation.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Darwinian and Bayesian dynamics"

> This is by deﬁnition a selectionist view in terms of Price,
> and arguably there are units of selection at the synapse level, but no
> units of evolution, since “mutation” in a sense of an evolutionary
> algorithm does not play a role in this elegant formulation. There
> is selection from a given stock, exactly as in many other models we
> have seen so far, but there is no generation and testing of novelty.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Reinforcement learning", on the covariance rule

> Hill-climbing is an
> example of a solitary search algorithm in which a variant of the
> unit (candidate solution) is produced and tested at each “generation.” If the offspring solution’s quality exceeds that of its parent,
> then the offspring replaces the parent. If it does not, then the offspring is destroyed and the parent produces another correlated
> offspring. Such an algorithm can get stuck on local optima and
> does not require replicators for its implementation.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Comparing hill-climbing and evolutionary search", solitary search

> Do such systems of parallel search with competition between
> synaptic slots exhibit NS? Not according to the deﬁnition of JMS
> because there is no replicator; there is no copying of solutions
> from one robot to another robot, there is no information that is
> transmitted between synapses. Resources are simply redistributed
> between synapses (i.e., synapses are strengthened or weakened in
> the same way that the stationary robots increase or decrease their
> exploitation of their current location). Notice, there is no transmission of information between robots (e.g., by recruitment) in
> this kind of search. Similarly there is no information transfer
> between synapses in synaptic selectionism. Synaptic selectionism is selection in the Price sense, but not in the JMS sense.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Comparing hill-climbing and evolutionary search", third class of Table 1

> In this
> case we allow not only the competition of slots for generate-andtest cycles, but we allow slots to pass information (traits/responses)
> between each other. Returning to the robot analogy, those robots
> at the higher altitudes can recruit robots from lower altitudes to
> come and join them. This is equivalent to replication of robot locations. The currently best location can be copied to other slots.
> There is transmission of information between slots.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Comparing hill-climbing and evolutionary search", final column of Table 1

> Whilst we
> do not claim to be able to fully explain why NS works better
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Comparing hill-climbing and evolutionary search"; sentence continues after a page break

> than a population of independent hill-climbers balanced for the
> number of solution evaluations (no-one has yet fully explained
> this) we show that in a representative real-world problem, it does
> signiﬁcantly outperform the independent hill-climbers.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Comparing hill-climbing and evolutionary search"; continuation after the page break

> It states that the change in some average trait z is proportional to
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Some issues with “Neural Darwinism”", sentence introducing Eq. 1; continues after a page header

> the covariance between that trait zi and its relative ﬁtness wi in the
> population and other transmission biases E (e.g., due to mutation,
> or externally imposed instructed changes). . .
> wΔz = cov (wi , zi ) + E (wi Δzi )
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Some issues with “Neural Darwinism”", continuation and Eq. 1

> Let H 1 , H 2 . . ., Hn be a collection
> of hypotheses; then according to Bayes’ theorem:
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Darwinian and Bayesian dynamics", introducing Eq. 3

> Compare this with the discrete-time replicator
> equation:
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Darwinian and Bayesian dynamics", introducing Eq. 4

> Börgers and Sarin (1997) pioneered a formal link
> between replicator dynamics and reinforcement learning. It could
> be shown that in the continuous-time limit the dynamics can
> be approximated by a deterministic replicator equation, formally
> describing the dynamics of a reinforcement learner.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Reinforcement learning"

> The most exciting latest development is due to Loewenstein
> (2011) who shows that if reinforcement follows a synaptic rule
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Reinforcement learning"; sentence continues in the other column

> that establishes a covariance between reward and neural activity,
> the dynamics follows a replicator equation, irrespective of the ﬁne
> details of the model.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Reinforcement learning"; continuation of the Loewenstein sentence, placed earlier in the capture by column order

> E[R] is the average return; and the form is that of a continuoustime replicator equation. Probabilities depend on the synaptic
> weight vector W(t ), i.e.,
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Reinforcement learning", after Eq. 5

> We have argued informally above that in some cases Darwinian
> NS is superior compared to other stochastic search algorithms that
> satisfy the Price equation but do not contain units of evolution.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Comparing hill-climbing and evolutionary search", opening sentence

> Here we should mention Van Belle’s (1997) criticism
> of Neural Darwinism which makes a subtle point about stochastic
> search. He points out that replication (units of evolution) permits
> unmutated parental solutions to persist whilst mutated offspring
> solutions are generated and tested. If the variant is maladapted,
> the original is not lost. He claims that such replicators are missing
> in Neural Darwinism. He demonstrates through a variant of Edelman’s Darwin I simulation that if neuronal groups change without
> the capacity to revert to their previous form that they cannot even
> be properly described as undertaking hill-climbing because they
> cannot revert to the state they were in before taking the unsuccessful exploration step. However, Boltzmann networks (Duda et al.,
> 2001) and other stochastic search processes such as Izhikevich’s
> (2007) dopamine stabilized reinforcement learning networks and
> Seung’s (2003) stochastic synapses show that even without explicit
> memory of previous conﬁgurations that optimization is possible.
> --- `kb/sources/.snapshots/fernando-selectionist-evolutionary-approaches-brain-function.md` @ `sha256:78792a076c5d7b74c074e20bc7b1a81708f59a577c79ff848e22d7cf30efe443` — section "Comparing hill-climbing and evolutionary search", Van Belle and the authors' reply

## Connections Found

For this KB the source is a counterpoint on vocabulary and a narrow piece of evidence on the search function. It uses "selection" for a wider class than Commonplace's generate-and-test learning covers, and it supplies a classification of search that the KB's account of improvement loops does not contain.

The vocabulary point is the firmest. [Generate-and-test learning](../theory/definitions/generate-and-test-learning.md) requires a proposed change that an evaluation can reject, and it places gradient steps and other direct updates outside. Price's selection, as the paper uses it, requires only covariance between a trait and its later amount, so it covers synaptic strengthening, Hebbian learning and reinforcement-learning updates. The paper's own narrower term, Darwinian, does not match the KB's term either: it turns on copying between units, not on rejection. The two classifications cross-cut (see Learning Claims).

The search point bears on [the generate-and-test learning loop note](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md), which holds that search range and evaluation strength are independent limits. In the paper's robot experiment every method used the same fitness function and the same mutation operators, and only the population dynamics differed. The outcomes differed sharply. Within that fixed encoding and operator set, this is evidence that how candidates are held and redistributed changes what search reaches when evaluation is held constant. It is one task run by the authors.

Three existing ingests describe the agent-side version of the mechanisms the paper classifies. The Darwin Gödel Machine keeps an archive so that a poor child does not displace its parent; the paper cites Van Belle for the same property of replicators. FunSearch samples retained programs into later prompts, which is one form of information transfer between candidates. Ashby's Homeostat is a solitary search without reversion, the class the paper's Table 1 puts in its first column.

- [Selectionist and evolutionary approaches to brain function: a critical appraisal](https://users.sussex.ac.uk/~philh/pubs/fncom-Fernandoetal2012.pdf) — derived-from: Frontiers in Computational Neuroscience 6:24 (2012), author-hosted PDF
- [Generate-and-test learning](../theory/definitions/generate-and-test-learning.md) — compares-with: what "selection" requires and what the KB's term requires; Price's covariance sense includes direct updates, which generate-and-test learning excludes
- [Generate-and-test learning requires search, evaluation, and operative retention](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md) — is-evidence-for: with evaluation and mutation operators fixed, search with replication reached candidates that hill-climbers did not, on one author-run task
- [Generate-and-test learning needs only a local comparison](../theory/generate-and-test-learning-needs-only-a-local-comparison.md) — compares-with: what a selecting learner compares; competition among slots uses only relative payoff, and copying a winner to other slots is a further operation that a comparison does not supply
- [Ingest: Design for a Brain (1960)](./ashby-design-for-a-brain-1960.ingest.md) — compares-with: solitary trial-and-retain search versus population search; Table 1 names the class the Homeostat belongs to
- [Ingest: Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](./darwin-godel-machine-open-ended-evolution-self-improving-agents.ingest.md) — compares-with: parent persistence during exploration, stated for agent archives there and for replicators here
- [Ingest: Mathematical discoveries from program search with large language models](./mathematical-discoveries-program-search-large-language-models.ingest.md) — compares-with: how accepted candidates re-enter search; sampling retained programs into prompts versus copying a unit's configuration to other slots

## Learning Claims (our opinion)

**The source's mechanism.** The paper treats learning as search and sorts search processes by what the candidate-holding units can do. Its Table 1 has four classes. A solitary searcher holds one candidate and tests one variant at a time (hill-climbing, simulated annealing). Independent parallel searchers do the same many times over. Competing parallel searchers also direct more evaluations to the currently better candidates, but no searcher passes anything to another; the paper puts reinforcement learning, synaptic selectionism and Edelman's theory here. In the fourth class a good candidate's configuration is copied into other slots, so the whole population can move to the best region found and continue from there. Only the fourth class has units of evolution. The paper adds, citing Van Belle, that replication keeps the unmutated parent while the mutant is tested, so a bad variant does not destroy what it varied.

**Two senses of selection, and our term uses a third criterion.** Price selection is a description of outcomes: amounts covary with a trait. It says nothing about how the change is produced, and the paper calls it non-algorithmic for that reason. Commonplace's generate-and-test learning loop specifies a mechanism: a proposed change can be rejected after evaluation, and accepted changes affect later work. Maynard Smith's natural selection is a different statement about mechanism: units multiply with heredity and variation. These do not nest in one order.

- A hill-climber that keeps an offspring only if it is better is generate-and-test learning in our sense (one fixed measure, rejection is its own event). The paper classes it as non-Darwinian solitary search.
- A reinforcement-learning or Hebbian update is selection in Price's sense. In our terms it is a direct update, outside generate-and-test learning.
- A mutation-only evolutionary algorithm is inside both our term and the paper's Darwinian class.

So our definition splits on reject-capable evaluation, and the paper splits on information transfer between candidates. Neither axis is derivable from the other. This is our reading; the paper does not discuss proposal-and-rejection as a criterion. It comes closest in its treatment of Van Belle, who argued that neuronal groups which cannot revert after a failed step are not even hill-climbing. The authors reply that stochastic processes without memory of earlier configurations can still optimize. That exchange matches the KB's existing boundary between gated selection and direct viability-driven change, as drawn for Ashby's Homeostat.

**Formal equivalence is not shared mechanism.** The paper shows that the Oja rule maps onto a case of the Eigen equation, that Bayesian updating has the form of the discrete replicator equation, and that a covariance-based reinforcement rule yields the continuous replicator equation. It then states the limit of these results itself: the replicator equation models a population that may be doing an evolutionary computation, and solving it replicates nothing. We take this as support, at the strength of a careful conceptual argument, for keeping our process-based definitions. Two learners whose aggregate dynamics have the same form can differ in whether anything is proposed, rejected or copied.

**Theory-builder conditions, for the Darwinian search the paper advocates.**

- Localized content: not met in our sense. Candidates are separate, identifiable configurations (a genotype, a connectivity pattern), but no unit states anything. This is the black-box optimization case in the definition's exclusions.
- Consumption: candidates determine behaviour, as a controller or a circuit does. They do not guide action through what they say, because they say nothing. Met only in the weaker operative sense.
- Content-directed criticism: not met. The only evaluation is a scalar fitness or reward. No stated reason bears on any part of a candidate.
- Iteration: met. The outcome of each round of selection is kept in the population and shapes the next round. Persistence is within one run of the search; the paper says nothing about carrying results across runs or problems.

The paper's systems are therefore outside the theory-builder definition, and nothing in the paper claims otherwise. That does not make them non-learners.

**Improvement, as a separate judgment.** In the robot experiment the population's fitness rose from a random-start mean of 0.0213 to 1.0 on every run of the distributed evolutionary algorithm, so improvement on the fixed task was observed. The comparison with a matched population of hill-climbers that lacks only replication (0.382 mean) supports attributing the difference to replication plus the resulting diffusion of candidates, on this task. Why it helps is not established; the paper offers several explanations (recruiting all search points to the best region, holding several promising directions at once, smoothing noisy evaluations) and says no one has fully explained it.

**What was fixed outside the search.** The genotype encoding, the mutation operators and the fitness function were the same for every method and were not searched. The result compares search dynamics inside one update space. It is not evidence about that space, and the encoding was one the authors' group had previously found favourable to evolutionary search. The paper mentions, by citation only, that evolving populations can come to produce variation biased toward useful directions when goals share sub-goals (Parter et al.). That would be search improving its own generator. The paper does not test it.

**What this puts in question.** Our account of the generate-and-test learning loop names search, evaluation and retention, and says little about how several retained candidates interact. The paper gives a reason to think this matters: whether an accepted candidate is copied to the other search points is a design choice separate from whether candidates can be rejected. The evidence is one task, so this stays a question for the account, not a correction to it.

## Extractable Value

1. **Information transfer between candidates is an axis separate from reject-capable evaluation.** The KB's definitions classify learners by whether changes can be rejected. The paper classifies them by whether a good candidate is copied to other search points. A hill-climber is inside our term and outside theirs. This gives the KB a named distinction for archive-based and population-based agent systems that it now treats only case by case. High reach as a distinction; the claim that copying pays is supported much more narrowly. [deep-dive]
2. **A map of where "selection" means different things.** Price selection covers direct updates; Commonplace's generate-and-test learning excludes them; Darwinian selection requires replication. Sources from neuroscience, evolutionary computation and reinforcement learning use the first or third sense. Stating the mapping once prevents a reader from citing such a source as evidence about generate-and-test learning. [quick-win]
3. **Formal equivalence of update equations does not settle mechanism class.** The authors show that reinforcement learning and Bayesian updating have replicator form and then deny that this makes them evolutionary algorithms. This is an outside statement of the reasoning behind the KB's process-based definitions, usable where someone argues that gradient or Bayesian updates "are" selection. [just-a-reference]
4. **Search dynamics changed the outcome with evaluation held fixed.** Inside one fixed encoding, mutation operator set and fitness function, and at an equal total of 8 million evaluations, a population with replication reached fitness 1.0 on every run, a matched population without replication reached a mean of 0.382, and restart hill-climbers stayed below 0.3 even at their best. One author-run, noisy, highly neutral task; the result does not compare encodings or operators. [just-a-reference]
5. **Parent persistence as the mechanism shared by replicators and agent archives.** The Van Belle point (a failed mutant does not cost the parent) is the same property the Darwin Gödel Machine ingest records for its archive. Two independent statements of one mechanism make it a candidate for a general statement about backtracking in candidate search. [experiment]
6. **Competition for evaluations without copying is a distinct intermediate design.** The paper's third class directs more evaluations to better candidates while each candidate stays where it is. In the experiment it beat restart hill-climbers and lost to both evolutionary algorithms. For an agent loop this is the option of prioritizing which drafts get further work without letting any draft be forked. Context-bound to the one task. [just-a-reference]

## Limitations (our opinion)

The algorithmic claim rests on one experiment that the authors designed and ran. The task was chosen because it is hard in specific ways (noisy evaluation, high neutrality, few separated high-fitness regions), and the paper itself cites results where hill-climbers match or beat genetic algorithms on smoother landscapes. The result therefore shows that such landscapes exist and that this one is of that kind. It does not show how common they are, in brains or in agent work.

The encoding and operators were fixed and had a history. GasNets were used because earlier work by the same group found them more evolvable. A representation selected over years for evolutionary search may favour it over hill-climbing for reasons the experiment cannot separate. As [learning inside a fixed decomposition](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) puts it, improvement inside a boundary does not test the fixed layer.

The reported statistics are final fitnesses per run, and runs are not the same size across methods. The evolutionary algorithms ran for up to 3000 pseudo-generations, while the restart hill-climbers ran many short climbs. The maximum over all restarts (at most 0.291 for any variant) is the fairer figure for a restart method and is still far below 1.0, so the ranking survives. The matched no-replication population differs from the evolutionary algorithm in two coupled ways: nothing is copied to other slots, and an offspring replaces only its own parent. The paper reports that variants accepting neutral or worse offspring made no significant difference, which reduces but does not remove that coupling. The paper also reports that the two evolutionary algorithms differed significantly from each other, so population structure, and not replication alone, carries part of the effect.

The move from "replication helps this search" to "brains contain replicators" is argued by analogy with molecular evolution and by the plausibility of toy mechanisms. The authors say so and call the question empirical. The neuroscience is from 2012; this ingest does not assess the appendix simulation of the copying mechanism or what later work found.

The transfer to agent systems is ours, not the paper's. Candidates in the paper are evaluated by a scalar and varied by blind mutation. An agent loop that states reasons for a change and directs its next proposal by them is a different kind of searcher, and the paper gives no evidence about whether copying between candidates still pays there.

## Recommended Next Action

Write a `kb/theory/` note, through `cp-skill-write`, that states the three senses of selection (Price covariance, reject-capable selection as in [generate-and-test learning](../theory/definitions/generate-and-test-learning.md), and Darwinian replication) and treats information transfer between candidates as an axis independent of rejection, citing this ingest for the classification and the Darwin Gödel Machine and FunSearch ingests as the agent-side cases, with the advantage of copying held as an open conjecture.
