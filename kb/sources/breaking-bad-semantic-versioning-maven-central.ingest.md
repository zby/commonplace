---
description: "A Maven Central replication matches binary API changes to uses in compiled clients. We propose testing what it costs Commonplace to identify earlier workflows at risk from a schema change."
source: https://arxiv.org/abs/2110.07889
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 1c2505c6e604b684ae44d9e325ef6389e04e580197c737abaf2bdad41d049f97
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [Maven Central, semantic versioning, Java binary compatibility, Maracas]
tags: [evaluation]
---

# Ingest: Breaking Bad? Semantic Versioning and Impact of Breaking Changes in Maven Central

## Classification

Lina Ochoa, Thomas Degueule, Jean-Rémy Falleri and Jurgen Vinju report an external replication of Raemaekers et al. They study Java library releases in the Maven Central repository and publish a [replication package](https://zenodo.org/record/5221840). The client dataset `Ddo` comes from their reanalysis of the original corpus; `Ddr` comes from the extended corpus through 2018. The captured paper is an arXiv manuscript.

## Summary

A library can break binary compatibility without breaking a particular client. Using Maracas to match changes to actual uses in compiled clients, the authors found that clients often did not use the affected declarations. When they did, Maracas often predicted breakage. The overall upgrade simulation asked a different question: what if a client moved to the next release, whether or not that release contained a breaking change? Maracas predicted breakage in 9.5% of sampled cases in `Ddo` and 7.9% in `Ddr` (1,237 of 15,701 cases sampled at random from 293,817 client–upgrade pairs). These were not observed migrations. At the library level, 83.4% of 119,879 eligible upgrades in the extended corpus met the authors’ binary compatibility criterion for semantic versioning. The criterion allowed breaking changes in major and initial-development releases. Among minor and patch upgrades, 20.1% broke ostensibly stable declarations; that share fell from 67.7% in 2005 to 16.0% in 2018.

## Contribution assessment (our opinion)

The strongest advance is the ability to identify likely linkage errors before clients upgrade. The original study recompiled clients after injecting individual changes. Maracas examines released binaries instead, so its predictions cannot directly refute a result about compilation errors. Against the Java virtual machine’s linker, Maracas achieved 96.3% precision and 98.5% recall on 345 isolated cases. We would treat detections as leads: those tests do not establish accuracy on the sampled clients, where incomplete inheritance information can produce false alarms.

## Quotes

> 83.4% of all library upgrades comply with semver principles, introducing BCs only when they are expected. However, 20.1% of non-major releases are breaking, being a potential threat to their clients. Second, the tendency to comply with semver practices has significantly increased over time. In particular, the ratio of non-major releases introducing BCs has gradually decreased from 67.7% in 2005 to 16.0% in 2018.
> --- `kb/sources/.snapshots/breaking-bad-semantic-versioning-maven-central.md` @ `sha256:1c2505c6e604b684ae44d9e325ef6389e04e580197c737abaf2bdad41d049f97` — Introduction, differentiated replication

> We observe that 9.5% and 7.9% of all clients for Ddo and Ddr , respectively, would break if they upgraded their dependency to the next release. Taking into account the kind of upgrade yields interesting results: in both datasets, initial development upgrades lead to the highest percentage of broken clients (18.4% for Ddo and 16.8% for Ddr ), followed by major (12.7% for Ddo and 11.7% for Ddr ), minor (11.9% for Ddo and 7.8% for Ddr ), and finally, patch upgrades (6.0% for Ddo and 5.0% for Ddr ).
> --- `kb/sources/.snapshots/breaking-bad-semantic-versioning-maven-central.md` @ `sha256:1c2505c6e604b684ae44d9e325ef6389e04e580197c737abaf2bdad41d049f97` — §5.3.2, hypothetical upgrades

> Out of the 345 cases, the JVM linker reports 132 errors and Maracas reports 135 detections. Out of the 135 detections, 130 are true positives and 5 are false positives. There are 2 false negatives. In this benchmark, Maracas achieves a precision of 96.3% and a recall of 98.5%.
> --- `kb/sources/.snapshots/breaking-bad-semantic-versioning-maven-central.md` @ `sha256:1c2505c6e604b684ae44d9e325ef6389e04e580197c737abaf2bdad41d049f97` — Maracas validation, benchmark cases

> 119, 879 library upgrades and 293, 817 clients,
> --- `kb/sources/.snapshots/breaking-bad-semantic-versioning-maven-central.md` @ `sha256:1c2505c6e604b684ae44d9e325ef6389e04e580197c737abaf2bdad41d049f97` — Abstract, corpus

> The datasets Ddo and Ddr contain, respectively, 35, 539 and 293, 817 clients which are potentially impacted by a ∆-model extracted in Q1. As it would be impractical to analyse these cases exhaustively, we resort to analyse a subset of them by performing a random sampling.
> --- `kb/sources/.snapshots/breaking-bad-semantic-versioning-maven-central.md` @ `sha256:1c2505c6e604b684ae44d9e325ef6389e04e580197c737abaf2bdad41d049f97` — §5.3, client sampling

> 293,817 15,701 1,237 7.9%
> --- `kb/sources/.snapshots/breaking-bad-semantic-versioning-maven-central.md` @ `sha256:1c2505c6e604b684ae44d9e325ef6389e04e580197c737abaf2bdad41d049f97` — Table 5.2, Ddr total clients / sample / predicted broken / share

> Adding a new abstract method in the HttpServletRequest interface will break the client type MockHttpServletRequest.
> --- `kb/sources/.snapshots/breaking-bad-semantic-versioning-maven-central.md` @ `sha256:1c2505c6e604b684ae44d9e325ef6389e04e580197c737abaf2bdad41d049f97` — Fig. 2.1

> In general, clients are rarely impacted by breaking declarations in the libraries they use because they do not explicitly use the affected declaration. However, when a client uses a declaration that is affected by a BC, it is likely to break.
> --- `kb/sources/.snapshots/breaking-bad-semantic-versioning-maven-central.md` @ `sha256:1c2505c6e604b684ae44d9e325ef6389e04e580197c737abaf2bdad41d049f97` — §5.3, interpretation of declaration use

## Connections Found

Even with library boundaries fixed, more clients may warrant checking than Maracas predicts will break. In Commonplace, a framework for agent-operated knowledge bases, the analogy is [using outbound links to flag potentially stale notes](../theory/outbound-links-over-approximate-note-dependencies.md). A workflow can cite a procedure without relying on the step that changed. The Java study supplies no estimate of the cost of making that distinction in prose.

## Extractable Value

1. **Separate the cost of finding affected uses from the cost of repair.** For each path through an earlier workflow, check whether it skips the changed step, uses it compatibly or relies on a condition that no longer holds. Time the checks across all candidates, including those cleared without edits. Few repairs would not establish affordability if every earlier workflow still needed expensive review. [experiment]
2. **Check obligations as well as calls.** The paper’s servlet example adds an abstract method to an interface. Existing implementations can owe a new method even if they never call it. The analogous risk in Commonplace is a new required report field: inspect existing producers, not just readers that request the field. [quick-win]

## Limitations (our opinion)

The [localized retention note](../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md) asks when organizing earlier work into separately editable units also limits how much must be checked. The study holds library boundaries fixed rather than comparing ways of organizing the same capabilities. Maintainers may simply avoid changing heavily used declarations. Without measurements of checking costs, repair effort or behavioral regressions, few predicted linkage errors cannot establish that those boundaries made extensions cheap.

The study covers libraries through Java 8 with external Maven clients. It counts client dependencies declared for compilation or testing. It excludes qualified versions, even some regular releases, and infers unstable interfaces from naming and annotation conventions. Selection and detection changed together, so even the reanalysis of the original corpus cannot isolate the effect of the new tool.

## Recommended Next Action

For one new required field in a Commonplace report, shortlist earlier workflows that produce or read that report. Compare the time to find and replay those workflows, including time spent ruling others out, with the time to replay all earlier workflows. Use the same inputs and field checks for both runs. Count only additional failures the full replay exposes on those inputs.
