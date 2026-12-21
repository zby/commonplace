---
description: "Sorts harness functions by why they sit outside the model (capability gap, world interface, independence and authority, deployment knowledge) to predict which a model upgrade can remove, and splits a generic mechanism from evolving content"
type: types/note.md
traits: [title-as-claim, synthesis, has-external-sources]
tags: [learning-theory]
---

# Why a harness function is external predicts its fate across upgrades

A harness is everything in a deployed agent system outside the model weights: the loop, tools, prompts, rules, checks, stores and permissions. Asking whether stronger models will make the harness unnecessary treats it as one thing. It is several functions, and each sits outside the model for a different reason. The claim of this note is that **the reason a function sits outside the model predicts what a model upgrade does to it**. A capability gain can remove the reason for only one of four classes.

The argument does not rest on any claim that language models have fundamental capability limits. It assumes the opposite case for the sake of argument: models keep improving. It asks which reasons for externality survive that improvement.

## Four reasons a function sits outside the model

**1. Capability compensation.** Decomposition rules, checklists, step-by-step prompts and retry loops sit outside the model only because the current model cannot yet do the work reliably without them. The reason is a capability gap, so a capability gain can remove it. At fixed task difficulty, upgrades absorb these functions, as [scaling absorbs scaffolding at fixed task difficulty, not at the deployment frontier](./scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) argues. They recur only when a deployment assigns harder work.

**2. World interface.** Acting, executing code, persisting state across sessions and reading external state sit outside the model by construction. A model maps a context to an output; anything that changes the world, or carries state from one call to the next, is done by a runtime around it ([code complements the weight–prompt pair with independently executed symbolic operations](./code-complements-weight-prompt-with-symbolic-operations.md)). No upgrade removes this reason. What upgrades can change is its size and specificity: a stronger model needs fewer special-purpose tools and can work through a small generic interface such as a loop, a shell and a filesystem.

**3. Independence and authority.** Decorrelated checks, authoritative records and permission boundaries are valuable because they are not the model. [Error correction works with above-chance oracles and decorrelated checks](./error-correction-works-above-chance-oracles-with-decorrelated-checks.md): a check that shares the generator's failure modes adds little, so its value depends on independence from the generator. [Parametric reproduction alone cannot replace an authoritative record](./parametric-reproduction-cannot-replace-an-authoritative-record.md): a model that reproduces a record's text does not acquire its identity, integrity, contestability or currency. A capability gain does not remove either reason. It may raise the value of independent checks, because when errors become rarer they also become harder to spot, and a stronger model is usually given more autonomy.

**4. Deployment-specific knowledge.** A project's decisions, conventions, failure history and local tools exist only in that deployment's environment. General pretraining cannot supply them, and they change on the deployment's schedule, not the lab's. They can move into weights only by training on that deployment. That relocates the function rather than removing it: the per-deployment weights become a deployment artifact that must be retrained as the environment changes, and they still lack the authority properties of class 3.

The classification applies to functions, not to artifacts. One checklist can combine capability compensation (a reminder a stronger model no longer needs) with an independence check (a second pass that the generator does not perform). An upgrade can absorb the first function while leaving the second, which is why [model upgrades obsolete notes by function rather than uniformly](./model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md). The same split applies to harness code.

### Modality and what would refute it

The prediction is universal over these reasons: a capability gain removes the reason only for class 1. Class 1 functions are absorbed at fixed difficulty when the gap closes. Class 2 persists and may shrink to a generic interface. Class 3 persists and may gain value. Class 4 persists outside general weights and can be relocated, but not removed, by per-deployment training. A refuting case would be a function correctly classified as 2, 3 or 4 that an upgrade made unnecessary without relocating it. A refutation names its target: either the prediction or the classification of that function. Reclassifying a function after the fact to save the prediction is not allowed; the reason must be stated before the upgrade.

## What this says about "keep a simple harness and wait"

The stance that a team should keep its harness minimal and wait for better models is right about class 1. Building heavy, hard-to-reverse scaffolding for a capability gap that the next release may close is a poor investment. The stance is wrong about classes 2–4, because their reasons do not depend on model capability.

