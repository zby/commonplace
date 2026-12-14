---
description: "VMware FT (2010): hypervisor deterministic replay keeps a backup VM in lockstep with any unmodified x86 guest; Output Rule, under 10% overhead, uni-processor VMs only"
source: https://pdos.csail.mit.edu/6.824/papers/vm-ft.pdf
captured: "2026-12-10"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a
ingested: "2026-12-10"
occasion: 'Evidence for a rewrite of kb/theory/replay-recovery-puts-its-determinism-rule-on-the-environment-owner.md. A review found the note claim "moving the determinism rule from the author to the host costs a restricted execution environment" false for whole-machine deterministic replay. Attend to: how the hypervisor captures all nondeterministic inputs and events of an unmodified guest (deterministic replay, the logging channel); that the guest operating system and applications need no modification; the output rule and what it guarantees about externally visible effects after failover (including possible duplicated output); what it costs instead (performance overhead figures, logging bandwidth, the uniprocessor-VM restriction and why multiprocessor replay is hard); and stated limits. Record the paper own figures and restrictions precisely.'
type: types/ingest-report.md
tags: [computational-model]
domains: [deterministic-replay, primary-backup-replication, output-commit, fault-tolerant-virtual-machines]
---

# Ingest: The Design of a Practical System for Fault-Tolerant Virtual Machines

## Classification

A systems research paper (Scales, Nelson and Venkitachalam, VMware; published 2010, PDF dated December 2010). It describes the design, implementation choices and measured performance of a shipped product, VMware vSphere 4.0 Fault Tolerance (FT), with micro-benchmarks and four application workloads. It is an industrial experience-and-design paper rather than a controlled comparison: it reports overhead ratios for its own system and compares with prior work only through published figures.
Author: the engineers who built the product, writing for a peer-reviewed systems venue. That gives strong authority on mechanism and a vendor's interest in favourable performance framing.

The capture is a pdftotext extraction of a two-column layout. Most passages appear twice and many sentences are interleaved, but every passage used below can be read in a clean copy, and the two tables are recoverable.

## Summary

VMware FT keeps a backup virtual machine (VM) on a second physical server in "virtual lockstep" with a primary VM. It does not copy changing state. Instead it uses VMware deterministic replay: the hypervisor logs every input to the primary and every nondeterministic event or operation, and sends the log over a network link, the logging channel. The backup replays the log in real time. Because the hypervisor controls the delivery of all inputs to the VM, it can capture this information without changes to the guest. The paper says this gives fault tolerance "for any x86 operating systems and applications" with no hardware modifications. Inputs are network packets, disk reads, keyboard and mouse. Nondeterministic events (virtual interrupts) are recorded together with the exact instruction at which they occurred, using hardware performance counters, and replayed at the same point. Nondeterministic operations, such as reading the clock cycle counter, are logged with enough information to reproduce their state change and output. The backup's outputs are dropped. The **Output Rule** keeps failover invisible to clients: the primary may not send an output to the external world until the backup has received and acknowledged the log entry for the operation that produced it. The primary keeps executing; only the output is delayed. The paper does not guarantee exactly-once output, and it relies on TCP and applications to tolerate duplicated or lost packets. Split-brain is avoided by an atomic test-and-set on shared storage before either VM "goes live". The measured costs are: performance ratios of 0.94-0.99 against non-FT runs on four workloads; logging bandwidth of 1.5-18 Mbit/s; output delayed by the logging round trip; and, on netperf, receive throughput cut from 940 to 604 Mbit/s with a 1 Gbit/s logging channel. The product supports uni-processor VMs only. On a multiprocessor VM, "nearly every access to shared memory can be a non-deterministic operation", and recording that was still work in progress with significant performance problems.

## Contribution assessment (our opinion)

