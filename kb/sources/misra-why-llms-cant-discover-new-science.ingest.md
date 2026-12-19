---
description: "Misra's interview statement that LLM output is the inductive closure of training data: models navigate Bayesian manifolds and cannot create new science. Claims concern model generation only; no composed search-plus-judge system is addressed."
source: https://a16z.com/podcast/columbia-cs-professor-why-llms-cant-discover-new-science/
captured: "2026-12-18"
capture: curl+embedded-json-third-party-transcript
capture_scope: full-source
genre: conceptual-essay
snapshot_sha256: cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3
ingested: "2026-12-18"
occasion: "Wanted as the standard statement of the argument that LLMs only move within the manifold of their training data and so cannot produce new science, for the theory note search-with-a-good-oracle-reaches-any-concept-without-gradient-descent (objection entries on interpolation/manifold and on recombination) and for known-target-discovery-benchmarks-show-reachability-not-discovery (the pre-1915 physics / relativity thought experiment). Establish: (1) how Misra himself states the manifold argument; (2) whether the argument is only about what the model generates, or whether he anywhere addresses a composed system in which something other than the model generates candidates (search, enumeration, agents, tools) and the model only judges or selects them; (3) the relativity example in his words; (4) what he says would be needed to get beyond the manifold. Fidelity caution: the transcript is a third-party machine transcript with speakers labelled only A-D; three people speak (Vishal Misra, Martin Casado, Erik Torenberg) and hosts often restate claims made by Misra. Quote wording only where the speaker is clear from context, and state in the report that attribution is by context and unchecked against audio."
type: types/ingest-report.md
learning_claims: true
domains: [bayesian-manifold, inductive-closure, llm-limits, in-context-learning]
tags: [learning-theory, discovery]
---

# Ingest: Misra on why LLMs cannot discover new science

## Classification

The source is a podcast interview in which one guest advances a single thesis and the hosts mostly restate and affirm it. Its evidential kind is a stated theoretical position, not an experiment or a derivation. The formal papers the guest refers to are not part of the capture.
Author: Vishal Misra is a Columbia computer science professor with a networking and modelling background. He reports building a retrieval-augmented cricket query system on GPT-3 in 2020 and 2021, and says his formal models of LLMs grew from trying to explain why it worked. Martin Casado and Erik Torenberg speak for a16z, which published the episode and hosts Misra's Token Probe tool.

Attribution in this report is by context. The transcript is a third-party machine transcript that labels speakers only A to D. Speaker A is read as Misra because that speaker tells the cricket and Columbia history in the first person and is addressed as Vishal. Speaker D is read as Casado and Speaker C as Torenberg. None of this was checked against the audio.

## Summary

Misra argues that an LLM produces a next-token distribution and that training compresses a vast, sparse prompt-to-distribution matrix into what he calls Bayesian manifolds. Inside a manifold the model is confident and coherent; off it the model hallucinates. In-context learning is, on his account, Bayesian updating with the prompt as evidence, and chain-of-thought works because it breaks a problem into steps the model has seen, each with low prediction entropy. From this he concludes that the output of an LLM is "the inductive closure of what it has been trained on" (28:22): the model can unroll algorithms it holds and connect known results, as in Olympiad mathematics, but cannot produce relativity from pre-1915 physics, quantum mechanics, or Gödel's incompleteness theorem. He defines AGI as a system that creates new manifolds, says more data, compute and modalities only smooth the existing ones, and calls for a new architecture on top of LLMs. The interview states the position clearly and gives no experiment, derivation or operational test for it.

## Quotes

> It sort of reduces the world into these Bayesian manifolds. Yeah. And as long as the LLM is going in, sort of traversing through these manifolds, it is confident and it can produce something which makes sense. The moment it sort of veers away from the manifold, then it starts hallucinating and starts spotting nonsense.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:96-96` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:03:28

> Whenever you give the prompt, something New, then it'll try to interpolate with what it has learned and what's there in the new prompt and come up with a new distribution.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:152-152` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:21:17

> So another phrase that we have been using recently is the output of the LLM is the inductive closure of what it has been trained on.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:168-168` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:28:22

> So any model, any LLM that was trained on pre1915 physics would never have come up with a theory of relativity. Einstein had to sort of reject the Newtonian physics and come up with this space time continuum. He completely rewrote the rules. So that is an example of AGI where you are generating or generating new knowledge.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:180-180` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:30:26; similar wording also opens the episode as a cold-open clip