Waiting is also not a more faithful application of the Bitter Lesson. The lesson contrasts human-designed task-specific competence with general methods that scale through search and learning. Model architectures, training setups and data are human-designed general machinery; waiting for a better model moves human design to the lab rather than removing it, and gives up local design ([the Bitter Lesson applies compute to design rather than intellectual execution](./the-bitter-lesson-applies-compute-to-design-not-execution.md)). Whether a local function should exist is decided by its reason class, not by whether a human or a lab designed it.

## Generic mechanism and evolving content

The four classes suggest a separation between two parts of a harness.

- **The generic mechanism** carries classes 2 and 3 as a minimal interface: the loop, tool execution, a state store, context assembly and permission boundaries. **Conjecture:** this mechanism converges toward a small, stable interface, in the way operating-system interfaces stabilized while applications kept changing. A converged mechanism can be simple. This conjecture is not established; [machinery persists by warrant, not position](./machinery-persists-by-warrant-not-position-in-a-reflective-loop.md), and a better general mechanism may still replace the current one.
- **The content** carries class 4 and the deployment-specific part of class 3: decisions, conventions, failure history, project tests and promoted scripts. This content keeps changing, for two reasons. Environments shift, so local knowledge goes out of date. Deployments take on harder tasks as models improve, so new capability-compensation structure is written at the frontier ([scaling absorbs scaffolding at fixed task difficulty](./scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md)).

Two parts of the mechanism are clearer than the rest. First, orchestration need not be a mechanism feature. Because any barrier-delimited program with LLM calls converts into a select/call loop, [the practical scheduler is the host language](./the-practical-scheduler-is-the-host-language.md): the mechanism needs a returning model call, plus a way to reify the continuation when a run outlives its process. Orchestration programs are then content. Effects do not collapse this way. Tool execution, writes and a changing environment need their own semantics for what was observed, failed, committed or may be retried, which keeps class 2 a substantial part of the mechanism. Second, if harness evolution moves into content, the mechanism needs a store for retained procedures. It must hold them in both forms, prose and code, with a path to codify a procedure and to relax it back when the codification captured an accidental pattern ([codification and relaxing](./codification-and-relaxing-navigate-the-bitter-lesson-boundary.md)). It also needs admission and retirement rules, so the store does not grow without bound. That store is the counterpart of procedural memory, except that its procedures can be read and revised.

If the conjecture holds, harness evolution does not end; it relocates from the generic mechanism into the content that the agent builds and maintains on top of it. This is consistent with [the deployed system, not the model alone, being the unit of learning](./the-deployed-system-not-the-model-is-the-unit-of-learning.md), and with the claim that [deployed systems can learn from feedback with fixed model weights](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md).

Once the mechanism is thin, the remaining choice for each piece of content is whether to retain it or regenerate it on each run. A stronger model can rediscover more from scratch, so regeneration becomes cheaper. Retention still pays under two conditions. The first is cost: [rediscovery costs on recurring tasks can justify gated code reuse](./rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) when they exceed maintenance and retrieval costs. The second is authority: content that must be authoritative, not merely plausible, cannot be regenerated, because regeneration reproduces content without the record's authority.

## Evidence that qualifies the claim

Two studies bear on class 1. Neither tests the classification itself.

The [Freehand study](../sources/freehand-the-bitter-lesson-comes-to-agent-harnesses.ingest.md) ran 63 fixed Terminal-Bench 4 tasks with a minimal harness and each model family's own harness at two model tiers. Pooled across Claude and GPT, the minimal harness went from 6.2 percentage points behind at the lower tier to 4.8 points ahead at the higher tier; for GPT alone the confidence interval for the shift included zero. This fits class 1 absorption at fixed difficulty. A whole-harness comparison cannot say which functions the stronger model made unnecessary, and fixed tasks say nothing about classes 3 and 4, which matter in persistent deployments.