Low-overhead replication of arbitrary, unmodified machines is a long-standing problem. The paper's contribution is to show that hypervisor-level deterministic replay, first prototyped by Bressoud and Schneider (1995, HP PA-RISC), can be made into a usable commercial product. It identifies several refinements over that prototype. Interrupts are delivered at exact instructions rather than batched into epochs. Only the output is delayed, and the primary is not stopped while it waits for acknowledgement. Split-brain is resolved by shared-storage test-and-set, and redundancy is restored automatically through FT VMotion. It also supplies the engineering detail that a practical system needs: disk IO races, bounce buffers, reissuing IOs at go-live, and disabling asynchronous network updates. The evidence is thin by experimental standards. There are four application benchmarks reported as single ratios with no variance, netperf throughput, and no measured failover time, failure injection or long-distance run. The paper therefore demonstrates feasibility and typical overhead, not robustness under failure. The design argument for the Output Rule is clear and easy to check. Its significance appears to have been high: this is a standard teaching reference for primary-backup replication. That judgment comes from background knowledge, not from this capture.

## Quotes

> Similarly, all other inputs (such as keyboard and mouse) go only to the primary VM. All input that the primary VM receives is sent to the
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 2, basic FT design; continues in the next item

> backup VM via a network connection known as the logging channel.
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 2, continuation of the preceding sentence

> hypervisor is able to capture all the necessary information
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 1, introduction; two-column interleave, continues in the next two items

> about non-deterministic operations on the
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 1, introduction

> to replay these operations correctly on the backup VM.
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md:181-189` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 1, introduction

> For non-deterministic operations, sufficient information is logged to allow the operation to be reproduced with the same state change and output. For non-deterministic events such as timer or IO completion in-
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 2.1, deterministic replay implementation; continues after a page break in the next item

> terrupts, the exact instruction at which the event occurred is also recorded. During replay, the event is delivered at the same point in the instruction stream.
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 2.1

> able to provide fault tolerance for any
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 1, introduction; the source continues 'x86 operating systems and applications' across a two-column interleave

> Such a system can transparently provide
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 7, conclusion; continues in the next item across a two-column interleave

> tolerance for VMs running any operating systems and
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 7, conclusion

> be enforced by this specific rule: Output Rule: the primary VM may not send
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 2.2, FT protocol; continues in the next item across a two-column interleave

> an output to the external world, until the backup VM has received and acknowledged the log
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 2.2, Output Rule continued

> We cannot guarantee that all outputs are produced exactly once in a failover situation. Without the use of transactions with two-phase commit when the primary intends to
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 2.2

> with lost packets and identical (duplicate) packets.
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 2.2, on the network infrastructure including TCP

> VMware FT support
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 1, introduction; continues in the next item

> only uni-processor VMs.
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md:441-443` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 1, introduction

> multi-processor VM is still work in progress,
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 1, introduction

> nearly every access to
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 1, introduction