> And for that you have to go outside your training set. Similarly, you know, any LLM that was trained on it would not have come up with quantum mechanics.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:184-184` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:31:04, continuing the relativity example

> So right now these models navigate, they do not create.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:192-192` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:33:46

> I personally think that we need a new architecture. The more data that we have, the more compute we have, we'll get maybe smoother manifold.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:196-196` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:35:14

> I think we need a new architecture to sit on top of LLMs to reach AGI.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:208-208` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:36:46

> And just throwing new data will not do it. It'll just smoothen out the already existing manifolds.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:208-208` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:36:46

> So like I said, these models represent a subset of the rows, so a subset of the Rows are represented, but some of these rows are able to help fill out some of the missing rows. For instance, if the model knows how to do multiplication, doing the step by step, then every row that is corresponding to, let's say 769 times 125 or whatever, all those things, it can fill out the answer because it has those algorithms embedded in them. You just need to unroll them.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:172-172` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:29:19; speaker attribution by context, unchecked against audio

> you have to constantly babysit these models. So the day an LLM can create a large software project without any babysitting is the day I'll be a little bit convinced that it's towards easier. But again, I don't think it'll be able to create new science. If it does, that's when I'll be convinced.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:250-250` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:44:31, answering Speaker C's question about what would make him reevaluate; "towards easier" is a recognition error kept verbatim; attribution by context, unchecked against audio

> But essentially if LLMs really created this new manifold, then I would be convinced. But so far they have just gotten better at navigating the existing manifold, the existing training set, which is hugely powerful.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:258-258` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:47:07; attribution by context, unchecked against audio

> Well, actually, you know what's kind of interesting is like often most people agree that if you have one LLM and you just feed the output and the input like it's not going to do anything. But then often people will say, well, what if you have two LLM, you have no external information, but you have two LLMs talking to each other, maybe they can improve each other and then you can have like, you know, a takeoff scenario. But again, you even address this even in the case of like n number of LLMs using kind of the matrix model to show that like you just aren't getting any information. Entropy.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:170-170` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker D turn at 00:28:47; speaker attribution by context, unchecked against audio

> Yeah. So you can represent the sort of information contained in these models. And let's go back to that matrix analogy that I have, the matrix abstraction.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:172-172` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:29:19, answering Speaker D at 00:28:47; speaker attribution by context, unchecked against audio

> So it can sort of self improve up to a point. But beyond a point, these models can only sort of generate what they have been trained on.
> --- `kb/sources/.snapshots/misra-why-llms-cant-discover-new-science.md:176-176` @ `sha256:cac0b80dccbd08cd4ace11066bfe66399b82def74b1a74ff960477363b74ccb3` — Speaker A turn at 00:30:10, concluding the answer to Speaker D at 00:28:47; speaker attribution by context, unchecked against audio

## Connections Found

For the occasion, the source's role is the stated position that [Arguments that LLMs cannot form new concepts are about the model alone](../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md) examines. That note quotes it as the clearest statement of the manifold argument and applies to it the possibility argument in [Search with a good oracle reaches any concept without gradient descent](../theory/generate-and-verify-reaches-any-finite-configuration.md). The source states the picture and does not establish it; it addresses compositions in which the model remains the generator and is silent on one where something else generates and the model only judges. Misra never says that concept formation needs gradient descent or continued weight updates; his remedy is a different architecture, so he is not a source for that exact claim.

The pre-1915 thought experiment **compares with** [Known-target discovery benchmarks show reachability, not discovery](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md) on what recovering a known result shows. Misra's test has the form of a backcast benchmark with a temporal cutoff, and he asserts its outcome without running it. He reads known-answer Olympiad success as mere chaining of known results, which agrees with the note. He also treats a model arriving at relativity as proof of creation, which the note would count only as reachability from supplied ingredients.

Two further comparisons are settled. The Olympiad passage is a practitioner statement of the distinction in [Does LLM guidance speed up the search for new concepts?](../theory/questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md#who-supplied-the-distinction) between compositional uptake and origination, and his relativity example is a concrete case for that open question. The source also **compares with** [Automated synthesis is missing good oracles](../theory/automated-synthesis-is-missing-good-oracles.md) and the [Ord hyperpolation ingest](./interpolation-extrapolation-hyperpolation.ingest.md) on where the limit on machine origination sits: Misra puts it in generation and architecture and names no evaluator, while those two put it in evaluating candidates that lie off the known region.

Two sources in this collection pose the same relativity question. Misra's argument **compares with** [LLMs can't jump](./llms-cant-jump.ingest.md) on why a model confined to pre-discovery knowledge could not originate general relativity: Misra attributes the limit to generation inside a Bayesian manifold and asks for a new architecture, while that paper attributes it to missing sensory-grounded abduction and asks for action-controllable world models. They agree on the example and differ on mechanism and remedy. It also **compares with** [Hot Take: LLM can 'jump'](./hot-take-llm-can-jump.ingest.md), the nearest counterpoint: that reply offers a later-knowledge route to general relativity and concedes that this shows reconstruction, not prospective invention, which is the reachability-versus-discovery distinction seen from the other side.

