---
description: "MeTTa programs can query their own rules. A change to how the host matcher reads a comma broke a developer’s code, illustrating what rule inspection alone can miss."
source: https://arxiv.org/abs/2310.18318
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 55d954d1c884756952db92324f29e3c4c1103e2603344fa3cdc47a100a3aeb40
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [OpenCog Hyperon, Atomspace, MeTTa, CogPrime]
tags: [architecture, reflection, self-improving-systems, learning-theory, improvement-loop]
learning_claims: true
---

# Ingest: OpenCog Hyperon — A Framework for AGI at the Human Level and Beyond

## Classification

This [2023 research overview](https://arxiv.org/abs/2310.18318) presents a cognitive architecture, worked programming examples and early prototype reports. Lead author Ben Goertzel and fellow OpenCog contributors give a first-hand account of design decisions, including problems with the predecessor system. Several authors also describe their commercial interests in Hyperon.

## Summary

Hyperon moves much of OpenCog Classic’s pattern-matching control into MeTTa, a language whose programs share a graph called Atomspace with the facts they use. A program can query and replace the equalities the interpreter uses to evaluate expressions. The same queries do not expose the host code that implements pattern matching (§§3.1.2, 3.1.4). The authors distinguish this platform from CogPrime, their design for coordinating reasoning, attention and program synthesis. A stalled process would translate its intermediate results into a form another process could use to help. The paper describes early prototypes and proposes how the system might eventually improve its reasoning and redesign itself.

## Contribution assessment (our opinion)

The team reports an advance over Classic in its unfinished port of Probabilistic Logic Networks (PLN). A brute-force MeTTa program could chain rules and run direct evidence rules backward, starting from a desired conclusion to seek supporting premises (§4.3.4). That flexibility matters because the same rules can serve different directions of search. The authors expected a future version of MeTTa to let programmers override the interpreter’s reduction step to prioritize or discard alternatives. The brute-force result does not demonstrate that control.

## Quotes

> by combining non-determinism and unification, which MeTTa possesses, we were able to implement a brute force omniward chainer with just a few lines of code [GYa] . Then use that chainer as the underlying engine of a port in-progress of PLN. Today, we can already do things what we were never able to do with OpenCog Classic, such that running direct evidence 63 rules backward.
> --- `kb/sources/.snapshots/opencog-hyperon-framework-for-agi.md` @ `sha256:55d954d1c884756952db92324f29e3c4c1103e2603344fa3cdc47a100a3aeb40` — §4.3.4, pp. 62–63

> The requirement of a programmable inference control is expected to be realized once minimal-MeTTa is completed, which should enable a human or machine programmer to overwrite the reduction step (as in beta-reduction) and interject any conditional to prune or prioritize non-deterministic reduction.
> --- `kb/sources/.snapshots/opencog-hyperon-framework-for-agi.md` @ `sha256:55d954d1c884756952db92324f29e3c4c1103e2603344fa3cdc47a100a3aeb40` — §4.3.4, p. 63

## Connections Found

The operation used to inspect Atomspace illustrates a limit on [reflective coverage](../theory/reflective-coverage-is-graded-across-representational-forms.md). A developer used a comma to denote a pair. The authors report that a change to the host implementation of `match` made the comma signal a compound query and broke the developer’s code (§3.1.4). An inspector could find the old pair patterns without discovering their new meaning. Unless the stored rules also describe or exhibit the new convention, detecting it takes another check, such as running a pair query.

## Learning Claims (our opinion)

The authors propose mining successful and failed inference traces. PLN would generalize the patterns into rules about which steps to try in which contexts. To guide proofs that rewriting the system would help, the method needs a first successful proof. The authors suggest starting with a simple parameter change or transferring strategies from ordinary proofs (§§4.3.4, 4.6.1).

Under the [theory builder](../theory/definitions/theory-builder.md) conditions, a mined rule would state an identifiable claim and guide later search by prioritizing steps. The worked MeTTa examples show how a stated implication yields a conclusion (§3.1.2), not how the software uses a mined rule. A failed search alone does not identify which recommendation was wrong. The proposal shows neither criticism of a specific recommendation carried into the next attempt nor evidence that retained guidance changed later searches or improved their results.

Even faster search under learned priorities would not vindicate [choices held fixed during search](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), such as the matcher’s conventions. The separate GOLEM proposal (§4.6) would widen revision to the base program itself, testing candidates against high-level goals before installation and allowing rollback afterward.

## Extractable Value

1. **Check what the inspector assumes.** Which symbols does the operation that queries the KB reserve? Where would a change to that list be detected? [quick-win]
2. **Decide what to pass to an agent taking over a stalled task.** CogPrime’s proposal (§4.1) suggests giving the same replacement agent either the original task alone or the task plus the first agent’s intermediate results. Compare completion rates at equal total cost, including translation. [experiment]

## Limitations (our opinion)

The team tested the distributed Atomspace in isolation with 300 million graph elements on five servers and simple algorithms running locally (§3.3.1). It reports no latency distribution or comparison with another layout. Integration of the interpreter’s local cache was still planned. The trial leaves open how cheaply concurrent reasoning processes could exchange state at that scale. The brute-force chainer likewise shows no learned control over search or gain over a fixed heuristic.

## Recommended Next Action

Add the reported `match` comma breakage to [Reflective coverage is graded across representational forms](../theory/reflective-coverage-is-graded-across-representational-forms.md) to show why inspecting a stored rule and testing the operation that reads it answer different questions.
