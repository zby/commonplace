---
description: "seL4 proof maintenance: how a small change broke existing invariants and a larger extension gave old kernel operations new obligations."
source: https://trustworthy.systems/publications/nicta_full_text/7371.pdf
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
doi: "10.1145/2560537"
genre: scientific-paper
snapshot_sha256: da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [seL4, proof maintenance, kernel invariants, information-flow security]
tags: [evaluation]
---

# Ingest: Comprehensive Formal Verification of an OS Microkernel

## Classification

This 2014 ACM Transactions on Computer Systems paper presents machine-checked theorems, performance measurements and a longitudinal analysis of verification effort. Gerwin Klein and colleagues at NICTA and UNSW report on their own kernel and proofs, drawing on commit history and, for selected tasks, weekly contributor records.

## Summary

Klein and colleagues show how they maintained proofs as the seL4 microkernel changed on ARM processors. They proved that the C code permits only behavior allowed by an executable design, which in turn conforms to an abstract specification. This let them prove integrity and limits on authority at the abstract level and carry the results down to C. Confidentiality required changing the scheduler and ruling out choices the abstract model had deliberately left open. The [paper’s maintenance history](https://trustworthy.systems/publications/nicta_full_text/7371.pdf) distinguishes two reasons to revisit old operations: a change can break an existing invariant or introduce a new one that those operations must also preserve.

## Contribution assessment (our opinion)

Compared with the systems surveyed in the paper whose proofs stopped at a model or relied on an informal link to code, seL4 shows that a team could maintain a checked link through substantial changes to the C kernel. Most component results appeared earlier. This synthesis adds the proof for an optimized message path, where checking the code exposed missed corner cases. Gaps in binary coverage limit what this establishes about a deployed kernel, not the value of checking the C code.

## Quotes

> Effort is given in person-years (py) required to complete each task; for smaller tasks, we provide person-months (pm).
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §7.2, units

> adding a new system call to the seL4 API that atomically batches a specific, short sequence of existing system calls took one day to design and implement. Adjusting the proof took less than 0.25 pm.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §7.4, p. 2:60

> adding interrupts, ARM page tables and address spaces. This change cost several pm to design and implement, and resulted in 1.5–2 py to re-verify.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §7.4, p. 2:60

> The new features required only minor adjustments of existing invariants, but led to a considerable number of new invariants for the new code. These invariants have to be preserved over the whole kernel API, not just the new features.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §7.4, p. 2:60

> Reply capabilities are created on the fly in the receiver of an IPC and are treated in most cases like other capabilities. They are single-use, and thus deleted immediately after use. This fundamentally broke a number of properties and invariants on capabilities.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §7.4, p. 2:60

> Even though the code size of this change was small (less than 5% of the total code base), the comparative amount of conceptual cross-cutting was huge. It took about 1 py or 17% of the original proof effort to reverify.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §7.4, p. 2:60

> resulting in extra invariants, most of which would be hard and costly to prove. We therefore accept for now that our interrupt latencies are about an order of magnitude larger than what seems achievable.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §6.2, p. 2:51

> In this phase kernel modifications were generally tested in an experimental branch of the kernel source. Committing them to the main-line kernel implies an obligation for reverification, which is only done after discussions with the verification team.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — Phase four: experimental branch

> We previously reported 224 cycles [Klein et al. 2009b] for a one-way IPC for the (at the time unverified) optimised C fastpath. This figure fluctuated over time. It initially increased to 259 cycles, when the formal verification of the IPC fastpath uncovered a small number of corner-case defects. Fixing these required adding additional argument checking, leading to an increased IPC cost. Further optimisation has reduced the cycle count of the verified fastpath to 227 cycles. Our best unverified performance to date is 188 cycles.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §7.1, performance history for inter-process communication

> The gap in performance between verified and unverified is pragmatic—the IPC fastpath is generally a moving target that is dependent on the specific processor generation, and also includes several minor optimisations of varying invasiveness for usually small gains. Thus, the performance of the verified IPC fastpath lags as optimisations mature or become broadly applicable, or as a specific processor is targeted. More generally, there is a diminishing return on re-verification costs.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §7.1, conditions for the verified version to lag

> To simplify this process, we take the executable specifications of the fast path and of the relevant path of the general implementation, and show that each can be decomposed into three programs running roughly in parallel.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §4.6, the two specifications

> Once each specification is split three ways, we then show three pairwise equivalences. This takes care of most of the reordering steps in a uniform manner.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §4.6, fastpath reordering

> The largest performance optimisation that has been included in the verified version of the kernel is the fastpath, described in Section 4.6. The effort was about 5 pm, including updates to the second refinement as well as verification of the executable specification of the fastpath. This verification was conducted by one experienced engineer working part time on this project over 7 months. While that number may appear large, the optimisation in question is substantial and required developing new extensions to the verification framework.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §7.2.4, fastpath verification effort

> In one case, knowledge from invariants in the verification reduced an optimisation patch from about 20 source lines to just a single line.
> --- `kb/sources/.snapshots/comprehensive-formal-verification-of-an-os-microkernel.md` @ `sha256:da5de1edd613c765b697d610efe06c984c2b72f74257d3f134d719067ca3d190` — §7.2.4, effect on patch size

## Connections Found

The optimized message path illustrates proof reuse through [program refinement](../theory/definitions/program-refinement.md). Once the team showed that the path allowed only behaviors permitted by the old executable specification, it could reuse the proof from that specification to the abstract one (§4.6). But if a specification permits either bit as output, a program can choose the bit based on a secret and still conform (§5.3). The old proof establishes conformance, not confidentiality.

## Extractable Value

1. **Look for old operations that acquire new obligations.** A new call that atomically batched existing calls took less than a quarter of a person-month of proof adjustment. Adding single-use reply capabilities (tokens of authority) broke existing rules about capabilities. The change touched under 5% of the code but took about a person-year to reverify. Adding interrupts, ARM page tables and address spaces took 1.5–2 person-years to reverify for a different reason: existing invariants changed little, but every kernel operation had to preserve new ones (§7.4). Could the way skills share state likewise determine which earlier skills need new checks? [experiment]
2. **Separate the cost of a new guarantee from the work needed to reuse earlier proofs.** The team could prove integrity and authority confinement on the existing abstract model (7.4 person-months). Confidentiality required settling choices that simpler proofs could leave open. Making those choices replaceable let the team keep both model variants (§5.3). Of 40.7 person-months for confidentiality, 18.5 went to removing visible nondeterminism and repairing proofs, 1.8 to the scheduler and 20.4 to the new proofs (§7.2.5). This breakdown suggests tracking changes to earlier checks separately from evaluation of a new ability. The difference between the two security projects does not measure savings from reuse. [quick-win]

## Limitations (our opinion)

These are different changes within one kernel and proof structure, not the same extension tried under competing organizations. The team screened experimental changes before accepting the obligation to reverify them (§7.2.1). Expected proof costs also led it to accept slower interrupt handling for the time being (§6.2). The analogy to a learner concerns preservation costs, not how it acquires abilities. Sampled skill tests need not incur the cost of proving an invariant for every operation.

The optimized message path had a C proof but no binary validation in the build produced by the GCC 4.5.1 compiler at `-O1` (§§4.7–4.8). The C proofs assume correct hardware, handwritten assembly and cache management and exclude kernel boot code. The initializer and timing analyses also differ in coverage (§6). Even in the required configurations, the confidentiality proof does not rule out timing leaks (§5.4): [a check can pass without testing what the user needs](../theory/exact-implementation-does-not-validate-a-requirement.md).

## Recommended Next Action

Draft a paired skill-library test. Start with two versions that pass the same earlier tasks but organize shared state differently. Choose the same extension for both: one version should support it by composing skills, while the other requires a change to a shared rule. Include earlier tasks that exercise the rule and controls that do not. Count the work of checking earlier behavior, including revising tests, separately from repairing failures. Compare costs when both versions meet the same new-task target and each earlier task passes again.