A narrower comparison is with [Structured-prompt gains do not establish training-distribution selection](../theory/structured-prompt-gains-do-not-establish-distribution-selection.md): Misra's entropy-reduction account of chain-of-thought is one more untested rival mechanism beside those the note lists.

## Learning Claims (our opinion)

**The source's mechanism.** Training leaves the model with a compressed representation of a subset of rows of a prompt-to-next-token matrix. At inference the model interpolates from those rows and uses the prompt as evidence to compute a Bayesian posterior over the next token. Misra holds that in-context learning and ordinary continuation are the same process: the few-shot examples of his own DSL were never marked as examples, yet the model completed new queries correctly. On self-improvement he grants one case and denies the rest. A model can fill in rows it never saw when it holds an algorithm that produces them, such as stepwise multiplication. Beyond that, he says, "these models can only sort of generate what they have been trained on" (30:10), whether one model feeds itself or several models talk to each other.

**Mapping.** "Learning" in the source covers training and in-context adaptation. Neither is a retained change made by the deployed system, so the Commonplace sense of learning applies to almost nothing he describes. The nearest fit is his own cricket system: a human-written store of about 1,500 natural-language examples, of which six or seven are retrieved into each prompt. "Manifold" and "inductive closure" have no Commonplace counterpart and are not defined in the interview. The closest local distinction is the effective update space in [Learning inside a fixed decomposition inherits its mistakes](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md). On our reading, Misra asserts that a new paradigm lies outside the effective space of prompt-conditioned inference and also outside what more training data can add. He does not say which kind of omission this is: missing information, missing operations or an inexpressible mapping. That note also says a stronger learner or a changed composition can enlarge the effective space. The interview does not consider that case.

**Four conditions, for the systems he describes.**

- *Localized content.* Present only in the cricket system's example store and DSL, both written by Misra. The model's manifolds are parametric and he treats them as such. Evidence: his own account, no artifacts shown.
- *Consumption.* Asserted. Retrieved examples change the completion, and he says accuracy was "very high" (no figures). Token Probe is said to show entropy falling with each added example.
- *Criticism.* None described. No process tests or rejects an example, a completion or a candidate theory. He names simulation "to test out that idea and whether to proceed or not" (39:17) as something a future architecture needs.
- *Iteration.* None described. Nothing produced by a run is kept for the next one.

Persistence: in-context adaptation lasts for one prompt. The example store persists across runs but only a human changes it. The source gives no evidence of a retained change that alters later behavior, and none of improvement.

**What it adds or questions.** The source supports nothing in the current account by evidence. It does sharpen one boundary. Misra's closure is not closed under recombination alone: it includes anything reachable by running algorithms the model already holds, and Casado's restatement, which Misra accepts, is that everything short of a new manifold "is just a computational step from what's already known" (45:55). The interview gives no criterion for when a result stops being such a step and becomes a new manifold. Relativity is placed outside by assertion. An enumeration judged by an oracle is also a computation, so without that criterion the closure claim cannot be compared with the composed-system argument on a common footing. This is our reading, not a claim he makes.

## Extractable Value