The *Waiting for Gödel* study evolved agent harnesses on fixed benchmarks. Its authors interpret the code changes this way: "stronger base models improve which interventions an editor chooses, whereas evolved harnesses mainly streamline how those interventions are executed" ([Waiting for Gödel](../sources/waiting-for-godel-self-improving-agents.ingest.md), verbatim), and "harness evolution mostly codifies routines that a capable initial agent can already discover and perform on its own" ([Waiting for Gödel](../sources/waiting-for-godel-self-improving-agents.ingest.md), verbatim). This is the authors' reading of qualitative changes "in our experiments", not a controlled measurement. On that reading, harness search on a fixed benchmark mostly produced class 1 content that a capable model could do without. The same paper found that a reported advantage of an evolving editor largely disappeared when the fixed editor was told where the evaluation logs were: "Much of the observed advantage can therefore be recovered by directing the fixed initial editor to information already available in the environment." ([Waiting for Gödel](../sources/waiting-for-godel-self-improving-agents.ingest.md), verbatim). The logs were already reachable through the existing interface; what carried the effect was one sentence stating where they were. That is a fact about this deployment, so the case is a class 4 effect, though a single one: a cheap piece of local knowledge did the work that evolved machinery was credited with.

## Scope

- The note classifies reasons for externality and predicts their response to capability gains. It does not claim that any particular harness, file layout or rule is permanent; the carrier of a persisting function can change.
- It excludes learning by weight updates, except where per-deployment training is the relocation route for class 4.
- Real functions can be hard to classify. A function whose reason is unclear yields no prediction until its reason is stated.
- Convergence of the generic mechanism is a conjecture. The longitudinal test is to track which harness parts survive across model generations on matched frontier deployments, with each part classified by these four reasons before the upgrade. The prediction fails if parts in classes 2–4 disappear at rates similar to class 1; the convergence conjecture fails if the generic mechanism keeps changing as much as the content does.

## Open Questions

- Does class 3 value actually rise with capability, or only persist? Measuring it needs the residual error rate and the detection rate of independent checks across model generations.
- Where does the retain-versus-regenerate boundary settle for content that is not authoritative, as rediscovery gets cheaper with each model generation?

---

Relevant Notes:

- [Scaling absorbs scaffolding at fixed task difficulty, not at the deployment frontier](./scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) — extends: supplies the fixed-difficulty versus frontier argument for class 1; this note adds the classification by reason for externality and the mechanism/content split
- [Codification and relaxing navigate the bitter lesson boundary](./codification-and-relaxing-navigate-the-bitter-lesson-boundary.md) — contrasts: draws the boundary by whether a codification defines the task or approximates it, which cuts across these reason classes
- [Model upgrades obsolete notes by function rather than uniformly](./model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md) — contrasts: makes the same function-not-artifact move for retained notes rather than harness functions
- [An agentic substrate becomes a software factory through family-specific production machinery](./agentic-substrate-needs-family-specific-machinery-to-be-a-factory.md) — contrasts: separates a general substrate from family-specific machinery, a split close to the generic mechanism and content
- [Agent-runtime analysis should separate scheduling, context assembly, and external state](./agent-runtime-analysis-should-separate-scheduling-context-state.md) — extends: names the components of the generic mechanism that the convergence conjecture concerns
- [LLM recompute cost shifts the store-vs-recompute balance](./llm-recompute-cost-inverts-the-store-vs-recompute-default.md) — extends: develops the retain-versus-regenerate economics for model-facing derived values
- [Operational signals that a component is a relaxing candidate](./operational-signals-that-a-component-is-a-relaxing-candidate.md) — enables: gives signals for spotting class 1 functions an upgrade has made removable
- [The bitter lesson selects production methods, not representational forms](./the-bitter-lesson-selects-production-methods-not-representational.md) — grounds: establishes that the lesson's axis is production method, which is why waiting is not more Bitter-Lesson-faithful
- [Will stronger models dissolve off-weights improvements?](./questions/will-stronger-models-dissolve-off-weights-improvements.md) — extends: situates the four-class externality account inside the standing question gathering frontier demand, persistent amplification, and off-weights loop speed
