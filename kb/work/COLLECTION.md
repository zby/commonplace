---
type: types/collection-contract.md
---

# Writing conventions for kb/work/ (workshop layer)

## Workshop layer, not a register

Catch-all space for in-flight work: drafts, investigations, scratch notes, pasted traces, migration plans — anything that exists to move active work forward. Not a clean register; workshops mix theoretical drafts, descriptive sketches, and prescriptive runbooks freely.

Quality goal is **move the work forward** and **extract durable conclusions when it closes**. Workshop value is consumed, not accumulated — a finished workshop should produce library artifacts (notes, ADRs, instructions, references) and then disappear.

Plain markdown without frontmatter is fine. Imported, copied, or transitional files with incomplete or incompatible frontmatter are also fine. Don't "fix" workshop files just to make them look like notes — add structure only when it helps the work continue or makes later extraction easier.

## Structure

Substantial work lives in a named subdirectory `kb/work/<workshop-name>/` with a short `README.md` (or `framing.md` / `plan.md`) saying what the work is and what would close it. Workflow run bundles are not workshops; they live in the ignored operational tree under `kb/workflow-state/data/current/`. Small one-off files can live directly under `kb/work/` until they disappear or grow into a workshop.

The framing file should fix only what a later session cannot safely determine
from its authorized evidence — the goal, who posed it and in what role (the
operator's direction, or an agent's proposal awaiting adoption), what closes
the workshop, the evaluation boundary, and bookkeeping conventions. It also
retains planner-held constraints, cross-work coupling, external commitments,
and coordination or evaluation premises that later work cannot reconstruct. A
later session cannot recover from the question whose intent it serves. Whether
the intent is still held is not a field: it is read from the workshop's
lifecycle position — listed in the Active Workshops list, or deleted — and
from the date posed, which the framing records so a triage of that list can
catch a stale question. Do not freeze method, first targets, or interpretation
merely because they can be chosen at framing time; retain them when privileged
evidence or coordination requires the choice, and otherwise let live evidence
discriminate — rationale: [An author should fix what the executor can't
determine, not what it will](../theory/fix-what-the-executor-cant-determine-not-what-it-will.md).

A workshop framing is a task commission relative to the Commonplace doctrine
that its executing runtime verifiably supplies. It must remain complete for its
purpose and authority boundary without the conversation that created it. If a
later worker does not receive a needed standing rule through that path, the
framing or worker packet carries the rule explicitly.

When a framing is an execution plan and deliberately leaves a consequential
future item coarse, name how it returns to decision: a replanning horizon,
discriminating observation or bounded probe, observable trigger, latest safe
decision point, or bounded executor authority. Drafts, scratch investigations,
and other non-plan workshops do not need this machinery.

When a workshop delegates consequential work, its worker packet states the
commissioned contribution and purpose, deviations from Commonplace doctrine,
and choices deliberately left to execution. It also fixes what the standing path
cannot determine: owned output or write scope, accessible inputs,
task-specific constraints and commitments, coordination boundary, verification
or feedback, and stop or escalation condition. Delegation stays inside the
workshop's existing authority. Parent scheduling, integration, and recovery
and the rule that nested delegation stays within the worker's existing task
authority and coordination boundary may be inherited when the runtime supplies
the root doctrine; any transfer or exception remains explicit. Parallel writers
still need task-specific disjoint ownership or an explicit coordination rule.

The Active Workshops list in [`kb/work/README.md`](./README.md) is the curated operational navigation surface, ordered with the most recently edited workshops first. Put a new workshop's one-line entry at the top when starting, move an entry to the top when making a substantive edit to its workshop (ignoring mechanical link-relocation or repo-wide sweeps), and remove it when the workshop closes. If the README already has unrelated uncommitted edits, do not partially stage it just to keep navigation immediately complete; commit the workshop artifacts atomically and update the README in a later navigation cleanup.

A workshop artifact may declare any valid type in the project, including
another collection's local type, so a draft can be validated against the
contract of the collection it is headed for. Only `kb/work/` allows this; the
type still belongs to its own collection.

## Starting mathematical work

Before a workshop commits to building a formal model, deriving a result, or importing a mathematical theory, read [Start mathematical work](../instructions/start-mathematical-work.md). It gives five framing questions and what to do when an answer is weak. The questions are advice, not a closure condition, and they do not fix the workshop's method. Their evidence is the [inventory of mathematical investigations](../reports/retained/mathematical-investigations-inventory-2027-01-01.md): review removed idle notation only after the effort was spent, and some stalled workshops stayed listed as active with no recorded decision.

## Title conventions

No constraint. Title fits whatever the workshop produces — claim, topic, plan, question.

## Outbound links

Permissive. Workshops freely cite the library to scaffold new work — library citation is how a workshop grounds itself in established knowledge before adding to it. Inline for prose connectives; footer for labelled — `- [title](path) — label: context phrase`.

Scan `kb/theory/`, `kb/reference/`, `kb/agent-memory-systems/`, `kb/agentic-systems/`, `kb/instructions/`, `kb/sources/`, and peer workshops in `kb/work/` for link targets. Workshop links are working notes, not durable graph contracts — borrow from theoretical/descriptive/prescriptive labels as the work calls for, or use a local phrase. Authorisation is loose; the articulation test still applies.

**Labels (suggestions, not authoritative):**

| label | destinations | reader-need / when to use |
|---|---|---|
| `extends`, `grounds`, `mechanism`, `contradicts`, `contrasts` | theory | theoretical-shaped (see `kb/reference/link-vocabulary.md`) |
| `evidenced-by`, `abstracted-from` | theory, reference, agent-memory-systems, agentic-systems, sources, external, work | the target bears on this working assertion / the workshop was abstracted from this |
| `is-evidence-for` | theory, reference, work | this working observation bears materially on the target assertion without implying target-side uptake |
| `rests-on` | theory | this working design or rule depends on this claim |
| `defined-in` | theory/definitions | reader may not know the term |
| `draws-on`, `tests`, `depends-on`, `produces`, `supersedes` | any | working-state labels — use whichever fits the workshop's progress |
| `see-also` | any | adjacent companion |

Library collections do not link **into** `kb/work/` — workshops are sinks, not sources of durable references. If a workshop produces something the library should cite, extract it first.

## Closing a workshop

When the workshop's question is answered, extract the durable conclusions into the right library collection (`kb/theory/`, `kb/reference/`, `kb/instructions/`, `kb/reference/adr/`), delete the workshop directory, and remove its entry from `kb/work/README.md`. See `kb/theory/a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md` for the rationale.

**No redirect, deliberately.** Workshops are published — `kb/work/` is not in `properdocs.yml`'s `exclude_docs`, because a live workshop is worth showing to someone for consultation. But closure does not add a `redirect_maps` entry the way [retiring a library artifact](../instructions/retire-artifact.md) does. The layer is temporary by design: a workshop URL was never a durable address, and a closed workshop often has several successors or none, so there is frequently no honest target to point at. Dead workshop URLs are an accepted cost, not an oversight — 84 closed workshops have left one redirect between them. Do not "fix" this by back-filling redirects.

## What does NOT belong here

- Anything stable enough to be referenced from the library → promote to the right durable collection
- External source captures → `kb/sources/`
- Durable external agentic-system and harness analyses → `kb/agentic-systems/reviews/`
- Report outputs → choose `kb/workflow-state/data/current/` for run records or `kb/reports/retained/` for citable reports
