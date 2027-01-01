---
description: "MeTTa-MOSES porting instructions ask for two checks. A change to a Boolean expression can preserve every output without preserving the tree."
source: https://raw.githubusercontent.com/iCog-Labs-Dev/metta-moses/4757fba07203bbb51e5b415d6ac8b314bae3c638/docs/agents/classic-oracle.md
captured: "2027-01-01"
capture: raw-markdown
capture_scope: full-source
genre: code-repository
snapshot_sha256: cf74a5df9493a6a82d4f70c4aa7054ccbd3a1bc97dcec35ab3d3123ea5725761
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [MeTTa-MOSES, Classic MOSES, differential testing, Boolean reduction]
tags: [evaluation]
---

# Ingest: Classic MOSES as the oracle

## Classification

The MeTTa-MOSES contributors’ [repository instructions](https://raw.githubusercontent.com/iCog-Labs-Dev/metta-moses/4757fba07203bbb51e5b415d6ac8b314bae3c638/docs/agents/classic-oracle.md) specify how to check a port at commit `4757fba`. They document project policy, not the results of applying it.

## Summary

The project treats the Classic C++ implementation as the reference for behavior. Contributors must run both versions on the same input and record the command and Classic version. If a local test conflicts with Classic, they must report both values. The lead can authorize a documented departure. For Boolean reduction, contributors must pin the reduction effort and report two agreement rates: identical truth tables and identical trees after normalization. Truth tables decide behavioral agreement because the port can express the same function with a smaller tree.

## Quotes

> Compare **truth tables**. Classic's effort-2 output is not always minimal. This port sometimes returns a smaller equivalent tree. A shape comparison then overstates the difference.
> --- `kb/sources/.snapshots/metta-moses-classic-moses-as-the-oracle.md` @ `sha256:cf74a5df9493a6a82d4f70c4aa7054ccbd3a1bc97dcec35ab3d3123ea5725761` — §4

> Report two numbers: semantic agreement (same truth table) and syntactic agreement (same tree after canonical form). The semantic number is the metric.
> --- `kb/sources/.snapshots/metta-moses-classic-moses-as-the-oracle.md` @ `sha256:cf74a5df9493a6a82d4f70c4aa7054ccbd3a1bc97dcec35ab3d3123ea5725761` — §4

> The same rule applies to scoring, representation, feature selection and the optimizers. Compare with the classic code path and a classic run on the same table and seed.
> --- `kb/sources/.snapshots/metta-moses-classic-moses-as-the-oracle.md` @ `sha256:cf74a5df9493a6a82d4f70c4aa7054ccbd3a1bc97dcec35ab3d3123ea5725761` — §6

> Make each result line carry its own index, for example `(RES <i> ...)`. A tree that gives no solution then has no line, and the gap is visible. A list without indexes shifts and hides the failure.
> --- `kb/sources/.snapshots/metta-moses-classic-moses-as-the-oracle.md` @ `sha256:cf74a5df9493a6a82d4f70c4aa7054ccbd3a1bc97dcec35ab3d3123ea5725761` — §4

> A tree with no variable cannot be measured; count it apart, not as a difference.
> --- `kb/sources/.snapshots/metta-moses-classic-moses-as-the-oracle.md` @ `sha256:cf74a5df9493a6a82d4f70c4aa7054ccbd3a1bc97dcec35ab3d3123ea5725761` — §3

> Report the classic value, the port value, the command and the classic version.
> --- `kb/sources/.snapshots/metta-moses-classic-moses-as-the-oracle.md` @ `sha256:cf74a5df9493a6a82d4f70c4aa7054ccbd3a1bc97dcec35ab3d3123ea5725761` — §2

## Connections Found

The instructions illustrate the property distinction in [Oracle strength spectrum](../theory/oracle-strength-spectrum.md). An exact tree comparison can correctly detect a structural difference yet give a false alarm about behavior. Comparing complete truth tables settles equivalence for that pair of Boolean outputs, even though the corpus samples only some of the trees the reducers can receive.

## Extractable Value

1. **Report agreement on behavior separately from agreement on structure.** Retain tree agreement to show where the implementations diverge in form, without counting every divergence as a behavioral failure. This gives the oracle note a concrete example of two precise checks answering different questions. [quick-win]
2. **Preserve case identity when outputs can disappear.** Attach the input index to each result so a missing answer cannot shift every subsequent comparison. Count inputs the reference cannot measure separately from disagreements. In a batch comparison of KB revisions, one missing verdict could otherwise make every later note look as though its verdict had changed. [experiment]

## Limitations (our opinion)

[An exact comparison can test the wrong property](../theory/oracle-strength-spectrum.md). Even identical truth tables cannot rule out a bug shared by both reducers. These instructions supply no corpus results. The [report on #509](./fix-reduct-make-true-false-the-boolean-consta-509.ingest.md) describes a particular comparison, not the frequency with which contributors follow this policy.

## Recommended Next Action

Add the Boolean reduction example to [Oracle strength spectrum](../theory/oracle-strength-spectrum.md) to show why switching from tree identity to truth-table agreement changes the property checked rather than making the same check more reliable.
