---
description: "Larkin and Simon trace how a location index changes the cost of finding premises and recognizing them, a comparison method for redesigning KB artifacts without changing their content."
source: https://doi.org/10.1111/j.1551-6708.1987.tb00863.x
captured: "2026-12-09"
capture: Ghostscript OCR after page rotation and spread splitting
capture_scope: full-source
doi: "10.1111/j.1551-6708.1987.tb00863.x"
genre: scientific-paper
snapshot_sha256: 7ff7e05807a3ef24e8afa73ee4bf3539100910ce58313f20ffea7b8d22818060
ingested: "2026-12-09"
occasion: "What does this paper contribute to the representational-form-redesign workshop?"
type: types/ingest-report.md
domains: [diagrammatic reasoning, computational equivalence, perceptual inference]
---

# Ingest: Why a Diagram is (Sometimes) Worth Ten Thousand Words

## Classification

Jill H. Larkin and Herbert A. Simon, cognitive scientists at Carnegie Mellon, published this [computational analysis](https://doi.org/10.1111/j.1551-6708.1987.tb00863.x) in *Cognitive Science* in 1987. Its evidence consists of worked problem-solving models, including a geometry derivation implemented in OPS5, rather than a timed comparison of human solvers.

## Summary

Two descriptions can let a solver derive the same facts without making those facts equally cheap to use. Larkin and Simon compare external descriptions indexed by position in a sequence with ones indexed by location in a plane. In their pulley problem the same statics rules yield the same seven inferences. Checking that a weight has no other support requires scanning the unindexed list, but only inspecting the weight in a diagram if all its attachments are accessible there. Location also identifies the weight without matching names across statements. In the geometry proof, the main saving comes earlier: drawing intersecting lines makes angles available to a viewer who can recognize them, whereas the sentential solver must construct them before applying theorems. Neither saving follows from drawing a picture unless the layout exposes what the solver's rules need.

## Contribution assessment (our opinion)

The strongest contribution is a way to challenge an explanation of diagram use: rather than credit the picture with extra information or stronger physics, trace the work needed to apply the same rule. The pulley example accounts for a difference that neither rival explains. The geometry example goes further by identifying when finding the right place would still not suffice: the solver must recognize an object there. That distinction seems more likely to generalize than the reported operation counts, which depend on particular search rules and an assumed low cost of perception.

## Quotes

> differences in the efficiency of search for information and in the explicitness of information. In the representations we call diagrammatic, information is orga- nized by location, and often much of the information needed to make an infer- ence is present and explicit at a single location. In addition, cues to the next logical step in the problem may be present at an adjacent location. Therefore problem solving can proceed through a smooth traversal of the diagram, and may require very little search or computation of elements that had been implicit.
> --- `kb/sources/.snapshots/larkin-simon-why-a-diagram.md:78-84` @ `sha256:7ff7e05807a3ef24e8afa73ee4bf3539100910ce58313f20ffea7b8d22818060` — Abstract / opening contrast on search efficiency and location indexing

## Connections Found

For the redesign workshop, this paper supplies a comparison method, not another category of [representational form](../theory/definitions/representational-form.md). Both models can use formal expressions; what changes is how the solver finds and recognizes premises. This sharpens the conjecture that [rendering a fact where it is used can help a model apply it](../theory/local-materialization-should-outperform-distant-declarations.md). In the pulley model the weight's location indexes *all* its supports, so a local inspection can establish that none is missing. Putting a declaration next to an instruction does not by itself tell a language model that the declaration applies or that the set of declarations is complete.

## Extractable Value

1. **Compare one decision, not two formats in the abstract.** For a proposed redesign, hold the facts and required conclusion fixed. Trace how the intended reader finds the premises, identifies references to the same object, and recognizes that the rule applies. A different layout can remove one of those steps without changing the rule. [quick-win]
2. **Test recognition separately from retrieval.** If the reader can report a nearby fact but still makes the wrong decision, moving it closer has not solved the application problem. Compare that case with one in which the reader cannot find the fact at all. The geometry example motivates the distinction; it does not predict the size of either effect for an agent. [experiment]

## Limitations (our opinion)

The 138 element inspections in the pulley example belong to a specified linear search, not to prose in general. Indexing the statements by object would change the comparison. In geometry the authors count the steps to construct perceptible objects in OPS5 but treat drawing and seeing those objects as cheap; they do not measure those costs for novices. The models explain how a saving is possible, not whether it repays the cost of constructing a diagram for a particular reader. The extension from external diagrams to mental imagery is explicitly speculative.

## Recommended Next Action

Add a paired case to the representational-form-redesign workshop: compare a distant declaration with the same declaration rendered at its use site, scoring whether the agent can locate the fact separately from whether it applies the fact correctly.
