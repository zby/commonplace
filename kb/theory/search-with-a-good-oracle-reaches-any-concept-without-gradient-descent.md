---
description: "Conditional possibility argument: enumeration covers every finitely encoded concept and a good oracle selects it, so further gradient descent is not necessary in principle. Needs no LLM. States what a good oracle is and what the claim excludes."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, continual-learning, discovery]
---

# Search with a good oracle reaches any concept without gradient descent

Take a system built from a search process and an oracle that judges candidate concepts. Nothing in it is trained by gradient descent while it works, and it does not run gradient descent to produce or to judge a candidate. With a good oracle, such a system can reach any concept that has a finite statement, in any form: a rule, an instruction, a program, or a network with its parameters.

The argument is short and needs no LLM. It addresses one reason sometimes given for continued training: that a system cannot otherwise produce a new concept. [Arguments that LLMs cannot form new concepts are about the model alone](./arguments-that-llms-cannot-form-new-concepts-are-about-the-model-alone.md) applies it to the best known of them. The claim is conditional on the oracle, and it gives no estimate of cost.

## The claim under test

Richard Sutton and Khurram Javed connect continued weight updates to forming concepts: "Well, so think of all the structuring and generation of new concepts that went into creating the large language models. All that is the weight learning. And you want to be able to continue doing that." ([Sutton and Javed](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim)

The passage does not say which learning method is needed, and it does not argue that nothing else could produce a new concept. The argument below is aimed at one possible ground for requiring continued training: that no other process could arrive at the concept.

The argument has two cases, and they answer different claims. For a concept stated as a rule or a program, the search can produce its text without changing any weights. For a concept held as parameters, the search reaches a new set of weights. So the argument does not show that weights never need to change. It shows that gradient descent is not the only way to arrive at new ones. It does not answer other grounds for requiring continued training, such as efficiency.

## The argument

1. **The system is composed.** [The deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md). Here the system has two parts: a search process that generates candidate concepts, and an oracle that judges them. Neither is trained by gradient descent while the system works.
2. **The search produces a statement of every concept.** Fix an interpretation general enough to express any program, such as a general-purpose programming language. A rule in natural language also needs a reader, and that reader is part of the interpretation. A concept that is represented in a finite digital state has a finite encoding under that interpretation. For a rule it is the text. For a network it includes the architecture and the parameters at finite precision; an array of parameters without the architecture specifies no computation. A fair enumeration of finite strings produces that encoding. This is about representation: it does not require that a reader could understand the statement. The enumeration has no fixed bound on time or storage across targets. Gradient descent is one way to find an encoding of the parametric kind. Enumeration is another, and in general far slower.
3. **A good oracle selects it.** Each candidate is judged against the system's evidence. Selection is assumed here, not derived: a good oracle is defined below as one that accepts a correct statement and no incorrect one. Fair enumeration with interleaved trials turns that judgment into finding.

For any class of problems that has a good oracle, a system with that oracle can reach the concepts the class needs, if they have a finite encoding, without gradient descent.

Step 2 is the limiting case of a general point: [evaluation cannot select a candidate that search never reaches](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md). Enumeration removes that limit for candidates. Finding the observations that separate them remains a search problem, which this argument assigns to the oracle.

## What a good oracle is

In this KB's terms an [oracle](./oracle-strength-spectrum.md) is any way to judge a result, and its [domain](./warranted-autonomy-is-bounded-by-oracle-domain.md) is the range of candidates it can warrant. A good oracle for a class of problems is one procedure that judges the candidates it is shown. For each problem in the class, it accepts at least one correct statement in finite time, never accepts an incorrect one, and has no answer key. [Discriminative power](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md) in the usual sense, accepting right answers more often than wrong ones, is not enough: an oracle can have it and still reject every statement of one particular target. Enumeration gives the search unlimited range and does nothing for the oracle's domain, so in this argument the oracle sets the limit. [The boundary of automation is the boundary of verification](./the-boundary-of-automation-is-the-boundary-of-verification.md) makes a related claim about cost: tasks become automatable when verification is cheap. The question here is whether an oracle can select the answer at all, whatever the cost.

A case where a good oracle plainly exists: the needed concept is a function on a finite set of inputs, and its correct outputs can be observed independently. Comparing a candidate's outputs on every input settles whether it behaves correctly. It does not identify one internal mechanism among those that behave the same. Here the observations already state the function, so the case shows only that the condition can be met. Factoring a composite number gives the search something to do: multiplication checks a proposed factor without holding one.

- **One procedure, no answer key.** The oracle is one procedure that works on targets it was not given. A judge that already holds the answer would pass while supplying the knowledge in dispute.
- **Permitted evidence.** The procedure may choose observations and experiments from those available to the system, and it judges their results. The system is open to the world: its evidence includes experiments, measurements and other physical data, and also reports such as publications and news. A statement the oracle cannot read, such as a network, is judged by running it. Running it supplies observations, not a verdict: two networks can agree on every permitted probe and differ elsewhere, so the oracle still needs evidence that separates incompatible answers. Running a candidate must not itself train anything by gradient descent; a candidate that can be judged only by such a run is outside the claim.
- **Selective enough.** For the problem at hand, the oracle accepts only statements of the needed concept. Returning a list that contains the answer but leaves the system unable to distinguish it from incompatible rivals is not selection.
- **Fair presentation (how search and oracle are combined).** Every candidate gets a trial, and trials are interleaved, so that an unending test of one does not block the rest. When the system's evidence or accepted concepts change, rejected and pending candidates are tried again. A concept whose prerequisites never come together is outside the claim.

Judging can require more than reading the candidate: developing it, running an experiment, or using it for a time, as when [system use selects theory fit without a fixed oracle](./system-use-selects-theory-fit-without-a-fixed-oracle.md). The argument treats all of that as part of the oracle.

## Where LLMs come in

The argument holds for any good oracle and for the slowest search. LLMs matter for two further claims, which are separate from it and can fail without touching it.

- **An LLM is a good oracle for the class of problems at issue.** This is what the proposal to use an LLM needs. A practical search could also use a mechanical judge.
- **An LLM makes the search fast enough.** An LLM can guide the search toward promising candidates. Guidance can change the order without sacrificing coverage. For example, alternate guided trials with successive steps of a fair enumeration.

Both are empirical and open. [Can fixed-weight systems form new concepts in localized forms?](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md) holds them, with the objections that make them hard.

## Objections

Each entry gives the objection, what it gets right, the reply, and what it leaves open.

**"Nothing has been learned. A program that prints every string would pass the same test."**
Right: enumeration by itself selects nothing. Reply: the proposal is search together with an oracle, never search alone. A printer has no oracle. It cannot say which of its outputs is the needed concept. The system can. Open: whether a good oracle exists.

**"Enumeration ignores the system's experience."**
Right: enumeration ignores experience, and produces every wrong account of it along with the right one. Reply: the oracle does not ignore it. A [proposal-selection loop](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md) can use experience in evaluation without using it in generation. Open: some rival accounts fit all the evidence at hand. The system must then choose an observation that separates them, before decisive evidence about that choice exists. That is [a search problem that even a perfect acceptance rule does not remove](./open-ended-improvement-allocates-search-before-evaluation.md).

**"The space is astronomically large. A possibility that needs longer than the universe has is no possibility."**
Right: nothing here makes exhaustive search practical, and the argument gives no cost estimate. Reply: it is a possibility argument and answers impossibility claims only. It is enough against a claim that the concept could not be produced even in principle. It does not answer a claim that no good oracle could select it. Beyond that, the dispute is about cost, where evidence can bear on it. Open: whether any guidance makes the search affordable.

**"Some concepts cannot be put into words. They exist only as learned features."**
Right: a skill may have no statement that a reader could follow. Reply: learned features in a digital system are numbers at finite precision, and with the architecture they have a finite encoding. The search produces it too. Open: cost, and here the objection is at its strongest. Even a network with just two choices for each of n parameters has 2ⁿ settings. Exhaustively testing them can be prohibitive.

**"Reaching parameters by search is weight learning under another name."**
Right: if the search returns a set of parameters and the system uses them, something's weights are new. Reply: the claim excludes a method and not a form. What is denied is that gradient descent is necessary while the system searches and judges. An oracle may owe its competence to earlier gradient descent; the argument does not show that it could be had without it. Open: nothing; the point is about what the claim says.

**"Gradient descent forms concepts far more efficiently than search with a judge."**
Right: for concepts held as parameters, gradient descent is the more efficient route. This note concedes that without citing a comparison. The 2ⁿ count above shows only that exhaustively testing parameter settings can be prohibitive, not how the two methods compare. For concepts that can be stated as rules or programs, gradient descent may also be more efficient. Reply: No reply is offered. The argument does not address efficiency. Open: this is the comparison that would settle the practical dispute, and this KB holds no measurement of it.

**"Reading a definition is not having the concept."**
Right: [stored or loaded knowledge does not guarantee that behavior changes](./knowledge-storage-does-not-imply-contextual-activation.md). Reply: the claim is that the concept is reached: a statement of it is produced and selected. Whether the system then recognizes when the concept applies, and applies it reliably and cheaply, is the subject of [the cost case for continued weight updates](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). Open: the cost of reliable use.

## Scope

- **Conditional on the oracle.** The claim does not assert that a good oracle exists. A fallible judge used in place of a good oracle becomes riskier as the search widens: more candidates mean more chances of a false acceptance, and [a false acceptance that is kept can compound](./false-positive-generation-is-filtered-before-retention.md). If no procedure can select the needed statements for a class of concepts from the permitted evidence, the argument establishes nothing for that class.
- **Possibility, not cost.** The claim is that the concept can be reached. It does not say how much the search or the judging would cost.
- **Reaching, not using.** A concept is reached when a statement of it is produced and selected. The claim does not say that the system will then recognize when the concept applies, or apply it reliably and cheaply.
- **Wider than the program that prompted it.** Commonplace studies learning in [localized forms](./definitions/representational-form.md#applying-the-labels), where a statement can be read and criticized. This argument says parametric concepts are reachable by search as well. It gives no reason to search for them that way. The choice of localized forms rests on cost and on what can be inspected, not on what is reachable.

---

Relevant Notes:

- [Can fixed-weight systems form new concepts in localized forms?](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md) — extends: holds the two empirical claims about LLMs that this argument leaves open
- [Arguments that LLMs cannot form new concepts are about the model alone](./arguments-that-llms-cannot-form-new-concepts-are-about-the-model-alone.md) — extends: applies this argument to the manifold and interpolation arguments
- [The deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md) — grounds: makes the composed system the thing whose reach is in question
- [A proposal-selection improvement loop requires search, evaluation, and operative retention](./a-proposal-selection-loop-requires-search-evaluation-and-retention.md) — grounds: separates search range from evaluation, the two limits this argument treats in turn
- [One case for continued weight updates rests on the recurring cost of using retained experience](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — contrasts: treats recognizing and applying an existing concept, which this claim excludes
- [Warranted autonomy is bounded by oracle domain](./warranted-autonomy-is-bounded-by-oracle-domain.md) — grounds: separates a generator's search range from the domain an oracle can warrant, the two things this argument treats apart
- [Oracle strength spectrum](./oracle-strength-spectrum.md) — grounds: says what an oracle is and how oracles differ in cost and reliability
- [Error correction works with above-chance oracles and decorrelated checks](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md) — grounds: states what discriminative power is
- [The boundary of automation is the boundary of verification](./the-boundary-of-automation-is-the-boundary-of-verification.md) — contrasts: ties automation to the cost of verification, where this argument asks only whether an oracle can select the answer
- [Open-ended improvement must allocate search before decisive evaluation is available](./open-ended-improvement-allocates-search-before-evaluation.md) — contrasts: argues that a perfect acceptance rule leaves the prior search problem
- [False-positive generation is filtered; false-positive acceptance becomes operative](./false-positive-generation-is-filtered-before-retention.md) — grounds: explains why a false acceptance becomes operative and can compound; that a wider search gives more chances of one is this note's own step
- [Knowledge storage does not imply contextual activation](./knowledge-storage-does-not-imply-contextual-activation.md) — grounds: separates having a definition available from behavior that changes
- [System use is an initial selection environment when theory fit lacks a fixed oracle](./system-use-selects-theory-fit-without-a-fixed-oracle.md) — mechanism: describes judging by use over time when no one-shot evaluator decides
