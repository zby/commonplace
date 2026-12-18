---
description: "The manifold, interpolation and inductive-closure arguments limit what a model generates by itself. Another generator can extend the search; external evidence can distinguish rivals. Leaves two empirical questions."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, continual-learning, discovery]
---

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

---

Relevant Notes:

- [Search with a good oracle reaches any concept without gradient descent](./search-with-a-good-oracle-reaches-any-concept-without-gradient-descent.md) — grounds: supplies the possibility argument for a composed system that this note applies to the manifold family
- [The deployed system, not the model alone, is the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md) — grounds: makes the composed system the thing whose reach is in question
- [Warranted autonomy is bounded by oracle domain](./warranted-autonomy-is-bounded-by-oracle-domain.md) — grounds: separates an oracle's domain from a generator's search range, the distinction the judgment question uses
- [Automated synthesis is missing good oracles](./automated-synthesis-is-missing-good-oracles.md) — grounds: offers the working diagnosis, for natural-language synthesis, that evaluating candidates is harder than generating them
- [Can fixed-weight systems form new concepts in localized forms?](./questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md) — extends: holds the judgment and speed questions that survive
- [Known-target discovery benchmarks show reachability, not discovery closure](./known-target-discovery-benchmarks-show-reachability-not-discovery.md) — extends: limits what a run of the pre-1915 test would show
- [Misra on why LLMs cannot discover new science (snapshot required)](../sources/misra-why-llms-cant-discover-new-science.ingest.md) — abstracted-from: states the manifold argument this note bounds, and its whole-interview silence on external non-LLM generators requires the local snapshot to verify
