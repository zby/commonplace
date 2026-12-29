# Outline: The Commonplace research program

[Workshop](./README.md) · [Example tests and alternatives](./examples/README.md) · [Current article](../../articles/research-program.md) · [Brief](../../articles/research-program.brief.md)

**Proposed reading:** one running example, the studio, with a short record of Commonplace’s own practice in §4. Skip the four paragraphs marked **Illustration** or **Evidence** to read the program without examples. The [other candidates](./examples/README.md) remain available for experiments, not additional sections.

## 1. Can agents keep getting better at research without further training?

Introduce Commonplace as a research program and as the wiki and software we use to conduct it. Explain that researchers here include people and AI agents. [Name the actor](./README.md#who-did-what) whenever the distinction matters. Our aim is more useful knowledge, with better reasons to trust it, for the human judgment we spend.

State two independent conjectures. **Autonomous inquiry:** agents using a fixed model could develop and criticize theories about their own research methods and use them to direct further investigations. **Economics:** as starting models improve, revising shared explanations and programs may contribute more to research progress than further training, even when both are available.

The first asks who can direct learning. The second asks where it pays to retain what was learned. People could still direct a laboratory that gains most from explicit methods. An autonomous team might gain more from training.

## 2. How can researchers build on one another’s discoveries?

Explain why retaining a theory could change what the next researcher can accomplish. Discovering a distinction can consume a whole investigation. A successor who inherits the distinction, a checked finding and the conditions under which it holds may use the result as a premise without repeating the search. If the successor has to reconstruct every earlier argument, the benefit disappears.

Research software can carry part of that knowledge. A program can apply an exact consequence of a theory to new evidence. Yet keeping only its verdict can erase which assumptions mattered, making the result harder to challenge. The capacity to extend a result depends partly on what survives alongside it.

[Managing a bounded context](./what-can-fit-in-the-next-context.md) explains how work can continue. It leaves open whether agents can originate useful concepts and recognize when to apply them. Relate that question to [Javed and Sutton on continual learning](../../sources/big-world-hypothesis.ingest.md) and [their case for continuing weight updates](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes).

**Illustration · [The missing stool](./examples/silent-question-shift.md#draft-passage-the-tracked-study).** Mentioning a shortage and letting it decide whether the room is free are different. Turn that distinction into a test: change the number of stools while keeping bookings fixed, then change the booking instead. Show how the [scoring program](../../../scripts/score_scope_cue_study.py) checked which changes affected the recorded answers. Saving only a pass count would lose that distinction. Leave the numerical comparison to the study paper for now.

## 3. Can agents improve their own research methods?

Distinguish accumulating findings from improving the capacity to make findings. An explanation of why a method worked or failed can itself be criticized. If it changes which evidence a later team seeks, how it tests a claim or when it abandons a method, the team has changed how it investigates.

Why think the same agents could do both jobs? A method rests on claims about what its evidence establishes. Agents capable of finding counterexamples to claims about their subject could also look for counterexamples to those methodological claims. The hard step is noticing which assumption deserves scrutiny when the current method reports success. A correct answer to the assigned question can still leave the motivating problem unresolved.

The analogy has a limit. One counterexample can expose an assumption today. Whether the replacement method helps research teams find better answers at an acceptable cost may become clear only in later work. Passing the test that prompted a revision is weak evidence about [what happens next](../../theory/compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md).

**Illustration · [What does the choir need?](./examples/silent-question-shift.md#what-does-the-choir-need)** Grant that everyone understood the request and that the booking check is perfect. Now imagine the director is deciding whether to send the choir to the studio. Would removing a stool change that decision? An agent could propose a general test before settling on an answer key: can two cases have the same right answer but call for different decisions? This is a hypothetical use, not a finding about the study participants.

## 4. Who directs the next investigation?

Commonplace currently combines human direction with agent work. Contrast what agents can do when invited to criticize a method with what people still do: recognize an opportunity, decide it warrants investigation, or choose which change to put into use. Automating a bounded investigation can leave all those decisions with its designers.

**Evidence · [Twenty-one repairs](./examples/reconsidering-the-brief.md#evidence-and-limits).** In Commonplace, model reviewers helped us make 21 local repairs to two drafts before the human operator asked what the first draft needed to establish. Invited to reconsider the original drafts, two fresh sessions of the same model both questioned whether the second draft’s source actually made the claim it disputed. Neither met the pilot’s criterion for identifying a conflict between the drafts. The human operator commissioned the pilot. The agents were given the pair and asked to reconsider it. Would the agents have interrupted the repairs themselves?

Define [closing the loop](./who-decides-what-to-investigate-next.md) by the decisions that would transfer. People can supply purposes, problems and objections. Agents must [choose where to spend effort before decisive evidence exists](../../theory/open-ended-improvement-allocates-search-before-evaluation.md). They would have to originate worthwhile questions, invent and test alternatives, reject bad changes, retain useful ones and reconsider their own criteria as the problems change. Asking a person what they need is compatible with autonomy. Depending on a person to notice every mismatch is not.

Connect this to [*The Bitter Lesson*](../../sources/sutton-the-bitter-lesson-original-essay.ingest.md): could additional computation improve the way the team searches for problems and judges proposed solutions, or would it merely produce more candidates for people to sort through? We have not demonstrated autonomous open-ended inquiry.

## 5. Where would further learning pay?

Give training a genuine success. A model developer might use a team’s discovery to make its explicit advice redundant. The team could retire the advice but keep the test that established when it stopped helping. Both routes can contribute to one improvement.

The economic reason to investigate explicit methods is timing. When a consequential decision recurs at a recognizable step, a team can put new guidance there and test a revision before retraining pays. This advantage matters if new problems keep arising and the model can already apply the guidance well. Finding, checking and maintaining it also costs work.

Training might instead improve judgment across many unfamiliar problems, including recognizing occasions no procedure anticipates. Frequent turnover of particular tests can increase the value of a general ability to criticize them. Keep [cost arguments about exact computation](./which-improvement-travels-further.md) separate from the comparison of research judgment. Neither route’s dominance follows from the possibility of the other.

**Illustration · [The model upgrade](./examples/silent-question-shift.md#what-if-the-next-model-fixes-it).** Return to the studio study. The coordinating agent compared requests with and without an instruction to select relevant checks when turning notes into a rule. No new model was needed. Now suppose a vendor uses the findings to improve training. If the advice no longer helps on fresh tasks, retire it. Keep the test that told us when to stop. The study could precede this training fix; it did not compare the two routes’ costs.

## 6. What would change our minds?

- **Autonomy:** across changing investigations, do agents identify important limitations without being told where to look? If only people repeatedly originate the decisive questions while agents improve within existing limits, that counts against the first bet. Separately ask whether the resulting changes help later work. An autonomous team can waste effort.
- **Economics:** starting with both routes, which loss hurts more: no further training on discoveries, or no revisions to shared methods? Compare conclusions that withstand independent scrutiny and help further work at matched budgets, not the number of items stored. If losing training hurts more as starting models improve, the economic prediction goes the wrong way. Leave the [comparison design](./which-improvement-travels-further.md#what-the-program-adds) in supporting material.

End with the ambition that survives either outcome: **When our present methods have answered every question we thought to ask, who will discover what we missed?**

## Editorial checks

The studio’s three appearances do different work: derive a test, challenge its purpose, then decide what to retain. The revision episode is evidence about who acted, not a second running story. If it distracts, try removing it first. Keep [the editorial comparisons](./examples/README.md) separate from the article. Resolve the brief and [publication checks](./README.md#before-closing) before replacing the article.
