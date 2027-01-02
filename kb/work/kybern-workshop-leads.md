# Kybern Workshop: leads to borrow, not evidence to cite

Recorded 2027-01-02 at the operator's direction. [Kybern Workshop](https://github.com/supernovae/kybern-workshop/tree/adc0fe1a06e801542fc939691b86de17188b2672) is a public repository of small-model training recipes and experiment records. Three of its ideas bear on open Commonplace work. This file records them as leads: each states the idea, where it sits in the repository, and what Commonplace would have to show itself before adopting it.

These are not ingests. The repository's results are self-reported, no model weights are published, and the evaluation suites are the author's own. Nothing here may be cited as support for a Commonplace claim. Only the top-level README, `AGENTS.md` and the files linked below were read, and no reported number was verified. Links are pinned to commit `adc0fe1a0` (2027-01-01).

## When to upgrade a lead to an ingest

The operator expects the project may become more dependable. Re-check the repository, and ingest the relevant file through `cp-skill-ingest`, when one of these holds:

- weights or a runnable evaluation are published, so a reported result can be reproduced;
- someone outside the project reproduces or reviews a result;
- a Mathematics of Learning stage listed below is marked closed with its measurements in the repository;
- a Commonplace note would otherwise have to cite one of these results as support.

Until then, a lead may shape a design or an experiment here, and the evidence for it is owed by Commonplace.

## Lead 1: compile natural language to a small checked language, with refusal as a result type

**Where:** [`campaigns/darkmatter-zero/ARCHITECTURE.md`](https://github.com/supernovae/kybern-workshop/blob/adc0fe1a06e801542fc939691b86de17188b2672/campaigns/darkmatter-zero/ARCHITECTURE.md).

**Idea:** a trained model lowers a natural-language request into a small intermediate language. A deterministic parser and checker accept or reject that output. Three outcomes are ordinary results of the language, not failures: ask for a missing input (`HALT_CLARIFY`), mark a span that the language cannot express (`HALT_RESIDUAL`, which must quote the request verbatim), and decline the request as out of scope (`OUT_OF_SCOPE`). A separate verifier reads only the compiled form, not the original request. Control flow belongs to the runner, not to the model.

**Bears on:** the question raised beside [`weng-formal-symbolic-learning`](./weng-formal-symbolic-learning/README.md) of whether an agent could write a symbolic interpreter for a bounded class of natural-language instructions. DarkMatter is the contrast case: its lowering step is learned, while Weng's programs are written and patched by an agent. The shared part is the design of the target: a language small enough to check, with explicit results for what it cannot express. That sidesteps the obstacle the [`ideal-interpreter`](./ideal-interpreter/README.md) workshop met, since the checker judges the compiled form and never has to define a correct reading of the sentence.

**Owed by Commonplace before adopting:** one narrow class of Commonplace instructions with a target language and a checker; a count of how many real instructions compile, how many end in each refusal result, and whether a refusal is raised when it should be. The last needs a set of instructions with known gaps.

## Lead 2: a stage table for a research programme, and two planned measurements

**Where:** [`experiments/mathematics-of-learning/README.md`](https://github.com/supernovae/kybern-workshop/blob/adc0fe1a06e801542fc939691b86de17188b2672/experiments/mathematics-of-learning/README.md).

**Idea, format:** the programme is a table of stages. Each stage names the question, the competing explanations, the first test that would discriminate between them, and the decision the answer feeds. A stage is closed only with its measurements recorded.

**Idea, content:** two planned stages match measurements that the [mathematical investigations inventory](../reports/retained/mathematical-investigations-inventory-2027-01-01.md) found missing here:

- MOL-03 asks whether factored or executable rules keep their saving over a table as the exception rate rises, counting schema and decoder size and verification time.
- MOL-11 asks whether verifying a reusable executable once pays back within a measured workload, counting build, verification, repair and execution.

Both are plans in the repository, not results.

**Bears on:** the `research-program` workshop, which is collecting related research programmes, and the break-even arguments in the inventory's cost-comparison group.

**Owed by Commonplace before adopting:** for the format, one Commonplace workshop framed this way and a judgement of whether the table changed what was tested first. For the measurements, our own runs; their design can be borrowed as a starting point.

## Lead 3: rules for an agent working in a records-only repository

**Where:** [`AGENTS.md`](https://github.com/supernovae/kybern-workshop/blob/adc0fe1a06e801542fc939691b86de17188b2672/AGENTS.md) and [`docs/research/README.md`](https://github.com/supernovae/kybern-workshop/blob/adc0fe1a06e801542fc939691b86de17188b2672/docs/research/README.md).

**Ideas:**

- When a task seems to need a capability that the repository does not have, stop and report the gap. Do not write a local stand-in to make the task pass.
- Never write a value that was not measured. Changing a published recipe makes a new recipe.
- A research note labels each claim as reported by others, reproduced locally, or open. It names the cheapest check that would change the next decision and what each outcome would change.

**Bears on:** Commonplace's own agent rules and the ingest and note types. Commonplace already separates source claims from its own and records missing features instead of building them. The stand-in rule and the three-way claim label are stated more sharply there.

**Owed by Commonplace before adopting:** a case from our own history where a stand-in or an unmeasured value caused a later error. Without one, this is a wording suggestion and belongs in no rule. No open workshop owns this lead.

## Dropped

The relational-knowledge pilot (`examples/relational-knowledge-microlab/`) reports that a factorized serialization used fewer tokens and gave worse held-out loss. Without the authority of a checked result it is one small data point, so it is not recorded as a lead. The training recipes, run configurations and model components are general machine learning and outside Commonplace's scope.
