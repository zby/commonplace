---
description: "Networks selected for cheaper wiring switched between related Boolean tasks in fewer generations. The tests measured replacement speed, not whether an earlier capability survived an addition."
source: https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1004829
captured: "2027-01-01"
capture: lxml-article-text
capture_scope: full-source
doi: "10.1371/journal.pcbi.1004829"
genre: scientific-paper
snapshot_sha256: 546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [neuroevolution, connection cost, functional hierarchy, evolvability]
tags: [learning-theory]
learning_claims: true
---

# Ingest: The Evolutionary Origins of Hierarchy

## Classification

This [2016 PLOS Computational Biology paper](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1004829) reports controlled evolutionary simulations. Henok Mengistu performed the experiments; Mengistu, Joost Huizinga, Jean-Baptiste Mouret and Jeff Clune jointly designed them and analyzed the data.

## Summary

Can hierarchy evolve without a reward for future adaptability? Mengistu and colleagues selected layered feed-forward networks for correct final outputs and behavioral diversity on hierarchical Boolean tasks. Adding a wiring-cost penalty produced more hierarchical networks: nodes differed more in how much of the network they could reach. The networks were also more modular, and the authors could recover more intermediate gate answers from their activations. Final accuracy on the main task was similar with and without the penalty. Starting from perfect solutions, networks selected for cheaper wiring took fewer generations to solve the new task perfectly on each of three switches between tasks sharing some subproblems. The advantage over the original control persisted when selection also discouraged modularity. The tests scored only the new task after each switch.

## Contribution assessment (our opinion)

The strongest advance over the earlier connection-cost work on modularity cited here is a plausible explanation for the origin of hierarchy that does not presuppose its future benefits. Even among random valid networks untested for performance, cheaper networks tended to be more hierarchical (Fig. 5). Selecting for lower cost also produced more hierarchical networks. That makes indirect selection a credible mechanism in this model. The evidence is weaker for hierarchy itself causing faster adaptation, and the simulations cannot establish how much this mechanism explains in living networks.

## Quotes

> final performance levels for the performance and connection cost (P&CC) treatment are similar to those of the performance alone (PA) treatment
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Results

> evolutionary fitness was a function of networks being low-cost (as in the P&CC treatment), high-performing (as in all treatments), and non-modular (achieved by selecting for low modularity scores). We call this treatment P&CC-NonMod.
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Results, Fig. 6

> (B) There is no significant difference in modularity between P&CC-NonMod and PA networks, but P&CC-NonMod networks are significantly more hierarchical (C) and solve significantly more sub-problems (D) than PA networks. (E-G) P&CC-NonMod networks also adapt significantly faster to a new environment than PA networks,
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Fig. 6 caption

> by adding another independent objective that rewards individuals for behaving differently than other individuals in the population. This diversity objective factored into selection 100% of the time.
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Methods, behavioral diversity

> A sub-problem is considered solved if, for all possible network inputs, there exists a threshold such that a neuron in a network exists that outputs an above-threshold value whenever the answer to the sub-problem is True, and a sub-threshold value when the answer is False, or vice-versa
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Results, scoring a sub-problem

> We sum the outputs of the neurons in a group and see if there is a threshold that correctly separates True and False for the logic sub-problem on all possible network inputs.
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Methods, functional hierarchy

> We quantify evolvability as the number of generations required to solve the target problem
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Results, Fig. 4

> To isolate evolvability, we keep initial performance equal by taking the first 30 runs of each treatment (PA and P&CC) that evolve a perfectly-performing network for the base environment
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Results, Fig. 4

> Each of these 30 networks then seeds 30 runs in the target environment (for 900 total replicates per treatment). The base and target problems are both hierarchical and share some, but not all, sub-problems
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Results, Fig. 4

> We performed three such experiments, each with different base and target problems. In all experiments, P&CC networks take significantly fewer generations to adapt to the new environment than PA networks.
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Results, Fig. 4

> we generated 20000 random, valid networks for each number of connections a network could have
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Results, Fig. 5

> The networks were neither evolved nor evaluated for performance. Of these networks, those that are low-cost tend to have high hierarchy, and those with a high cost have low hierarchy
> --- `kb/sources/.snapshots/evolutionary-origins-of-hierarchy.md` @ `sha256:546abd98b9cc5167c98fc7b22db2637b94feda1bc6ea11c2ff4c62406dd491cf` — Results, Fig. 5

## Connections Found

The paper offers a comparison for [localized retention under sparse change](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md). The task switches test replacement, not addition. In one switch, the middle gates changed from testing whether two inputs differ to testing whether they agree, with the outer AND gates unchanged. Some identical inputs then required opposite answers. Without a task cue or separate outputs, one deterministic network cannot satisfy both truth tables. The note asks a further question: how much else must be checked after an edit? Few network edges do not imply that few behaviors depend on an edited edge. The experiment measures search through generations, not the cost of verifying that earlier behavior survives.

## Learning Claims (our opinion)

The evolving population is the learner. The algorithm copies selected networks, mutates connections, weights and biases, then ranks parents and offspring together. In the main task, accuracy covers all 256 input patterns. Selection rewards no intermediate gate directly. The wiring objective minimizes summed squared edge lengths after optimizing hidden-node positions with inputs and outputs fixed. Which gates the network computes can change; the layer sizes, available mutations and input/output interface are fixed within the comparison.

Under the [theory builder criteria](../theory/definitions/theory-builder.md), **localized content** has only partial support: investigators can recover a gate's truth table by thresholding one neuron's output or the sum from a same-layer group. That does not show that the learner holds the gate as a separately stated rule. **Consumption** of stated content remains unestablished. Running the network computes an answer, but the probe does not show that downstream nodes use the recovered gate as such. **Content-directed criticism** is missing: selection ranks whole networks without stating which internal computation is wrong or why. **Iteration** is clear for selection outcomes, not for stated criticisms: survivors determine the next round of variation.

Inherited changes alter later outputs, evidence of population-level learning. At each switch the experimenters carried over 30 perfect base networks per treatment. Each seeded 30 target runs, so the 900 runs per treatment shared just 30 starting networks. Faster adaptation from those starts does not show that descendants retained the same intermediate solutions or that a growing repertoire became cheaper to extend.

## Extractable Value

1. **Match initial competence, then distinguish replacement from addition.** Perfect starting scores rule out a better base score as the explanation for faster transfer, but leave differences in wiring uncontrolled. An addition test also needs a success criterion that includes the old cases. [experiment]
2. **Measure structure and function separately.** The paper distinguishes unequal reachability among nodes, clustering of edges within modules, and recovery of intermediate answers. For KB workflows, go beyond recovering an intermediate answer: check whether later steps actually need that result. [quick-win]

## Limitations (our opinion)

The low-modularity treatment added selection against modularity alongside the wiring objective. Its modularity score did not differ significantly from the control's, but this was neither an equivalence test nor a manipulation of hierarchy alone. The authors suggest that fewer connections could explain even the entire speed advantage. That remains an alternative, not a measured explanation: many short connections can cost less than a few long ones.

The switches do not establish transfer to unrelated tasks. Separate experiments with multiple outputs did not test sequential addition. Generations to solution do not measure the computational cost of optimizing wiring and checking candidates.

## Recommended Next Action

Propose a paired test of [localized retention](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md). Start with two KB procedures that pass every original case, one with shared rules and one with separate rules. Give both the same new case type. Trace which old cases depend on the edited rules and compare editing and regression-check effort until each procedure passes both old and new cases. Whether separate rules limit the impact of an edit is the KB hypothesis, not a result of the wiring experiment.
