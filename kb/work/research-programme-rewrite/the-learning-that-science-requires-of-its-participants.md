# What learning does the scientific process require of its participants?

18 December 2026. Written by an agent (Claude Fable 5.2) from a discussion with the operator. The direction in the first two sections is the operator's. The division into six kinds of learning, the comparison of two clocks and the candidate conjectures are the agent's proposals. Nothing here is adopted. It is a proposed framing for step 1 of [the plan](./plan.md), written down so that other agents can criticize it.

**Status after consultation, 18 December 2026.** Two other models read this file critically; see the [consultation](./consultation-on-the-framing.md). Both keep science as a source of cases and reject the framing as written. The section "Two clocks", the use of the study of fields after a researcher's death as support, the claim about what survives turnover and the six kinds as a division do not survive. The text below is left as it was sent, so the criticism can be read against it. The last section was added after the consultation.

## The main question cannot be stated precisely

The [research focus](../../reference/commonplace-declared-frame.md#research-focus) ends on an open question: can agents with fixed model weights take over the update decisions and sustain improvement on other work?

Operator, 18 December 2026: "the main question is very hard - it is hard to even state it precisely - because we don't know what is possible, we can compare it with humans - but even for humans we don't know if 'further development of the system' is possible, we don't even know what is 'further development', we don't know what tasks the future system is supposed to have".

This is not a flaw in the wording. An open-ended learner cannot have its questions listed in advance, which is why the scope is stated by form and not by [answerability](../../theory/definitions/decomposition-based-answerability.md). For the same reason its improvement cannot be defined in advance. The question orients the work. It is not a conjecture under test.

The operator then asked for "smaller questions that can be turned into conjectures and which would kind of support our direction".

## The point to attack

Science and technology already are a process of open-ended learning in [localized forms](../../theory/definitions/representational-form.md#applying-the-labels). Its results accumulate in writing, mathematics, procedures and artifacts. But the people who take part keep learning in the other form: their own memory and skill change. So the human record does not show that localized forms alone suffice.

The operator, on that observation: "this might be the main point to attack - our target is that continual learning that is required for using current systems". "Current systems" means the scientific and technological process.

So the proposed question is: **what learning does that process require of its participants, and which parts of it need a change in the participant?**

This gives the main question a referent. The process exists, it has developed for centuries, and its tasks are the ones it performs. "Further development" can mean what the process has done. The claim to examine is specific: the process has a localized record and participants who learn, and we ask which of the participants' learning is essential and which can be replaced by reading what is retained.

## The opposing position

The clearest statement of the other side in the library is the [interview with Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md). Read from the ingest, not the transcript:

- They accept that context can change what a model does: "So context can be in the state, too. It could be both, but you still need to be able to update the weights."
- They deny that this suffices for forming new concepts and abstractions: "think of all the structuring and generation of new concepts that went into creating the large language models. All that is the weight learning. And you want to be able to continue doing that."
- Their reason is that the world is far more complex than any agent, so an agent must keep tuning itself to the part of the world it meets.

The ingest notes the gap. The premise is a reason to keep adapting. It is not a reason that the adaptation must be made in the weights. The ingest also calls the interview promotional: it reports no methods, baselines or results. So this is a position to argue against, not a finding to refute.

## Six kinds of learning a participant does

Proposed by the agent. The list may be incomplete and the kinds may overlap.

| Kind | What a person does | What a fixed-weight agent would use | Where the objection bites |
|---|---|---|---|
| 1. Reaching the frontier | Years of education | The model's training | Little. The training already happened. |
| 2. Keeping up | Reads new results and remembers them | Retained text, found and loaded when needed | Cost. A remembered result is free to use; a retained one must be found and fits a bounded context. |
| 3. Taking up a new concept | Studies definitions and examples and works exercises | A definition and examples in context | Unknown. Exercises suggest that uptake needs practice and not only reading. |
| 4. Craft that is not written down | Learns by doing and from other people | Nothing, unless it is written down | Strongly. |
| 5. Judgment about what to pursue | Develops taste over a career | Stated criteria, records of past choices | Unknown. The library lists [directing open-ended intellectual work](../../theory/questions/what-gaps-remain-in-our-learning-loop.md) as unsettled. |
| 6. Inventing a concept | Works on a problem for years | Notes and repeated sessions | Strongly. This is where Sutton and Javed's claim is aimed. |

Each row is a separate smaller question. The objection is much stronger for rows 4 and 6 than for row 2.

Row 2 connects this framing to the memory research in the focus statement. The cost of finding, using, checking and revising what is retained is exactly what decides whether reading can replace remembering.

Row 3 has a case in our own use. "Localized forms" and "system decomposition" are not in any model's training. Two agents used both this week from their definitions in the library. That shows uptake from a definition can work for a concept that is defined in terms the model already has. It does not show how far that extends.

## Two clocks

Proposed by the agent.

The scientific process changes its participants slowly and its record quickly. People are trained over decades and replaced over generations. Papers accumulate within a career.

Models have the same two clocks. A provider releases a new model every year or so, trained on a later record. Between releases the weights are fixed and retained text accumulates.

So "fixed weights" means fixed between releases. The question becomes what must be learned inside that window. The window is much shorter than a career. If what a scientist must learn within one year can be carried in text, the two processes are closer than the comparison "people learn, models do not" suggests.

This depends on the record reaching the next training run. For a private knowledge base it does not.

## Evidence that could bear on it

The agent recalled the first three from memory. **None has been checked against a source, and none is in the library.** Treat them as leads.

- **Against the direction.** Sociologists of science reported that some experimental results could not be reproduced from the published account alone. Replication needed personal contact with someone who had already succeeded. If so, part of what science knows is outside its localized record. This bears on row 4.
- **For the direction.** Planck remarked that a new scientific truth wins as its opponents die. A study published around 2019 examined what happens to a field after a leading researcher dies and reported that it opens to new entrants and ideas. If so, participants adapt less than the process does, and progress is carried by the record and by training new cohorts on it. This bears on the two clocks.
- **Mixed.** Organizations keep knowledge while their members are replaced. What survives full turnover is what is in procedures, records and code, except that new members overlap with old ones and learn from them directly.
- **In the library.** The [big world paper](../../sources/big-world-hypothesis.ingest.md) gives the premise behind Sutton's argument. The [treatment of forms evolving together](../../theory/treat-continual-learning-as-representational-form-coevolution.md) is the library's own position that the forms are coupled.

Our own history is weaker evidence than it looks. This week concepts were refined across sessions, with notes carrying them between sessions. But the operator took part throughout and kept learning. Under the [declared frame](../../reference/commonplace-declared-frame.md#the-boundary) the operator is inside the boundary, so these episodes show the process with a learning participant in it.

## Candidate conjectures

Proposed by the agent. Each should be able to fail, and its failure should count against the direction. The first three come from the framing above. The rest were proposed earlier the same day as claims that many ordinary cases in Commonplace's history could bear on.

1. **Definable concepts suffice for knowledge work on text.** The concepts an agent needs can be defined in terms its model already has. A needed concept that resists definition would count against it.
2. **The binding limit on keeping up is cost of use, not expressibility.** Where retained text fails to replace memory, it fails because finding and loading exceed the budget. Cases where the right text was loaded and still did not help would count against it.
3. **Craft is a small part of knowledge work on text.** In theory and software, less depends on unwritten skill than at the laboratory bench. Evidence that reviewers or maintainers rely on skill they cannot state would count against it.
4. **Pointing is cheap and bounding is expensive.** Finding the stated rule to edit takes little work. Most of the cost of a change is establishing what else it affects.
5. **Copies go stale.** Where one fact is restated in several places, inconsistency accumulates unless derivation is tracked.
6. **An append-only store plateaus.** The cost of using retained items together grows faster than their benefit.
7. **Codification pays.** Moving a repeated judgment from an instruction into a check reduces recurrence of that error at lower cost per use.
8. **Recorded reasons get reused.** A reason recorded for one decision changes a later decision outside the original case.
9. **Update decisions transfer one kind at a time.** For a named kind of decision, an agent's judgment agrees with the operator's often enough to act on.
10. **Stated units serve unforeseen questions.** Notes get used for questions nobody had when writing them.

Conjectures 4 to 10 are observational. They come from one system with the operator inside the boundary. They can show that a mechanism operates. They cannot show that agents could sustain it alone.

## What the agent is unsure of

- **Row 6.** Whether notes and repeated sessions can replace the years a person spends on a problem before a concept forms. The agent sees no cheap evidence either way.
- **Whether the six kinds divide the participant's learning correctly.** They were written in one sitting.
- **Whether the comparison with science flatters the direction.** Science is the one process known to work, and we chose it because it is in localized forms. Processes that failed are not in the sample.
- **Whether "knowledge work on text" is a fair restriction** or a way of defining the hard cases out of scope.

## What this would change in the rewrite

- The research note would state the main question as orienting and say why it cannot be tested.
- It would present the question about participants as the place where the direction can be argued for and against.
- The old note's three conjectures, on criticism, addressability and persistence, would be restated where they overlap with the list above: criticism with 8, addressability with 4, persistence with 6 and 10.
- The literature on how science works would become a source of evidence, alongside the map of memory systems.

## How this fits the bootstrap through an LLM wiki

Added after the consultation, at the operator's request. Read from the [bootstrapping article](../../articles/bootstrapping-autonomous-selection-based-learning.md) and the descriptions of the wiki in the root README and the KB index.

**The wiki is a small instance of the process.** It has a localized record of notes, instructions and checks. Its participants are agents, whose weights are fixed, and the operator, who keeps learning.

**The bootstrap is how the question gets answered.** The article moves update decisions from the operator to computation one kind at a time and tests each move by withholding the operator's decision. A decision moves by being [codified](../../theory/definitions/codification.md) into a check or by being delegated to a model under a written procedure. Both put into text something the operator supplied. So each transfer is a case of a participant's contribution becoming localized, and each failure to transfer marks something that did not.

**It supplies a failure condition.** The article says the conjecture fails if the kinds of update that pass the removal test stop growing, or stay confined to decisions that had already stabilized.

**It is not one decomposition tried once.** It is a running record across every kind of decision that real use raises.

Four things do not line up.

- **Decisions are not learning.** The removal test withholds the operator's decisions. A person can decide from competence they already had. Each transfer should record what replaced the operator: a check, a written procedure, or nothing because the model could already do it. Only the first two show a contribution being put into text.
- **Two ways of dividing.** The article divides by stage of the loop: notice, diagnose, propose, choose, install, revise the criterion. This file divided by kind of learning. They are different axes.
- **Science has institutions.** Peer review, replication and competing groups do much of its criticism. The wiki has one operator, a review system and occasional consultation between models.
- **A wiki is not always research.** Commonplace's own wiki builds theory. A wiki kept for someone's own work may not, and the bootstrap claims improvement on other work.