> shared memory can be a non-deterministic operation.
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md:462-462` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 1, introduction

> efficiently for uni-processor VMs.
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 7, conclusion

> reduces performance of real applications by
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Abstract; continues in the next item

> less than 10%. In addition, the data
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Abstract

> approach based on deterministic replay can achieve less than 10% overhead, with less than
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 6, related work; continues in the next item

> 20 Mbit/s bandwidth required between
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Section 6, related work

> SPECJbb2005 0.98 1.5 Mbits/sec MS-SQL DVD Store 0.94 18 Mbits/sec Kernel Compile 0.95 3.0 Mbits/sec Oracle Table Swingbench 0.99 12 Mbits/sec 1: Basic Performance Results
> --- `kb/sources/.snapshots/vmware-ft-practical-fault-tolerant-vms.md` @ `sha256:5b77fd84fe86318f80614ecc7089cb92609babb2a8794a2921bcc553b3c9219a` — Table 1, performance ratio (FT / non-FT) and logging bandwidth; caption words interleaved

## Connections Found

The source's main role is a **counterpoint and refinement** for [Replay recovery puts its determinism rule on the environment owner](../theory/what-replay-recovery-demands-depends-on-journal-keys-and-mediation.md). VM-FT places the determinism rule entirely on the environment owner, which agrees with the note's main claim. The guest's authors carry no rule, because the hypervisor mediates the virtual hardware interface through which the guest reaches anything outside itself. That interface covers devices, interrupt delivery and nondeterministic instructions. The cost, however, is not the note's "restricted execution environment" in the note's own sense. The note means that code needing an unimplemented channel cannot run. Under VM-FT, native code, any operating system, the file system and the clock all run, and their reads are logged. The costs are run-time overhead, logging bandwidth, output latency, hypervisor engineering, and one restriction on the virtual hardware model: a single virtual CPU. That restriction exists because shared-memory interleaving on a multiprocessor is a source of nondeterminism the hypervisor cannot record cheaply. It is not an outward channel. The paper also bears on three of the note's Scope bullets:

- It logs nondeterministic instructions, which matches "mediating channels is necessary, not sufficient".
- It records each interrupt at its exact instruction position. This gives one concrete answer to the note's open question about completion order.
- It concedes duplicate output at failover and relies on receivers such as TCP. This matches "only an idempotent receiver closes that window".

The paper replays continuously on a hot standby rather than re-executing from a journal after a crash. The determinism requirement is the same, but the recovery timing differs.

Secondary roles:

- **Evidence for** the "Non-LLM effects need separate semantics" section of [Any barrier-delimited symbolic program with LLM calls is a batched select/call program](../theory/any-symbolic-program-with-llm-calls-is-a-select-call-program.md). The Output Rule is a deployed commit rule for external effects, and the paper states its residual: no exactly-once output without two-phase commit.
- **Compares with** [the Golem 1.6 overview](./golem-cloud-whats-this-golem-cloud-thing-about.ingest.md) on where the mediation boundary lies. Golem draws it at the WebAssembly host-call interface and forbids native libraries and host processes. VM-FT draws it at the virtual hardware interface, runs native code unmodified, and gives up multiprocessor guests.
- **Compares with** [Golem v1.5 reliability](./golem-cloud-v1-5-concepts-reliability.ingest.md) on the guarantee for external effects at failover. Both concede at-least-once delivery for the output in flight and leave the residual to the receiver.
- **Compares with** [the Temporal Event History walkthrough](./temporal-event-history-typescript.ingest.md) on how asynchronous events are positioned in the record. Temporal matches Commands by sequence, and its walkthrough does not cover completion order. VM-FT positions each interrupt at an instruction, so delivery order is reproduced by construction.

## Extractable Value

1. **A counterexample to the note's cost clause.** Whole-machine replay lifts the determinism rule from authors without forbidding any channel or any native code. The guest is unmodified and runs "any x86 operating systems and applications". The note's sentence "Moving it from the author to the host costs a restricted execution environment" should become a claim about what mediation costs in general. On VM-FT's evidence that cost is overhead, bandwidth, output delay and engineering, plus whatever sources of nondeterminism lie below the mediation boundary. Prediction 2's refutation clause, "running unrestricted native code", needs the same qualification: native code is replay-safe when the boundary sits beneath it. This is high-reach, because it separates *restricting what the program can reach* from *mediating at a lower layer*. [quick-win]
2. **The residual restriction moves to the hardware model, and the paper says why.** VM-FT supports uni-processor VMs only, because on a multiprocessor "nearly every access to shared memory can be a non-deterministic operation". Shared memory is an internal source of nondeterminism, not an outside channel. This supports the note's Scope bullet that executed instructions must also be deterministic, and it shows that this bullet can force a restriction even when every channel is mediated. The paper's proposed directions are extra hardware support and transactional memory models. Remus-style checkpointing avoids the restriction but showed 100%-225% slowdown in the cited results. [quick-win]
3. **Measured cost figures for whole-environment mediation.** These come from Table 1, with primary and backup on 8-CPU 2.8 GHz Xeon servers and a 10 Gbit/s logging link:

   | Workload | FT/non-FT performance | Logging bandwidth |
   |---|---|---|
   | SPECjbb2005 | 0.98 | 1.5 Mbit/s |
   | Kernel Compile | 0.95 | 3.0 Mbit/s |
   | Oracle Swingbench | 0.99 | 12 Mbit/s |
   | MS-SQL DVD Store | 0.94 | 18 Mbit/s |

   An idle Linux or Windows guest needs 0.5-1.5 Mbit/s, mostly for timer interrupts. Table 2 (netperf, in Mbit/s, base/FT/logging) shows the cost on receive-heavy loads: 940/604/730 for receive over a 1 Gbit/s logging channel, 940/860/990 over 10 Gbit/s, and 940/855/42 and 940/935/60 for transmit. Executing disk reads on the backup cuts logging bandwidth from 12 to 3 Mbit/s (Oracle) and from 18 to 8 Mbit/s (MS-SQL), at about 4% and 1% lower throughput. Long-distance setups (1-100 km) may delay outputs by up to 20 ms. These figures let the rewritten note name the cost concretely instead of as an environment restriction. [quick-win]
4. **The Output Rule as a commit-before-externalize rule with a stated residual.** An external output waits until the record of the operation producing it is acknowledged by the replica. The primary continues executing and does not stop, unlike Bressoud and Schneider's prototype. Exactly-once output is explicitly not guaranteed without two-phase commit, and duplicates are left to TCP and applications. This is a worked instance for the select/call lemma's "commit behavior" obligation. It also supports the connect report's candidate synthesis that, under replay recovery, an effect is safe only if its triggering record is durable first, with the residual duplicate assigned to the receiver. [experiment]
5. **Interrupt position as the journal's encoding of asynchronous order.** Recording each asynchronous event with the instruction at which it was delivered fixes its order relative to the program by construction. This is one design answer to the note's open question on completion order. It depends on hardware performance counters and a single instruction stream, so it transfers poorly to concurrent agent calls. [just-a-reference]
6. **The mediation layer itself had to give up nondeterministic optimisations.** VM-FT disabled the hypervisor's asynchronous updates of network ring buffers. It traps to log them, uses bounce buffers against DMA races, and serialises racing disk IOs. Mediating at a lower layer therefore costs performance inside the mediator, a cost that does not show up as a restriction on guest code. [just-a-reference]

## Limitations (our opinion)

The evaluation does not test the failure path. There is no measured failover time, no failure injection, no measurement of duplicate or lost output at failover, and no long-distance run; the 1-100 km and 20 ms figures are projections. The performance numbers are four application ratios without variance, from a vendor describing its own product. The authors themselves note that idle time may hide FT overhead on the IO workloads. "Less than 10%" is a statement about these workloads, not a bound. Bandwidth for receive-heavy or disk-read-heavy applications can be "much higher", and netperf shows the logging channel becoming a bottleneck at 1 Gbit/s.

Only fail-stop failures are handled: failures detected before the failing server causes an incorrect externally visible action. Byzantine or silent corruption is out of scope. The split-brain solution depends on shared storage or, in the non-shared design, on an external tiebreaker or majority membership that the paper sketches but does not evaluate.

Two limits matter when using the paper against the replay note. First, "transparent to the guest" is a claim about guest software. It does not establish that the whole stack is free of a determinism obligation. The hypervisor developers carry the rule in full, and the product carries a hardware-model restriction (one virtual CPU). The paper therefore refutes "costs a restricted execution environment" only for the note's channel-access meaning of restriction, not for every meaning. Second, VM-FT replays continuously on a hot standby. It does not address re-executing a run later against a stored journal, so the note's fixed-program condition is not tested. The guest's code is part of the replicated memory and disk, and the paper does not discuss mismatched hypervisor versions between primary and backup.

## Recommended Next Action

Rewrite [Replay recovery puts its determinism rule on the environment owner](../theory/what-replay-recovery-demands-depends-on-journal-keys-and-mediation.md) using this ingest (via `cp-skill-revise` rewrite or `cp-skill-edit`). Replace "Moving it from the author to the host costs a restricted execution environment" with a cost claim that separates channel restriction from mediation at a lower layer, which costs overhead, bandwidth, output delay and sources of nondeterminism below the boundary such as multiprocessor shared memory. Qualify prediction 2's "running unrestricted native code" clause accordingly, and add VM-FT as a fifth case under "Applying the claim". Before citing figures, retain the quotes needed with `cp-skill-ground`: the hypervisor-capture sentence, the Output Rule, the exactly-once disclaimer, the uni-processor restriction and Table 1.
