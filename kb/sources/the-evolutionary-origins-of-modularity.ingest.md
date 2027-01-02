---
description: "Cheaper wiring favored modularity under a fixed goal. Faster rule replacement combined inherited networks with continuing cost selection and did not test preservation."
source: https://arxiv.org/abs/1207.2743
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
doi: "10.1098/rspb.2012.2863"
genre: scientific-paper
snapshot_sha256: 585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [neuroevolution, connection cost, functional modularity, modularly varying goals]
tags: [learning-theory]
learning_claims: true
---

# Ingest: The evolutionary origins of modularity

## Classification

Jeff Clune, Jean-Baptiste Mouret and Hod Lipson report [replicated computational evolution experiments](https://arxiv.org/abs/1207.2743) in Proceedings of the Royal Society B (2013). They manipulate selection pressures in simulated networks.

## Summary

Why would modules evolve before their value for future adaptation becomes apparent? Clune and colleagues evolved layered feed-forward networks to detect objects on both halves of an eight-pixel retina. With this goal held constant, networks selected for accuracy and cheaper wiring were more strongly clustered than those selected for accuracy alone. Both length and connection-count penalties produced higher modularity than either accuracy alone or accuracy plus a random objective (Fig. 6). Some networks developed separate detectors for the two halves without direct reward. The authors then switched the rule combining the same detections, starting each population from a perfect solution and keeping its original selection criteria. From both halves (AND) to either half (OR), the median time to perfect accuracy was 3 generations with wiring costs versus 65 with accuracy alone. In the reverse experiment the medians were 12 versus 222.5 generations.

## Contribution assessment (our opinion)

The main advance over the changing-environment account tested here is showing how a present cost can favor modularity without any prior task switches. The controls make wiring cost a credible explanation in this model without singling out physical length. Across the fixed and varying environments (snapshot required), the authors report higher modularity when they combined wiring costs and varying goals than with either alone (§2, Fig. 4b, solid versus dotted green and solid blue curves). That suggests the mechanisms can coexist, though their importance in living systems remains open.

## Quotes

> performance alone (PA) to one based on two objectives: maximizing performance and minimizing connection costs (P&CC).
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — Experimental design

> Networks evolve to answer whether an object is present on both the left and right sides of the retina (the L-AND-R environment) or whether an object is displayed on either side (the L-OR-R environment).
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — Retina task

> Pairs of perfect sub-solution nodes—whose outputs perfectly answer the left and right subproblems—occur in 39 per cent of P&CC trials and 0 per cent of PA trials
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — Results, Fig. 2

> To obtain 50 trials that each had a perfectly performing network in L-AND-R and L-OR-R, respectively, took 110 and 116 trials for P&CC and 320 and 364 trials for PA. One thousand clones of each of these networks then evolved in the alternate environment until performance was perfect or 5000 generations passed.
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — §4e

> The presence (P&CC) or absence (PA) of a connection cost remained after the environmental change. We performed 50 replicate experiments for each transferred network.
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — Results, Fig. 4a

> In both experiments, P&CC networks exhibit greater evolvability than PA by requiring fewer generations to adapt to the new environment (figure 4a, L-AND-R ! L-OR-R: 3.0[2.0, 5.0] versus 65[62, 69]
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — Results, Fig. 4a

> For each statistic, we report the median +95% bootstrapped confidence intervals of the median
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — Methods

> After 25 000 generations in an unchanging environment (L-AND-R), treatments selected to maximize performance and minimize connection costs (P&CC) produce significantly more modular networks than treatments maximizing performance alone (PA)
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — §2, main comparison

> we divide networks into two modules by selecting the division that maximizes Q and colour nodes in each partition differently. Left –right decomposition is visually apparent in most P&CC trials and absent in PA trials (figure 2e,f ). Functional modularity can be quantified by identifying whether left and right inputs are in different partitions, which occurs in 56 per cent of P&CC trials and never with PA
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — §2, two-way split

> L-OR-R ! L-AND-R: 12.0[7.0, 21.0] versus 222.5[175.0, 290.0]
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — §2, reverse transfer

> Performance (a) and modularity (b) are significantly higher ( p, 0.0001) either with a cost function based on the length (P&CC) or number (P&CC-NC) of connections versus performance alone (PA) or performance and a random objective (P&RO).
> --- `kb/sources/.snapshots/the-evolutionary-origins-of-modularity.md` @ `sha256:585a0f5daaba87f4366a524a2103f8fb599db035123bc7469585452719ce984a` — Fig. 6

## Connections Found

The paper gives [localized retention under sparse change](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md) a case where boundaries matching a later change can emerge before that change occurs. The switch leaves the two detection problems intact and changes only the decision rule. It tests speed of replacement under continued selection, not how many earlier behaviors need checking after an addition.

## Learning Claims (our opinion)

The population adapts across generations. The selection procedure (snapshot required) scores accuracy on all 256 retina patterns (§1, Fig. 2a and accompanying text). For the default wiring cost, the authors optimize node positions to minimize the sum of squared connection lengths (§§1 and 4c). Each comparison in the cost treatment has a 25% chance of taking this second objective into account (§§1 and 4h). Offspring inherit networks with random changes to connections, weights and biases (§4i). Inherited changes that alter later answers constitute [population-level learning](../theory/definitions/generate-and-test-learning.md). Clones of perfect networks carry those changes into the transfer runs. Faster recovery of perfect accuracy is an improvement for the combined regime of inheritance and continued selection. It does not show which detectors survived the switch.

Under the [theory builder criteria](../theory/definitions/theory-builder.md), identifying a node that matches a detector’s truth table does not show that the learner states and acts on a rule. It does not even establish that the final decision relies on that node. Whole-network scores give no reason to revise a particular detector. Selected networks seed the next generation, but no stated criticism guides that round.

## Extractable Value

1. **Separate inherited organization from continuing incentives.** To test whether earlier KB work makes additions cheaper, give equally competent starting procedures the same revision rules and budget during extension. Otherwise an advantage could come from how revisions are selected now rather than what earlier work left behind. [experiment]
2. **Check the proposed boundary against the work it separates.** Under the fixed AND goal, the two-way partition with the highest graph modularity score (Q) separated left and right inputs in 56% of cost trials. Pairs of nodes answering the two subproblems perfectly appeared in 39% of cost trials versus none under accuracy alone. Even if every perfect pair occurred in a split network, some splits lacked perfect pairs. The KB analogy is to test intermediate answers directly rather than infer them from links between files. [quick-win]

## Limitations (our opinion)

When exactly one side contains an object, AND and OR demand opposite answers to identical inputs. This illustrates a [limit of the effective update space](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): if a fixed network must give one answer with no task cue, it cannot satisfy both rules. Scoring the replacement rule does not test preservation of the old capability.

Because selection criteria continued across the switch, the comparison cannot isolate what the founders contributed. Even among inherited features, fewer connections to adjust could explain faster adaptation instead of modularity. In the [later hierarchy study](./evolutionary-origins-of-hierarchy.ingest.md), faster adaptation on related Boolean tasks persisted even when selection also discouraged modularity. The paper’s four-pixel task also limits what we can infer from clustering (snapshot required). Wiring costs increased modularity even when the goal was to detect four active pixels anywhere on the retina (§2, Fig. 5a). That result alone does not establish an accuracy gain.

Generations after transfer omit costs on both sides. Finding 50 perfect founders took fewer trials with wiring costs than with accuracy alone (110 versus 320 for AND; 116 versus 364 for OR). But optimizing node placement adds work per candidate. The timing comparison does not settle total computational cost.

## Recommended Next Action

Propose a controlled extension test for [localized retention](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md). Compare KB procedures that separate detection from decision with ones that intertwine them. Match initial accuracy and the total amount of material in each starting procedure, including duplicated rules. Under the same revision criteria, add a second selectable way to combine the same detections. Measure editing effort and the cost of checking each mode separately until both pass.