1. **Misra's own statement of the manifold argument (occasion 1).** The model reduces the world to "these Bayesian manifolds"; while "traversing through these manifolds, it is confident"; when it "veers away from the manifold, then it starts hallucinating" (03:28). New prompts are handled by interpolation: the model will "interpolate with what it has learned and what's there in the new prompt" (20:45). The summary formula is that the output is "the inductive closure of what it has been trained on" (28:22), and the conclusion is "right now these models navigate, they do not create" (33:46). All four passages are Speaker A in first-person explanatory turns. This gives the oracle note a citable statement of the picture its manifold objection entry describes. [quick-win]
2. **The argument is about model generation only (occasion 2).** Nowhere does Misra consider a system in which something other than the model proposes candidates and the model only judges or selects. The passages that come closest all keep the model as generator: several LLMs talking to each other (raised by Casado at 28:47, answered by the matrix-row argument); the Olympiad description, where models "are exploring all sorts of solutions" and some paths have low next-token entropy (30:26); coding agents that need "babysitting" (44:31); multimodal input, treated as more data; and his own retrieval system, where retrieval supplies examples, not candidates. Search, enumeration and external evaluation are not discussed. The oracle note's reply to the manifold objection therefore meets no counter-argument in this source, and the note should say the source is silent on the composed case, not that it denies it. [quick-win]
3. **The relativity example in his words (occasion 3).** "any LLM that was trained on pre1915 physics would never have come up with a theory of relativity. Einstein had to sort of reject the Newtonian physics and come up with this space time continuum. He completely rewrote the rules." (30:26; the same sentences open the episode as a cold-open clip, so a retained quote needs a line range.) He adds that "for that you have to go outside your training set" (31:04) and gives quantum mechanics and Gödel's theorem as parallel cases. It is a backcast test with a temporal cutoff, stated as a prediction and not run. [quick-win]
4. **What he says is needed beyond the manifold (occasion 4).** "creating new dots, I think we need an architectural advance" (30:26), and "we need a new architecture to sit on top of LLMs" (36:46). More data and compute give a "smoother manifold" (35:14); new data will "smoothen out the already existing manifolds" (36:46). He points to learning from few examples as human brains do, approximate simulation to test an idea, JEPA and energy-based models, and reverse-engineering an architecture from ARC failures. He does not name weight updates or gradient descent as the missing piece, so the source cannot be cited for "concept formation needs gradient descent". [quick-win]
5. **The position's own refutation criteria.** Misra says he would be "a little bit convinced" by a large software project built with no babysitting, and convinced if LLMs "really created this new manifold" (47:07). Casado's version is output "outside of that distribution". Neither says how to tell a new manifold from a long computation over known material. For the oracle note's recombination entry this matters: the empirical test it proposes (select a post-training concept among rivals) is more operational than anything the source offers. [just-a-reference]
6. **The closure includes unrolled algorithms.** Misra grants that a model fills in unseen rows by running algorithms it holds, and that Olympiad solutions are found this way. That concession makes "only recombines" too weak a paraphrase of his view and leaves the boundary of the closure undefined (see Learning Claims). [deep-dive]
7. **Entropy-reduction account of chain-of-thought and added context.** Information-rich prompts lower prediction entropy; stepwise decomposition keeps each step in a low-entropy region. It is a candidate mechanism with no test reported here; he reports a reviewer asking for large-scale experiments. [just-a-reference]

## Limitations (our opinion)

The central claim is asserted, not argued. "Bayesian manifold", "inductive closure" and "new manifold" are never defined in the interview, and no step shows that relativity lies outside the closure of pre-1915 physics while an Olympiad proof lies inside the closure of known mathematics. The three examples are chosen because they are famous paradigm changes, which is the conclusion restated. When Casado offers the obvious rival, that humans also work on their own manifold and Einstein "was lucky", Misra answers only that there are "several mini Einstein examples". Without a criterion for a new manifold the claim can absorb any result as "connecting known dots", so it is close to unfalsifiable as stated. The formal papers he mentions may supply definitions; they are not in the capture and this report establishes nothing about them.

The argument's unit is the bare model's output. It does not address a composed system with an external generator and an evaluator, so it should not be read as denying one; see [Search with a good oracle reaches any concept without gradient descent](../theory/generate-and-verify-reaches-any-finite-configuration.md). The plateau claim rests on an iPhone analogy and an impression of model releases as of October 2025.

Fidelity is limited. The capture is complete for the episode, but the transcript is machine-generated by a third party, is not published by a16z, and has recognition errors ("Mistra", "Yard Licken", "unburling the universe"). At 33:46 the transcript reads "this non Bayesian manifold", which contradicts the rest of the interview and is probably a recognition error; that sentence should not be quoted. Speaker labels are diarizer output, and attribution here rests on context alone. Hosts restate Misra's claims at length, most clearly Casado on manifolds at 02:24 and on data requirements at 35:24; wording from those turns is not Misra's. Misra has a stake in the framing as the author of the models discussed, and a16z hosts his tool.

## Recommended Next Action

Revise the interpolation/manifold objection entry in [Search with a good oracle reaches any concept without gradient descent](../theory/generate-and-verify-reaches-any-finite-configuration.md) to cite this ingest as a statement of the picture: replace "holds no source that establishes it" with wording that the KB now holds a source that states it without establishing it, and add that the source addresses only what a model generates and is silent on a composed system. Retain the supporting passages in this ingest's Quotes section first (the 03:28 manifold passage, "inductive closure" at 28:22, and the relativity passage at 30:26 with a line range).
