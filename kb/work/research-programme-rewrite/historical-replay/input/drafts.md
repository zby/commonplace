```markdown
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
```

```markdown
# Arguments that LLMs cannot form new concepts are about the model alone

One family of arguments that LLMs cannot produce new concepts or new science says that a model stays within its training data. They speak of a manifold, of interpolation, or of recombination. At most they establish a limit on what a model generates by itself. The step under examination here is the further inference that no system containing an LLM can produce them. That step is not argued in the source below, and it does not follow: something other than the model can generate the candidates. Whether such a system reaches a concept then depends on its judge. Two empirical questions about the LLM's part remain, one about judgment and one about speed.

## The argument

Vishal Misra, a computer scientist at Columbia, gives the clearest statement in an a16z podcast interview. The passages below come from a third-party machine transcript. They are attributed to Misra by context, and the attribution was not checked against the audio.

Training, he says, reduces the world to manifolds: "as long as the LLM is going in, sort of traversing through these manifolds, it is confident and it can produce something which makes sense. The moment it sort of veers away from the manifold, then it starts hallucinating" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim). His summary formula is "the output of the LLM is the inductive closure of what it has been trained on" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim). His conclusion is "these models navigate, they do not create" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim).

His example is relativity: "any LLM that was trained on pre1915 physics would never have come up with a theory of relativity" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim). The reason he gives is "for that you have to go outside your training set" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim).

This picture may be true of the model alone. This KB does not dispute it.

## The step that fails

The wider conclusion needs one more step: from "the model does not generate it" to "a system containing the model cannot reach it". In a composed system two things can come from outside the model, and they play different roles.

- **External generation.** Something other than the model generates candidates. A search process can do it. An enumeration of finite strings has no manifold to stay on. The reply answers the argument read as a limit on which candidates are proposed. Read as a limit on which candidates can be recognized as right, the argument is answered only by a suitable judge. This breaks the inference from the model's range to the system's range. It does not show that the system reaches the concept; that also needs a good oracle, which is assumed here. [Search with a good oracle reaches any concept without gradient descent](./search-with-a-good-oracle-reaches-any-concept-without-gradient-descent.md) argues that such a search, paired with a good oracle, reaches any concept that has a finite statement. That argument needs no LLM.
- **External evidence.** The system is not closed over its training data. It takes in experiments, measurements and other physical data, and reports such as publications and news. Candidates are judged against that evidence, and it can separate rivals that the training data cannot. Evidence alone does not make the model able to propose either rival. A report that supplies the concept itself is acting as an external generator, and is not evidence that the system originated the concept.

Misra's own account lets new information enter through the prompt, though as input to generation rather than as evidence separating rivals: when the prompt contains something new, the model will "interpolate with what it has learned and what's there in the new prompt" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim).

## Conversation can already be composition

A limit on the model alone does not describe every use. In a conversation with an LLM, a person can choose among the outputs and can propose alternatives. The two acts differ. A person who chooses among outputs adds a judge, and a judge cannot select a candidate that was never produced. A person who proposes an alternative adds a generator. The second is what matters for the manifold argument, because it adds candidates the model did not propose. Evaluating reach therefore concerns the composed system, just as [the deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md) for evaluating behavior. The mere presence of a decoding loop around the model changes nothing.

## What the source's remedy shows

Misra's remedy is "we need a new architecture to sit on top of LLMs" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim). An architecture on top of an LLM is a composed system. So he does not hold that every system containing an LLM is bound by the model's limit. That does not concede the proposal examined here, and it does not weaken his claim about the model.

The interview does extend the limit to one model feeding on its own output and to several LLMs talking to each other with no external information: beyond unrolling algorithms they hold, Misra says, "these models can only sort of generate what they have been trained on" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim). In those compositions every generator is still an LLM. The interview does not address a system in which something other than an LLM generates candidates and the model only judges them.

## A boundary the argument does not draw

Misra does not hold that a model only repeats what it saw. He describes the model as representing some rows of a table of cases and says "some of these rows are able to help fill out some of the missing rows" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim), because for a task such as multiplication "it has those algorithms embedded in them. You just need to unroll them" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim). Multiplication is his only example.

So "only recombines" is too weak a paraphrase of his position. Running an algorithm the model holds can yield cases nobody has seen, and the interview supplies no test that divides that from creation. The argument depends on that boundary and does not draw it. In this KB's reading, enumeration is also a computation, so the closure claim and the composed-system argument cannot be compared on a common footing until that boundary is drawn.

## What survives

Two empirical questions about the LLM's part remain. A poor judge can prevent selection altogether. Slow search can put a candidate beyond a given budget.

- **Judgment.** An LLM used as the oracle may judge poorly a proposal that lies far from its training data. This is a claim about the oracle's domain, which [is distinct from the generator's search range](./warranted-autonomy-is-bounded-by-oracle-domain.md). The search can produce a candidate that lies outside the domain, and the system then cannot be trusted to accept it. The system can warrant only what its judge can assess. This is where the original argument keeps its force: another generator removes the model's limits from generation, not from judgment, so unreliability far from training data is also a reason to doubt the model as judge there. That matches this KB's working diagnosis for natural-language synthesis, that [generating candidates is easy and evaluating them is the hard part](./automated-synthesis-is-missing-good-oracles.md).
- **Speed.** If a model proposes only what lies near its training data, its guidance may give no help with distant concepts. This is a risk and not a deduction: proposing nearby candidates does not guarantee a useful ordering even nearby, and it does not exclude reaching distant concepts through intermediate steps. It would limit the speed-up. It does not limit what can be reached, provided the guided search still gives every candidate a trial.

[Can fixed-weight systems form new concepts in localized forms?](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md) holds both questions.

Misra's relativity example is a test that he asserts and has not run. A training cutoff does not by itself fix what the training data contained. If such a test were run, [a known-target benchmark would show reachability, not discovery](./known-target-discovery-benchmarks-show-reachability-not-discovery.md).

## Scope

- The note does not say whether the manifold picture is true of models alone.
- It makes no claim about cost.
- It does not show that any current system has formed a new concept.
- It does not meet the source's own test. Asked what would change his mind, Misra says "if LLMs really created this new manifold, then I would be convinced" ([Misra](../sources/misra-why-llms-cant-discover-new-science.ingest.md), verbatim). That asks for a demonstration. This note offers an argument about what the manifold picture implies, and no demonstration.
- The reply shows only that the inference is invalid; it does not show that the LLM contributes anything to such a system's success.
- It covers the manifold, interpolation and recombination family of arguments. An argument that no oracle can exist for some class of concepts is a different argument, and the judgment question above is where it belongs.
```
