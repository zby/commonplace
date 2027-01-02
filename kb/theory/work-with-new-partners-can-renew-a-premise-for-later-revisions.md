---
description: "How fixed permissions let a decision about pairing two routines rule out a source of error on every solo run, and why the inference can fail if a routine may borrow idle resources."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, continual-learning, self-improving-systems, improvement-loop, artifact-analysis, evaluation]
---

# Work with new partners can renew a premise for later revisions

A learner can use a rule to [reject a whole family of repairs without trying them](./an-executable-rule-can-exclude-a-repair-before-a-trial.md) and then improve the program by making the rule false. The saving came from understanding the **old** program. Why should the learner favour a replacement anyone can reason about?

Suppose a system must make a decision before the inputs arrive: which routines may run together? It refuses pairs whose permissions conflict. A new partner can make it worth giving up a permission that never caused trouble before.

If the machine enforces the same permissions on every input, with or without a partner, **making room for a video recorder on one frame can rule out a source of error on every frame a filter processes alone**.

## Why give memory back?

Imagine a live video service with time to run each frame’s jobs side by side but not in succession. A frame counts as a success only if the service runs every requested job on that frame and gets every result right and on time. After a miss, the service tries changing the image filter’s code and memory reservation. It [keeps a change](./generate-and-test-learning-requires-search-evaluation-and-retention.md) if replaying the work recovers missed frames without losing earlier successes.

The machine supplies two banks of temporary memory, A and B. Each installed version of a routine has one ticket reserving the banks it may use on every run. Before each frame arrives, a dispatcher looks only at the tickets and admits a pair exactly when their reservations don’t overlap. The machine blocks every attempt to read or write an unreserved bank. A job cannot acquire another bank at startup or later, even when it runs alone.

When the filter runs alone, its ticket governs every bank read that can affect the picture, including reads made on its behalf.

At first the filter reserves only A, where it keeps rows of pixels. When the filter runs alone, no change confined to the values returned by permitted reads from B can affect the picture. On larger frames the filter falls behind because it keeps recomputing the same sums. The service tries saving them in B. With the old ticket the first write to B fails. With both banks reserved the filter delivers the same picture on time. The service installs that version and loses its reason to disregard B.

Now the service adds a recorder that needs just A. The dispatcher can’t admit both jobs. Simply giving A back stops the filter from storing its rows.

The service tries filtering in strips small enough to fit both pixels and sums in B. Alone, this filter produces the right pictures on time whether it reserves both banks or just B. Only the second choice gets the recording done too. The service keeps the strip filter with a ticket for B alone.

**Changing the code made it possible to give A back. Adding the recorder made it worth doing.** Any number of new jobs needing B would have left the two choices tied: both reservations bar those jobs.

## Could cheaper memory spoil a picture?

**If a proposed change could affect the result, which partner would the system have to turn away?** The investigator must first show that every way the change could matter requires a successful read or write that conflicts with that partner’s reservation. If the dispatcher admits the pair under the same permissions that govern the solo run, the change cannot affect the solo result.

Suppose a cheaper replacement for A changes only the values returned by permitted reads from A. It rounds odd numbers down to even ones. Could that change a single output pixel on any frame the current filter processes alone?

Even an investigator who can’t decipher the filter’s ticket can ask the dispatcher: would it admit the **actual, unchanged ticket for the solo run** alongside one known to reserve just A? The dispatcher says yes.

The filter’s ticket must exclude A. If the filter had access to A when alone, that same reservation would have barred the pair. A refusal, by contrast, would establish a reservation, not that the filter ever uses it.

Hold the input, starting state and all other choices fixed. For rounding to change a pixel, a permitted read from A would first have to supply a different value. The filter’s ticket rules out every such read that could affect the picture. Even a branch that tries to read A gets the same denial on both machines. Changing the error code on denial would be a different matter: the branch could react to that code without ever reading A.

The strip filter gives us a new premise about A in place of the lost one about B. It leaves the question about rounding in B open. Now suppose the service replaces the filter again, with code too complicated to follow. As long as replay requires the replacement to run alongside the recorder on even one frame, and the recorder still reserves A, each replacement must qualify for that pairing. **Each version’s own admission renews the premise that it cannot read A.** Drop the recording requirement and the next version can take A back.

Replay need never reward readability. Nor does getting one frame right show that the filter gets unseen frames right. What extends to all of them is the restriction the machine enforces.

## Scope

A rival keeps the admission rule but lets permissions depend on the partner. Its filter reserves B. After the dispatcher admits the jobs, the machine also grants the filter A at startup if no partner reserves it. Alone, the filter stores each finished row in A before copying it to the output. With the recorder it reuses space in B instead. The rival respects exclusive access, makes the same admission decisions and delivers the same pictures on time. Yet rounding in A would spoil odd pixel values when the rival runs alone.

In one service the hypothetical partner **reveals** an existing restriction. In the other it **imposes** the restriction. Even a complete record of which pairs ran and what pictures they produced before the change would leave those explanations tied. If the learner could choose either machine, those successes would give it no reason to prefer fixed permissions.

Even in the first service, the cost of asking the dispatcher is only part of the [cost of deriving the answer](./definitions/decomposition-based-answerability.md). The investigator must establish that admission rules out overlapping reservations, that the ticket belongs to this version and that the machine enforces the same limits on every access, with or without a partner. If each revision can introduce a route around the check, establishing that last premise may require tracing the very program the investigator hoped to skip.

---

Relevant Notes:

- [Recurring interference can favour changing how parts combine](./recurring-interference-can-favour-changing-how-parts-combine.md) — contrasts: a learner can remove a recurring obligation by changing how routines combine. Here the combination rule stays fixed and the learner changes which partners fit.
- [Rules can support questions we have not yet thought to ask](./rules-can-support-questions-we-have-not-yet-thought-to-ask.md) — extends: how to compare designs by the families of later questions their rules can help settle.
