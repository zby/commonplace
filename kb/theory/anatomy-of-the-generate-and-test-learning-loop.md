---
description: "Generate-and-test learning — candidates generated, evaluated with possible non-adoption, and accepted changes made operative — requires search, reject-capable evaluation, and operative retention"
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [self-improving-systems, improvement-loop, learning-theory]
---

# Generate-and-test learning requires search, evaluation, and operative retention

<!-- Maintenance: apply the [loop checks](./definitions/generate-and-test-learning-checks.md)
when revising the mechanism or its boundary. -->

A **generate-and-test learning loop** generates candidate changes, evaluates them with a possibility of rejection and makes accepted changes operative. It is the mechanism of [generate-and-test learning](./definitions/generate-and-test-learning.md). Describing an update as a choice among alternatives does not establish that this loop runs. In a **direct update**, evidence determines the change without a proposal facing rejection. A direct update that is retained and used is the degenerate case of generate-and-test learning: its test is a no-operation. This note describes the unqualified case, in which a test can reject. A [self-improving system](./definitions/self-improving-system.md) needs changes responsive to evidence bearing on an improvement objective, not necessarily a generate-and-test learning loop.

A generate-and-test learning loop requires three functions: **search** brings a candidate change into consideration, **evaluation** supplies grounds for accepting or rejecting it, and **operative retention** preserves an accepted change with behavioral authority. Remove any one and the loop does not close — a change nobody proposed, nobody could reject, or nobody will ever act on. Without retention nothing is learned. With retention but without possible rejection, a change the system produced is only the degenerate case.

The loop is therefore narrower than self-modification. A blind, accidental, or unconditional rewrite may change later behavior without applying any criterion; a transient rewrite may fail to preserve the result. Both can count as self-modification, but neither closes a generate-and-test learning loop. Conversely, the three functions can close the loop in a system that is not reflective at all.

A terminology note: the concept descends from Ashby's **adaptation** — his ultrastable system, examined below, is the conceptual ancestor even though it is a degenerate case — but it is named for what the loop does rather than by his word for it. Everyday adaptation is transient compensation, an eye adjusting to the dark, and retains nothing; retention is one of the three requirements. Where this note says *adaptation* or *adaptive*, it means Ashby's phenomenon. The architecture described here is named **generate-and-test learning** throughout.

A [reflective system](./definitions/reflective-system.md) supplies one possible causal path into this loop. Through **intercession** — an operation that changes the system through its causally connected self-representation — it can modify a represented aspect of itself. Making that path available does not itself provide search, evaluation, or retention.

Reflective change also need not pass a test. A directly determined update can land on a self-representation as readily as on an opaque substrate — evidence can revise an explicit policy or a recorded lesson with nothing rejectable anywhere in the path — so neither a direct update nor a generate-and-test learning loop is the general form of reflective improvement.

## Search determines what enters consideration

Search brings an unrealized change under consideration. It may include:

- detecting a problem, opportunity, or adaptation signal;
- selecting the aspect and operation to change;
- generating one or more candidates;
- allocating effort and deciding when to stop or escalate.

At minimum, search must produce a candidate from a space in which other possible changes remain unrealized. It need not compare several candidates at once or operate autonomously. A maintainer may choose the problem, a model may draft a candidate, and a script may enumerate alternatives within one declared socio-technical loop. Assigning those functions establishes the loop's boundary; it does not make the loop reflective.

Search range and evaluation strength impose distinct limits:

> Evaluation cannot select a candidate that search never reaches.

