---
description: "People and search procedures can select the same prompt. Agent memory and program search show why the form of a retained change does not tell us who or what discovered it."
type: types/note.md
traits: [title-as-claim, synthesis, has-external-sources]
tags: [learning-theory, self-improving-systems, continual-learning, artifact-analysis, improvement-loop]
---

# The bitter lesson selects production methods, not representational forms

Suppose a reviewer misses a flaw in an argument. A person adds a question to the review checklist. Now suppose an agent proposes several questions, tries each on arguments with known flaws, and keeps the one that catches the most errors without increasing false alarms. In both cases the next reviewer reads a question. What changed is how the question was chosen.

[Richard Sutton’s 2019 essay *The Bitter Lesson*](../sources/sutton-the-bitter-lesson-original-essay.ingest.md) contrasts two ways of improving a system: building in human knowledge of the domain and exploiting more computation through search and learning. Sutton argues that the second has the long-run advantage. He says the approaches tend to compete in practice, not that they are incompatible. In the checklist example, people can supply the test cases while search selects the question.

## How a change is produced and how it is used

**Production method** asks how the system acquired the change. **[Representational form](./definitions/representational-form.md)** asks which distinctions the result expresses directly and how a particular consumer uses them. A reviewer interprets an instruction, a program executes a rule, and a neural network combines weights. Neither the wording of the question nor the way the reviewer uses it reveals which production method selected it.

| Form of the result | Supplied by a person | Produced by search or learning |
|---|---|---|
| Distributed-parametric | Weights set by hand and used in combination | Weights fitted by gradient descent |
| Localized (natural-language or formal-symbolic) | A hand-written prompt or sorting routine | A prompt selected by testing variants or a sorting routine discovered by search |

The table classifies individual changes, not whole systems. A person can write the first prompt and a search procedure can choose its replacement. The prompt stays in the same row. Whether the procedure keeps finding better prompts as it gets more computation is a further question.

## Learning through agent memory

At Commonplace we call a retained change that alters later behavior *learning*. We take [the deployed system, including its memory, as the learner](./the-deployed-system-not-the-model-is-the-unit-of-learning.md). If an agent records a lesson from a failed review and uses it to change how it reviews the next argument, [the system has learned even if the model’s weights stay fixed](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md). An unread log entry shows only that the system can store text. Whether the change helps, and whether more computation makes the method more effective, are separate questions.

Our [comparison of agent memory systems](../agentic-systems/comparisons/memory/agent-memory-landscape.md#trace-learning-one-classification-different-durable-changes) found strong evidence of automatic updates based on past activity in 160 of the 225 systems whose code we examined. One system turns mistakes and fixes into written advice for later sessions. Another updates a count that can affect which memories it retrieves. The 160 also include systems that update weights. We counted mechanisms in the code, not observed changes in behavior or improvements in performance.

The distinction also applies to executable code. [FunSearch](../sources/mathematical-discoveries-program-search-large-language-models.ingest.md) used a frozen language model and an evaluator to search for a function that prioritizes which points to add to a set. [AlphaDev](../sources/alphadev-faster-sorting-2026-09-08.ingest.md) updated a neural network to guide its search for sorting routines. The researchers translated the resulting assembly algorithms into C++, and the routines became part of the libc++ standard library. The two searches differed in whether they updated weights. Both produced programs.

## Why learning is easy to equate with weight updates

One reason is that neural networks come with a general way to assign credit. Backpropagation uses the chain rule to calculate how sensitive a loss is to each weight. Gradient descent uses those derivatives to adjust the weights. The same calculation works across many tasks once the network and loss are differentiable.

A failed review gives no comparable calculation for a collection of instructions. Was the question wrong, did another instruction override it, or did the agent never retrieve it? The answer changes what to revise. If the agent never sees the checklist, even a perfect question won’t help. This [credit assignment problem across prompts, code, and weights](./treat-continual-learning-as-representational-form-coevolution.md) helps explain why a successful search over one kind of artifact does not establish that the same method will scale to a whole knowledge base.

## Why the form axis does not collapse into weights

Even if a model comes to ask the checklist question unaided, that tells us what it can now do, not how the question was discovered. Nor does a continuing need for an approved review policy guarantee that the checklist will survive. [Reproducing a policy does not confer authority](./parametric-reproduction-cannot-replace-an-authoritative-record.md), but an organization could designate a particular model version and query procedure as authoritative if they provide the required guarantees. The function can persist while its form changes.

## The conjecture and the stake

In a [later interview](../sources/sutton-javed-why-ai-models-stop-learning.ingest.md#quotes), Khurram Javed says that context can be part of an agent’s state but that the agent still needs to update its weights. Richard Sutton points to the new concepts formed during language-model training and argues that this process needs to continue. He describes continual deep learning as central to their research program.

Sutton gives an example of generating and testing candidates within a neural network. In his account of continual backpropagation, the algorithm introduces new units with randomly initialized weights. Backpropagation serves as the test. The candidates here are neural features, not written explanations.

We agree that agents need to keep forming new concepts. The open question is what that requires. We conjecture that today’s language models, aided by software, can generate useful new concepts and assess their value without further weight updates. Software could assemble examples and counterexamples into prompts to [guide the search for candidate concepts](./questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md) and help models [judge which concepts will help on new tasks](./questions/can-an-llm-recognize-a-useful-new-concept.md). Remembering a correction does not establish either capability.

## Scope

The Bitter Lesson gives us a reason to ask whether more computation can improve what an agent learns from experience. It does not tell us that the result must be stored in weights.

Whether [combining weight updates with revisions to instructions or code retains an advantage as computation grows](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md) is a separate economic question. It depends in part on how often a lesson is used before it needs revision.

---

Relevant Notes:

- [Sutton, The Bitter Lesson (original essay)](../sources/sutton-the-bitter-lesson-original-essay.ingest.md) — abstracted-from: Sutton contrasts human domain knowledge with scalable computation. Separating the production method from the form of its result is this note’s interpretation.
- [Scaling absorbs scaffolding at fixed task difficulty, not at the deployment frontier](./scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) — extends: asks when harder assignments could renew the need for external checks as models improve
- [The bitter lesson selects against unearned reach, not against structure](./bitter-lesson-selects-against-unearned-reach-not-against-structure.md) — extends: proposes an explanation for why some hand-built methods lose to search even though others remain useful
