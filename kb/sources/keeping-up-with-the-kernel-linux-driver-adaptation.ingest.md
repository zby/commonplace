---
description: "As Linux gained drivers, its most widely used support library gained users. CoEvoBench tests whether naming and locating old API uses helps agents migrate code that still builds."
source: https://arxiv.org/abs/2611.24269
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 356e1c49705bd69eff4f0b08b2f2005935985d34647c344ed00cbe30f57f69ed
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [CoEvoBench, Linux device drivers, collateral evolution, API migration]
tags: [evaluation, llm-reliability, learning-theory]
learning_claims: true
---

# Ingest: Keeping Up with the Kernel: Can LLMs Adapt Linux Drivers to Interface Changes?

## Classification

Xinrui Yang and seven coauthors at Mohamed bin Zayed University of Artificial Intelligence report a longitudinal analysis of Linux releases and a benchmark experiment in an [arXiv preprint](https://arxiv.org/abs/2611.24269). They manually traced driver edits to interface changes and reviewed a subset of generated patches.

## Summary

The most widely used Linux support library served about 35% of driver files in both v3.0 and v7.2. That meant about 1,800 files in v3.0 and 5,300 in v7.2. Function replacements spanning many directories were less likely to finish in one release update than those confined to one directory. To build CoEvoBench, the authors reverted driver edits and checked whether each old module still built against the target kernel. Across 316 tasks from 91 interface changes, they compared direct patches (Direct), generated transformation rules and interactive editing. In the default Direct setting, the DeepSeek Flash model strictly matched the developer change on 55 of 134 tasks where the old module failed to build, but only 6 of 182 where it still built despite a recommended migration. With hints naming the old API and locating its uses where available, the latter count rose to 19. Author review found both compiling patches that missed the migration and acceptable solutions that differed from the reference.

## Contribution assessment (our opinion)

The strongest contribution is a test that benchmarks starting from compilation failures largely bypass: will an agent carry out a recommended migration when the build gives no sign it is due? Every task calls for a migration, so the benchmark cannot show how often agents would change modules that need no update. Reviewing disagreements also exposes the risk of treating the developer patch as the only acceptable solution.

## Quotes

> The median number of interface functions referenced by a driver file fell slightly from 21 in v3.0 to 19 in v7.2
> --- `kb/sources/.snapshots/keeping-up-with-the-kernel-linux-driver-adaptation.md` @ `sha256:356e1c49705bd69eff4f0b08b2f2005935985d34647c344ed00cbe30f57f69ed` — §2.1, Linux driver files

> The median library is used by 4 driver files in every version. The most widely used library, drivers/base, is used by about 35% of driver files in both v3.0 and v7.2, so as the driver population grew, its users nearly tripled, from 1.8k to 5.3k.
> --- `kb/sources/.snapshots/keeping-up-with-the-kernel-linux-driver-adaptation.md` @ `sha256:356e1c49705bd69eff4f0b08b2f2005935985d34647c344ed00cbe30f57f69ed` — §2.1, library clients

> We consider those of the form “old function replaced by new function” with different old and new names, the kind closest to an interface replacement. Of the 4.3k such collateral evolutions, counted separately in each series, more than half appear in multiple release updates rather than within one.
> --- `kb/sources/.snapshots/keeping-up-with-the-kernel-linux-driver-adaptation.md` @ `sha256:356e1c49705bd69eff4f0b08b2f2005935985d34647c344ed00cbe30f57f69ed` — §2.2, named replacements

> We approximate subsystems by two-level directories such as drivers/net or sound/soc. Among replacements with at least 20 sites,
> --- `kb/sources/.snapshots/keeping-up-with-the-kernel-linux-driver-adaptation.md` @ `sha256:356e1c49705bd69eff4f0b08b2f2005935985d34647c344ed00cbe30f57f69ed` — §2.2, subsystems and sample

> 70% of the 397 confined to one directory finish within one update, compared with about 10% of the 175 touching ten or more directories,
> --- `kb/sources/.snapshots/keeping-up-with-the-kernel-linux-driver-adaptation.md` @ `sha256:356e1c49705bd69eff4f0b08b2f2005935985d34647c344ed00cbe30f57f69ed` — §2.2, continuation after Fig. 2

## Connections Found

The paper gives [A check can pass without testing what the user needs](../theory/exact-implementation-does-not-validate-a-requirement.md) a maintenance case where the old work already passes the check. For DeepSeek Flash with default Direct, the authors reviewed compiling patches whose source differed from the developer's. Of the 50 on tasks where the old module still built, they judged 23 to have missed the migration entirely. For a growing KB, the analogous risk is counting every still-valid consumer of an old rule as already updated. The paper tests the driver case, not that transfer.

## Learning Claims (our opinion)

Adaptation here means changing driver code, not training the model. CoEvoAgent, the system running the benchmark tasks, can feed a failed proposal's diagnostics into another attempt. The developer patch and author review are evaluation evidence, not feedback available to that process.

Under the [theory-builder conditions](../theory/definitions/theory-builder.md), the repair loop has **localized content** in concrete proposals such as a call with specified arguments. **Consumption** is observable when the tools apply and compile that proposal against the target declarations. **Content-directed criticism** is narrower: a diagnostic can identify an incompatible argument, but need not challenge continued use of a deprecated function. **Iteration** occurs when the next proposal uses that diagnostic. The protocol provides this path within a task; aggregate results do not trace which revisions used which criticism. A diagnostic retained and acted on counts as within-run learning. The paper shows no carryover to later modules.

On the 182 tasks where the old module still built, allowing DeepSeek Flash up to three Direct attempts with feedback rather than one raised compiling patches from 39 to 56 but strict matches only from five to six. That is a gain in buildability for the combined treatment, not evidence that feedback alone improved future migration skill.

The rise from 6 to 19 strict matches with hints does not isolate the effect of locating uses. Naming the old API could signal that a change is expected or suggest a replacement even if the agent already found the call. Pointing to a call does not state the assumptions behind it so they can be criticized and revised separately, as in an [addressable theory](../theory/definitions/addressable-theory.md). The [fixed task boundary](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) allowed revising a module, not redesigning the provider or coordinating changes across its users.

## Extractable Value

1. **Count dependencies in both directions.** The median driver file referenced 21 interface functions in v3.0 and 19 in v7.2, even as the largest library's user population nearly tripled. A short list of dependencies per KB procedure can likewise coexist with a growing set of procedures to inspect when one shared rule changes. Library users are potential inspection sites, not a count of necessary edits. [quick-win]
2. **Measure how widely the work spreads.** Among function replacements with at least 20 sites, 70% of those confined to one two-level directory finished in one release update, versus about 10% of those spanning ten or more directories. Test whether spread predicts duration at comparable site counts. Elapsed releases do not measure labor. [experiment]
3. **Score adoption separately from preservation.** A passing check can hide a missed change, while disagreement with a reference edit can hide a valid alternative. Check whether each applicable consumer adopted the change and whether its prior behavior still works. [experiment]

## Limitations (our opinion)

The historical analysis observes one evolving organization. Larger or more difficult changes could both cross more directories and take longer. The benchmark caps each interface group at five tasks and excludes incidental adoption during feature work. It therefore neither estimates total migration cost nor compares ways to organize earlier capabilities. The two build classes also differ in patch size and task mix; their gap does not isolate the effect of compiler silence.

Strict agreement uses source identity, normalized intermediate code identity or unconditional equivalence under a fixed x86 configuration. Across both build classes, the authors accepted 30 of the 84 reviewed patches that the assessment classified as different from the reference. Unlike the 50 above, this group excludes source differences that received conditional agreement or had identical intermediate code. The review covers only DeepSeek Flash with default Direct. Neither static agreement nor review establishes behavior on hardware.

## Recommended Next Action

Pilot a paired KB migration exercise for [A check can pass without testing what the user needs](../theory/exact-implementation-does-not-validate-a-requirement.md). Before replaying one shared-rule extension, mark which still-valid consumers need an update and which should stay unchanged. Name the rule in both runs but supply the consumer list in only one. Record inspection time, consumers identified before editing, missed or unnecessary updates and regressions on prior tasks.