Holding the generator and its inputs fixed, a more accurate verdict cannot add a candidate to the set it judges. Work carried out to reach a verdict — modeling as well as proof — can nevertheless suggest another candidate. When it does, that process performs search as well as evaluation, which the decomposition allows. This is a specific way [earlier evaluation can guide later search](./open-ended-improvement-allocates-search-before-evaluation.md#scope): the reasoning, not the verdict, carries the guidance, so a new candidate can arise before any verdict or rejection. While modeling the [SCION forwarding protocol](../sources/protocols-to-code-scion-router.ingest.md) and proving its path properties, the verification team noticed an additional intra-segment check that yielded a stronger loop-freedom guarantee. In the [seL4 microkernel](../sources/comprehensive-formal-verification-of-an-os-microkernel.ingest.md), knowledge of invariants from verification similarly shaped a candidate, reducing an optimization patch from about twenty lines to one.

[Automating KB learning is an open problem](./questions/what-gaps-remain-in-our-learning-loop.md) gives one concrete search space—extract, split, synthesize, relink, regroup, reformulate, retire—whose judgment-heavy parts remain substantially human-driven.

## Evaluation determines which changes may remain operative

Evaluation judges whether a proposed or already applied change makes later work better. A check on a necessary condition, such as syntax, viability or feasibility, counts as a first filter: it refuses candidates that cannot make later work better and shows nothing about the rest. Its result must be able to affect selection, rollback, or continued retention. Evaluation is non-vacuous only if some possible result permits rejection: an unconditional trigger is not an evaluator merely because it precedes a transition, and a conditional trigger whose only effect is to launch the next variation is not one either. The verdict must control an operation distinct from producing the next candidate — select, discard, block, roll back — so that rejecting a change and merely changing again are different events in the mechanism.

Ask what the verdict controls. A validator can block a patch. A ranking can rule out one checkpoint even if a replacement must win. Neither multiple measures nor a separate actor or stage is required. A single judgment that an observation is worth recording can decide whether to record it. By contrast, five bug reports may trigger drafting a rule without evaluating the text that gets installed.

The rejection test concerns the proposals the decision is specified to handle. Suppose installation requires compiler approval and the compiler can reject source text with syntax errors. That satisfies the rejection condition even if the current generator guarantees valid syntax. The check cannot filter this generator's output. A history of successful compilations alone does not establish that guarantee. If the interface itself admits only syntactically valid programs, a syntax check alone cannot reject anything in its domain and fails the test.

**Oracle** is shorthand for the component or procedure that supplies the evidence or judgment. It may be a proof system, test, validator, empirical measurement, rubric, model evaluator, human review, or some combination. The [oracle-strength spectrum](./oracle-strength-spectrum.md) grades these mechanisms, while [the boundary of automation is the boundary of verification](./the-boundary-of-automation-is-the-boundary-of-verification.md) explains why constructing an adequate oracle is often harder than generating candidates.

Any judgment remains scoped to what the check establishes. An oracle may accept a candidate under specified criteria without establishing that the change is globally beneficial. Search and evaluation may be performed by the same person or process, but they fail in different ways and improve by different means. They are analytically separable rather than independent: automating one changes the load on the other.

## Operative retention makes the change consequential

Acceptance alone does not make a change consequential. Operative retention combines persistence with a consumption path through which the retained result can affect later behavior. In [behavioral authority](./definitions/behavioral-authority.md) terms, the change needs a **consumer**, a **channel**, and a **force**. The store need not be readable: a checkpoint used for later predictions can carry a change just as a handbook used in later reviews can.

- A reviewed note that no future reader or prompt-assembly step loads has no consumer.
- An approved patch that is never merged has no channel.
- A generated validator that no command invokes has no force.

In each case, search ran and evaluation passed, but the generate-and-test learning loop remained open: the artifact exists without becoming behaviorally consequential.

Artifact labels do not decide whether retention is operative. A knowledge artifact consumed as evidence or advice can affect later behavior, while a nominal system-definition artifact with no consumer cannot. Trace the [consumption path](./definitions/behavioral-authority.md#scope) that can affect the objective within the declared horizon. Identify the consumer, channel and force at each step.

For self-improvement, the accepted change must reach the system's own [behavior-determining organization](./definitions/behavior-determining-organization.md). Promotion into instruction, enforcement, or configuration is one way to strengthen that path, and may itself run as another instance of generate-and-test learning — [the two-layer execution system](./theory-and-methodology-form-a-two-layer-execution-system.md) develops that promotion architecture, with recurrence as the trigger, pre-promotion verification as the gate, and methodology growth plus a coverage-test update as retention — but it is not universally required for reflective or operative change.

## Repetition does not establish cumulativity

A generate-and-test learning loop can repeat on a timer or fresh request without using anything retained by an earlier iteration. Whether later improvement consumes or preserves earlier improvement-relevant information is **cumulativity**, whose criterion and counterexamples belong to [the informational-dependence test on the retained result](./accumulation-counts-dependence-through-the-retained-result.md). Retained rationale can provide that dependence when later search or evaluation actually consumes it. [Design rationale management in Commonplace](../reference/design-rationale-management.md) documents the retention surfaces from which such a path could draw, not a demonstrated consumption path.

## Boundary cases clarify the claim

Cybernetician W. Ross Ashby's ultrastable system marks the edge of the unqualified case from the degenerate side, and that placement follows from the evaluation criterion above, not from a missing component. [Ashby's primary account](../sources/ashby-design-for-a-brain-1960.ingest.md) says an unsuccessful trial changes the way of behaving while a successful one is retained. In the electromechanical Homeostat, an out-of-limit current makes the uniselector move to new values while an in-limit current leaves it in place, and the next values have no special relation to the incumbent or the problem. On this note's analysis, that transition both discards the incumbent configuration and produces its successor — rejection is not an operation distinct from generation — and a configuration that restores viability persists through equilibrium, with nothing whose function is to accept it. The functions collapse into one trigger, so under the definitions here the machine is a non-reflective, **viability-triggered** [self-improving system](./definitions/self-improving-system.md) whose switching is a degenerate case of generate-and-test learning: it replaces configurations without separate refusal.

The [chapter-focused interpretation of Ashby](../sources/ashby-design-for-a-brain-ultrastability.md) develops a functional variation–selection–retention reading: configurations vary, viability determines whether variation continues, and the survivor persists through non-displacement. That reading is an analyst's reconstruction, not architecture, and its value is to mark the floor of each function — search as a draw from a random-number table bearing no relation to the problem, evaluation as a one-bit viability boundary that ranks nothing, retention as equilibrium, a configuration surviving because nothing is left to displace it. Read this way, the Homeostat is the cheapest demonstration of what a stronger generator and a real oracle actually buy. Reflection is still not a premise of the decomposition. An evolutionary strategy that keeps only selected survivors supplies the genuine non-reflective instance: it runs an explicit generate-and-test learning loop over parameters nothing inside it can read.

Online gradient descent with unconditional steps supplies another degenerate case: after receiving each cost function, [Zinkevich's Greedy Projection computes the next vector directly](../sources/zinkevich-online-convex-programming.ingest.md); that update step contains no candidate-adoption decision. [Gödel machines](./goedel-machines-are-a-proof-governed-case-of-self-modification.md) sit on the other side at its formal extreme, a proof-mediated gate rather than none at all; that architecture is developed in their own note.

Reflection is a separate axis from this exclusion: the Homeostat is also non-reflective, and [what that costs is addressability, not category membership](./reflection-buys-addressability.md) — evidence-responsive operative change to the system's own organization, with or without a self-representation and with or without a gate, is what makes a [self-improving system](./definitions/self-improving-system.md).

## What the decomposition claims

The three functions are analytically separable, not architecturally separate. One process may perform several of them — a maintainer who drafts a fix, checks it against a criterion, and merges it only if it passes performs all three — and evaluation may run before a candidate becomes operative or after. Where they collapse into a single evidence-triggered transition, as in the Homeostat, a test that can reject is not weakly present; it is absent, and the case is degenerate. The decomposition specifies what the loop must accomplish, not a sequence, a component diagram, or a division of labour. Its use is diagnostic: when no change gets from proposal through a verdict into later use, ask first which of the three functions is missing. A loop that closes and still yields nothing useful has a different cause, such as search that is too narrow.

The neighboring self-adaptive-systems literature supplies a comparison, not this vocabulary. Kephart and Chess describe an autonomic manager coupled to a managed element, monitoring it and its environment and analyzing, planning, and executing in response: "an autonomic element will typically consist of one or more managed elements coupled with a single autonomic manager" ([The Vision of Autonomic Computing, IEEE Computer p. 44](../sources/the-vision-of-autonomic-computing.ingest.md), verbatim). Weyns calls MAPE-K a reference model for a managing system: "MAPE-K's power is its intuitive structure of the different functions that are involved in realising the feedback control loop in a self-adaptive system" ([Software Engineering of Self-Adaptive Systems, Section 3.1](../sources/weyns-software-engineering-self-adaptive-systems-tour.ingest.md), verbatim). A later systematic review reports that the semantics of the managing system and the managed system remain underspecified — "a more specific semantics of these two components is still missing" ([Defining Self-adaptive Systems, Section IV-A](../sources/defining-self-adaptive-systems-systematic-literature-review.ingest.md), verbatim) — and that the field still lacks unified definitions. These sources establish an engineering feedback-loop tradition, but they do not establish the search–evaluation–operative-retention decomposition or its reject-capable boundary.

The decomposition of generate-and-test learning is therefore Commonplace's conceptual model of one architecture, with the [category membership question](./definitions/self-improving-system.md) settled elsewhere. It does not claim to define every form of adaptation or self-improvement, and its three functions are not presented as established field vocabulary.

## Open Questions

- Whether search range can be measured or bounded for a socio-technical loop in the way oracle strength can be graded.
- Whether a fallible evaluator can govern changes to its own acceptance criteria without either an external criterion or the axiomatization that buys formal closure.

---

Relevant Notes:

- [Reflective system](./definitions/reflective-system.md) — contrasts: reflection is structural and supplies one causal path into the loop; neither property implies the other
- [False-positive generation is filtered; false-positive acceptance becomes operative](./false-positive-generation-is-filtered-before-retention.md) — extends: the two functions fail asymmetrically because evaluation is the terminal filter
- [Actionable methodology](./definitions/actionable-methodology.md) — grounds: the operator, available operations, and setting that make a criterion usable in the loop
- [A methodology governs its own extension only as far as it settles the meta-decisions it raises](./a-methodology-governs-its-own-extension-only-as-far-as-it-settles.md) — extends: asks whether a system's methodology governs changes to its own change process
- [Gödel machines are a proof-governed case of reflective self-modification](./goedel-machines-are-a-proof-governed-case-of-self-modification.md) — exemplifies: realizes the three functions under a formal acceptance gate
- [Commonplace as a reflective system](./evidence/commonplace-as-a-reflective-system.md) — evidenced-by: traces the functions through an observed repository change loop
- [Schmidhuber, Gödel Machines](../sources/goedel-machines-schmidhuber.ingest.md) — evidenced-by: supplies the proof-governed limit case
- [Self-improving system](./definitions/self-improving-system.md) — grounds: the category that contains the case where a system tests its own changes — membership requires evidence-responsive operative change, not the gate architecture
- [Reflection buys addressability](./reflection-buys-addressability.md) — extends: what routing the loop through a self-representation adds to bare retention
- [Behavioral authority](./definitions/behavioral-authority.md) — grounds: the consumer/channel/force vocabulary the two force families specialize
- [Methodology with incomplete coverage and its live theory fallback form a two-layer execution system](./theory-and-methodology-form-a-two-layer-execution-system.md) — mechanism: the developed architecture of retention-strengthening promotion — recurrence as trigger, verification as reject-capable gate, coverage-test update as retention
