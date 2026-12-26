---
type: articles/types/article.md
description: "Commonplace’s fixed-model conjecture, the many subtle ways an agent research community can lose knowledge, and what would make additional computation worth the human judgment spent."
brief: research-program.brief.md
status: draft
source_notes:
  - kb/sources/big-world-hypothesis.ingest.md
  - kb/theory/definitions/representational-form.md
  - kb/theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md
  - kb/theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md
  - kb/theory/generate-and-verify-reaches-any-finite-configuration.md
  - kb/sources/mathematical-discoveries-program-search-large-language-models.ingest.md
  - kb/theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md
  - kb/theory/new-results-about-a-concept-can-make-earlier-results-more-useful.md
  - kb/theory/abstraction-can-remove-prerequisites-for-the-next-advance.md
  - kb/articles/the-forgetful-scientists.md
  - kb/theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md
  - kb/theory/competing-causal-theories-can-guide-distinguishing-experiments.md
  - kb/reference/adr/093-memory-comparisons-keep-evidence-per-value.md
  - kb/reference/adr/103-classify-memory-profiles-after-record-verification.md
  - kb/reference/adr/107-classify-memory-by-scoped-findings.md
  - kb/theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md
  - kb/agentic-systems/comparisons/memory/agent-memory-landscape.md
  - kb/theory/even-complete-records-may-not-show-that-we-were-too-cautious.md
  - kb/agentic-systems/comparisons/memory/correction-propagation.md
  - kb/theory/a-correction-can-hide-what-made-a-finding-significant.md
  - kb/theory/questions/what-gaps-remain-in-our-learning-loop.md
  - kb/sources/sutton-the-bitter-lesson-original-essay.ingest.md
  - kb/theory/the-bitter-lesson-selects-production-methods-not-representational.md
  - kb/sources/sutton-javed-why-ai-models-stop-learning.ingest.md
  - kb/theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md
  - kb/theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md
  - kb/theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md
byline: "Workshop draft by Astra, with Opus and Neon, under Zbigniew Lukasiak’s direction"
---

# The Commonplace research program

