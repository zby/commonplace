# Outline: The Commonplace research program

[Workshop and open decisions](./README.md) · [Current article](../../articles/research-program.md) · [Brief](../../articles/research-program.brief.md)

**Proposed change:** lead with who directs research. Keep the economic bet separate. Follow one example from the real memory study (§2) into a thought experiment (§§3–4), then return to the historical record (§5). Blockquotes are possible article prose.

## 1. Could we leave the research in their hands?

> Suppose we never trained another language model. Could AI agents keep getting better at doing research?
>
> We could keep bringing them problems and objections. Suppose we left it to them to decide what to investigate next and how to improve their methods. A year later, what would we find? What would they be investigating? Could they show us what we missed in posing the original problem and teach us a better way to investigate it?
>
> We suspect they could. We also suspect that once models are good enough, improving shared explanations and programs may contribute more to research progress than further training, even when agents can do both.

Give a reason for the second bet up front. A shared procedure can put new advice at a recurring decision. It pays if revising it and interrupting investigators cost less than the mistakes it prevents. How often that happens, and whether training would do better, remain open.

Introduce Commonplace as both the research project and the wiki and software we use. Keep the practical aim even if both bets fail: more useful knowledge, with better reasons to trust it, for the human judgment spent.

## 2. What can one investigator leave another?

Keep the two clicks from the [memory study](../../agentic-systems/comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ). Starting reflection need not mean choosing which lessons it saves. The distinction gives the next investigator a question to ask about file imports.

Give [the context argument](./what-can-fit-in-the-next-context.md) one paragraph:

> Suppose keeping the whole investigation in context leaves too little room to examine file imports. A successor can take a checked finding instead: the person started reflection, but the software saved the lessons without further approval. That distinction suggests a question about imports. Who chose the contents of the file? The same agent could write this down and start a fresh session. The hard question is how it would know which distinction was worth passing on.

Keep the two lists. Recording findings separately let us establish that a system supports both human and automatic admission even when we could not classify every route. The software that combines those findings is part of what we know. The lists cannot tell us whether software can undo a decision someone approved about *the same rule*.

## 3. What did we decide for the agents?

Imagine a million rule histories. Following revisions finds 200 wording changes without fresh approval. Two pairs expose the difference between changed wording and changed permission. [Why the restriction matters](./who-decides-what-to-investigate-next.md#why-the-200-pairs-matter).

We write into the study plan that only those pairs go to review. The other histories remain available. Now let agents invent tests for overrides, find counterexamples among the pairs and retain better tests for later studies. They can do all that without asking us anything.

**We chose the 200 pairs.** Every test could improve while the team missed every override that left the approved words intact.

## 4. Who would reopen the other 999,800 cases?

Keep the higher-priority email rule. The approved words remain, but sending a routine reply no longer requires permission. Return to the original concern about human control. Compare what the same action requires under two versions of the whole rulebook.

End the thought experiment with the explanation of the research mistake: *We looked for a change in one record. What we cared about was a change in its effect. Other records help determine that effect.* A corrected count answers today’s question. What could the explanation do for the next investigation?

## 5. Who changes the way we investigate?

Leave §4’s question open. Return to the findings in §2 for a different, human-directed instance of reuse: [the publication decision in Commonplace](./who-decides-what-to-investigate-next.md#what-carried-over-in-commonplace). Should one unresolved issue prevent publication of an otherwise useful analysis? A warning in the overview would disappear when someone extracted a value for comparison. Our earlier design let uncertainty travel with the value. The operator chose the policy that required it. ADR 109 recorded no model run under the policy at the time. This shows a design dependency, not autonomous transfer or a measured outcome.

This is where to name the ambition. Agents could develop and criticize theories about how they investigate, just as they do about their subject. Those theories could change which questions they pursue, what evidence they seek and how they judge later methods. Could they take over those decisions as new problems arise, including when nothing has visibly failed? Link [what still depends on us](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).

## 6. Would further training matter more?

Return to the 200 pairs. Give [the economic argument](./which-improvement-travels-further.md) a concrete occasion:

> We don’t have to recognize the next override to know when to ask a useful question. When the team records which cases go to review, ask: *Why would every event we care about have left the trace we searched for?* An edit to the wording must change the wording. A loss of control need not.
>
> We could put that question into the procedure for narrowing a search. Tomorrow another team could show us where asking it wastes time, narrow the instruction and try the revision on the next study.

Limit the cost comparison to exact history tracing. Frequent revision may shorten the life of a particular test while increasing demand for good criticism. Training might improve answers even when the prompt fires, and catch silent narrowing before anyone records an exclusion.

Keep the article’s comparison of which loss would hurt more. Distinguish the claim that both methods help from the bet that one contributes more. People might still direct a laboratory that benefits mainly from explicit methods. An autonomous team might gain more from training.

## 7. Where do we stop telling the story?

> Give an agent both versions of the whole rulebook, the histories, the program and our reason for building it. Stop the story at the 200 pairs. Would an agent think to ask what we might have missed in the other 999,800?
>
> Now suppose it did. **Which investigation would it change next, without waiting for us to point out the resemblance?**

The first question suggests a possible test, not a commitment. The second names what even a successful run would leave open.

## Passage checklist

- Opening: propose changing the brief’s Intent to lead with who directs inquiry. Keep both bets and the human-judgment objective. Leave the brief unchanged until approval.
- Concept and counting sections → §2: retain the Big World and Sutton–Javed framing, the difference between inventing and using a concept, joint human–agent authorship and software as accumulated knowledge.
- Histories and the next discovery → §§3–5: retain the subtle loss despite correct computation, the reason for the search, and the Bitter Lesson question about scaling criticism. Check the [four callers of the old anchor](./README.md#before-closing).
- Training and losses → §§6–7: restrict program economics to exact steps. Compare progress, not counts of retained discoveries. Leave protocols, calculations and indefinite progress claims out.