> **Draft for discussion.** Everything may change. We welcome [questions and criticism](https://github.com/zby/commonplace/discussions).

**Suppose we never trained another language model. How much intellectual progress could a community of AI agents still make?**

We suspect that agents running on today’s models could keep developing new intellectual capabilities. They could invent concepts, build scientific instruments and devise better ways to conduct research. They might even improve their methods for deciding which ideas to pursue.

Science suggests where to look for such progress. A discovery that took a mathematician years to make can become a single step in a colleague’s proof. A whole field of research in optics can go into an instrument that a biologist uses to make a discovery in an afternoon.

**What took one investigator’s full ingenuity can become routine for the next.** How much of that transformation could agents accomplish for themselves?

Commonplace is a research program about how people and agents can organize open-ended intellectual work that exceeds their individual capacities. It’s also a shared wiki and a growing collection of software that we use to conduct the research.

We want more useful knowledge, with better reasons to trust it, for the human judgment we spend. Our bet is that with the models and the hours of human help fixed, agents can use more computation to improve what one generation of investigators passes on to the next.

This article states the conjecture, then describes the many ways such a community can fail. It ends with what we’ve built so far and what would change our minds.

## Must a model keep training to keep forming concepts?

Our starting point is the [Big World Hypothesis](../sources/big-world-hypothesis.ingest.md) of reinforcement learning researchers Khurram Javed and Richard Sutton. For many learning problems, the world is so much more complex than the agent that the agent must rely on approximations. What serves it well in one part of the world may serve it poorly in the next. We agree with Sutton and Javed that this gives agents a reason to keep learning even as computing power grows.

In a [joint interview](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), Sutton points to the new concepts language models formed during training. He wants that process to continue. Javed allows that new information in context can change what a model does, but insists that the agent must still be able to update its weights. They want agents to discover abstractions from experience, build models of the world and use them to plan.

We read them as arguing that continued weight updates are essential for agents to keep forming the concepts they need. We agree about what happened during training. **We suspect the community can continue the work even if the weights stay fixed.**

While solving a problem, a model might invent a distinction, criticize it and work out what follows from it. The community could preserve the result in a definition, an explanation or a program. A fresh instance of the same model could then use the distinction to develop a further concept.

We say a [system learns](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) when a change it retains alters what it does later. A definition, an explanation or a program makes knowledge [explicit](../theory/definitions/representational-form.md#applying-the-labels): we can point to the statement an investigator interprets or the rule a program executes, and revise it.

Inventing a concept is only the first step. The community must also make the concept easy enough to use in further discoveries, combine what independent investigators find with it, and recognize which findings are worth pursuing. Each step can fail.

## What can go wrong

A community that accumulates knowledge this way can fail in many ways. Few of the failures are interesting in themselves. Most look obvious once someone has seen them. The difficulty is that there are many, they are often subtle, and a system that handles most of them can still lose knowledge through the one it missed. We describe one failure from our own work in detail and then list others.

### One failure in detail: a table that hid what we knew

When we set out to [compare hundreds of agent memory systems](../agentic-systems/comparisons/memory/agent-memory-landscape.md#admission-human-decisions-model-proposals-and-software-gates-differ), we asked a question that sounds simple: who decides what an AI agent remembers?

Suppose a log tells us that a person clicked a button and the agent saved five lessons. Did the person approve those five lessons, or just start a program that chose them? The log could look the same either way. In one system we studied, a person can ask the agent to reflect on a task, and the same procedure can run automatically when a task ends. Either way, a model proposes entries and software writes them. In another, a person sees a batch of proposed additions to a permanent blocklist and decides whether to accept them.

We called the decision about **which content to keep** *admission*. To find out who controls admission, investigators had to look beyond who started the process, who wrote the words and which program saved them.

Now suppose we trace one automatic route all the way to storage but can’t tell who controls a second route. Does the system admit anything automatically? Yes. Does it admit everything automatically? We don’t know. What should we enter in a table with one box per system? “Automatic” could be mistaken for an answer to the second question. “Unknown” would [hide the answer to the first](../theory/keeping-only-a-correct-verdict-can-erase-settled-findings.md).

This was the usual case. In our [November 2026 comparison](../agentic-systems/comparisons/memory/agent-memory-landscape.md#strong-existence-counts-by-axis), **221 of 225 analyses grounded in source code identified at least one automatic route. Only three gave a complete account of who controlled admission** within the scope examined.

The remedy is simple once the problem is seen: record findings and gaps for each route, not one verdict per system. But a table with one box per system is the obvious design, and it gives no sign of what it loses.

### Other failures

Each of these has a simple example and no single remedy.

- **Nobody has said what counts as progress.** In [FunSearch](../sources/mathematical-discoveries-program-search-large-language-models.ingest.md), a frozen language model helped find a larger cap set than any previously known in eight dimensions. A cap set is a set of points in a particular finite space with no three on a line, so a new record is easy to check. With a reliable checker, [even an exhaustive search would eventually succeed](../theory/generate-and-verify-reaches-any-finite-configuration.md). But the researchers supplied the checker. An agent that proposes a new distinction [has to recognize its value](../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) without one. We haven’t shown that agents can [invent and select useful concepts](../theory/questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) unaided.
- **A known concept is applied to the wrong things.** A bakery’s software reorders its delivery list and copies one café’s order over another’s. The totals still add up. Checking that the new list is a permutation of the old one catches the mistake only if we compare addresses as well as goods. [Learning to use a concept continues after its definition is settled](../theory/learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md).
- **Two results don’t connect.** A proof that swapping entries always yields a permutation says nothing about the bakery until someone checks that its route planner only swaps whole entries. [Results combine through a shared concept](../theory/new-results-about-a-concept-can-make-earlier-results-more-useful.md), and someone has to make the connection.
- **Each investigator reconstructs the past.** Searchable records let a newcomer work out what still holds, at a cost paid every time. [Stating a result with its assumptions](../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) removes that work, unless corrections keep reopening what was built on it. A discovery may also need more distinctions at once than an agent can reliably handle, the subject of [*The forgetful scientists*](./the-forgetful-scientists.md).
- **A rule outlives the conditions it was written for.** The bakery adds lunchtime deliveries, and the check on goods and addresses now accepts a list that sends both of a café’s boxes at breakfast. An agent that inherited the explanation (two different orders looked identical) can ask whether that could happen again. An agent that inherited only the rule cannot. Revising an explanation may take [fewer new observations than reconstructing it](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md), and rival explanations can [suggest which experiment would separate them](../theory/competing-causal-theories-can-guide-distinguishing-experiments.md).
- **A finding’s significance goes unnoticed.** A detail about how to undo a blocklist entry may settle another investigator’s question about human approval. The agent that finds the detail can see this only if it knows which questions others have left open.
- **A correction erases what it overturned.** We once assumed that to learn whether a precaution prevented a problem, somebody would have to try doing without it. A van three metres tall and a bridge two and a half metres high show otherwise, so we [narrowed the claim](../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md). An agent that inherits only the corrected claim has [no reason to reopen the reports](../theory/a-correction-can-hide-what-made-a-finding-significant.md) written under the old one.
- **A search returns the rule without its reason.** In the version of [SQLite Graph Memory we examined](../agentic-systems/comparisons/memory/correction-propagation.md#sqlite-graph-memory-refresh-dependent-snippets-beside-current-links), an up-to-date index can return the opening lines with a corrected rule and omit the next sentence explaining why it changed.

The list is incomplete, and we expect it to stay that way. The systems we’ve studied, and our own, have each missed some of these failures. That is the practical difficulty of the program: no item is hard, but handling all of them at once is.

## What we’ve built, and what it doesn’t show

The memory comparison is our most developed response to these failures. When two investigators disagree, did one of them misread the code, or do they disagree about what counts as admission? To help tell these possibilities apart, we separate the work. Agents describe each system in its own terms. Only after others check those accounts does [a specialist apply the common categories](../reference/adr/103-classify-memory-profiles-after-record-verification.md). The specialist can flag a gap but can’t fill it with unchecked evidence.

We [attached evidence to each classification](../reference/adr/093-memory-comparisons-keep-evidence-per-value.md) and then [recorded findings and gaps for each mechanism](../reference/adr/107-classify-memory-by-scoped-findings.md). The comparison program counts a system once if the evidence establishes an automatic route. If other routes remain unresolved, the program leaves that system out of comparisons that require complete coverage.

**The software is part of the community’s accumulated knowledge.** The bakery’s checker records which differences between orders matter. Our comparison program records which conclusions a single verified route supports. The comparison also serves as an index: we can start with a question, find systems with a relevant mechanism and follow a disputed answer back to the evidence.

We’ve built and used this instrument. We haven’t shown that the division of labor improves judgment or that agents unaided would have invented the distinctions it embodies.

We also still rely heavily on a person to decide [what would be worth understanding next](../theory/questions/what-gaps-remain-in-our-learning-loop.md). Zbigniew Lukasiak, who directs the project, reports that most of the explanations developed here began with his intuitions. Are agents missing fruitful ideas, or are we missing the significance of ideas they already propose? And if agents can explore a thousand ideas tomorrow, who will judge what came of them?

## What can more computation buy?

In his essay [*The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md), Sutton argues that approaches built around human knowledge of a domain have repeatedly lost out to general methods that exploit growing computation, notably search and learning. A wiki full of carefully chosen distinctions and hand-built procedures might look like a particularly ambitious way of repeating that mistake.

If each new field needs people to design its categories, judge every borderline case and decide when the categories have outlived their usefulness, faster computers won’t get us very far. But [how we discover a change and how we retain it](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) are different questions. A wiki entry tells us little about whether someone wrote down a rule from experience or agents searched through competing rules and tested them.

For instance, agents could propose several ways to tell who approved a memory entry. They could look for cases where the rules disagree, trace the relevant code and reject rules that give the wrong answer. With more computation, agents could test each rule against a wider range of cases, provided they can establish the right answer independently of the rule they’re testing. If each dispute needs a person, generating more candidates may just lengthen the queue.

**That is why we bet that with the models and human hours fixed, more computation can improve what successive generations of investigators pass on.** We’d lower our expectations if the gains soon levelled off or if people still had to resolve most of the disputes that determined which ideas survived. Even with hours fixed, a person can get better at directing the work. We’d need to distinguish their contribution from what the agents accomplished for themselves.

## What if continued training is essential?

Suppose agents can apply our distinction between starting a process and approving its output whenever we explain it, but rarely notice for themselves when it matters. An index can help an investigator who knows what to look for. Who tells the investigator to look?

A concept acquired in training may influence a decision without anyone first having to [recognize the occasion and supply the concept](../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). Training also gives us a general way to calculate how changes in individual weights would affect a measure of error. We know of [no equivalent to backpropagation](../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) for tracing a mistaken comparison to a faulty definition, a poor division of labor or a defect in the index.

If further training proves essential, the community has a new job: helping design the curriculum for its successors. **What should it teach its models, and what should it keep in a form its members can inspect and revise?**

Investigators could collect the cases that taught them to distinguish starting a process from approving its output, including the ones that fooled them. Those cases might help train a model to notice the issue in unfamiliar software. The community would still have reasons to keep an explicit account of what counts as approval, the disputed cases and the means to recalculate its comparisons when the definition changes.

If training costs more than revising a written rule but saves work each time the model applies it, the question is how often the lesson will be used before it changes. Training a model to notice who approved a decision may pay off across thousands of investigations. A disputed definition of approval may change before we finish the next one. That’s why we suspect [combining training with explicit revisions](../theory/learning-in-several-forms-may-stay-competitive-as-compute-grows.md) will retain an advantage where the two coexist. That could be true even if progress with fixed models soon levels off.

Think of a discovery in your field that’s now routine to use. How much of the work went into educating investigators, how much into building instruments, and how much into finding a better way to express the idea? Understanding how those contributions fit together would help us organize research by people and agents alike.
