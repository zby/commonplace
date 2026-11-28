---
type: agentic-system-analyses/types/agentic-system-memory-report.md
description: "Gemini DemoLab's installed skill text, task-local evidence handoffs, and output reuse limits at the external host boundary."
run-id: AAS-2026-11-28-demolab-36e18f16e5b5-01
source-identity: "https://github.com/google-gemini/demolab"
reviewed-boundary: "6a5e364114af46a31afd64f833a41e3d83271da6"
---

# Gemini DemoLab memory report

## Boundary and evidence

The memory boundary is the supplied [boundary](boundary.md): two shipped skills and their installation and maintenance declarations at `6a5e364114af46a31afd64f833a41e3d83271da6`, with the host loop outside the boundary. This report includes intended instruction loading, task context selection, and the handoffs that could carry retained material. It does not treat ordinary tool returns, installed static instructions, or a completed deliverable as learned agent memory. Host and provider session state, checkpoints, caches, model internals, and actual install, tool, and service behavior are outside the source; their contents, retention, expiry and later consumption cannot be determined here.

The table reports direct reads of frozen SRC-1 source, with supplied runtime records cited as the provisional account they corroborate or refine. The tracked tree was re-enumerated at the same revision. The included evidence is doctrine/design except for README performance claims (reported operation); no trace or causal experiment was supplied.

| Entry point or operation | Direct source (SRC-1) | Coverage and limit |
|---|---|---|
| Individual skill installation, browse/install, and plugin registration/install | `README.md`, `.agents/plugins/marketplace.json`, `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `plugin.json`, both skill files (`skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`) | [MEM-OBJ-skill-description](#mem-obj-skill-description), [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation); no target CLI dispatch, hooks, registered executable tools, or library/service endpoints to trace ([RT-ABS-local-dispatch](runtime.md#rt-abs-local-dispatch)). The named CLI and editor commands, roles and tools are external, not alternative DemoLab read-back APIs. |
| Maintain, replace or decline shipped guidance | `CONTRIBUTING.md`, `README.md` | [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution); no installed-copy refresh, rollback or deactivation contract. |
| Orientation, research/browser delegation, direct fallback, cancellation and focused verification | `skills/deep-research/SKILL.md` | [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation), [RT-RTE-direct-research](runtime.md#rt-rte-direct-research), [MEM-OBJ-track-findings](#mem-obj-track-findings); actual inherited context, persistence and verifier inputs not established. |
| Research report and chat alternatives | `skills/deep-research/SKILL.md` | [MEM-OBJ-final-report](#mem-obj-final-report), [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation); no specified subsequent agent reader. |
| Read existing project conventions; edit, generate or reuse visuals; load project for review; critique and fix | `skills/gemini-frontend-design/SKILL.md` | [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery), [MEM-OBJ-project-code](#mem-obj-project-code), [MEM-OBJ-project-visuals](#mem-obj-project-visuals), [MEM-OBJ-rendered-screenshots](#mem-obj-rendered-screenshots); no deployment, durable review record, or required future agent load. |
| Evaluation and possible feedback into guidance | `README.md`, `CONTRIBUTING.md`, both skill files (`skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`) | [RT-CLM-reported-preferences](runtime.md#rt-clm-reported-preferences), [MEM-ABS-local-trace-admission](#mem-abs-local-trace-admission); no inspectable evaluation records or shipped feedback path to explain skill edits. |

The repository ownership, ignore and licensing paths remain excluded as in [boundary](boundary.md); no conclusions about review enforcement, untracked files or legal obligations follow. The skill texts invite external web, project and tool inputs, but the contents of those inputs are not part of SRC-1.

## Core ideas

- DemoLab separates discovery metadata from reusable prose. Its README's suggestion that skills avoid bloating *every* prompt does not establish lazy loading, a token budget or eviction. Installer choice and the prose in [MEM-OBJ-skill-description](#mem-obj-skill-description) afford selection; actual host trigger, context placement, precedence and cache policy are unknown. Within the task, the prose advises the model; it does not enforce tools, budgets or acceptance. See [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation), [RT-BAP-research-guidance](runtime.md#rt-bap-research-guidance) and [RT-BAP-design-guidance](runtime.md#rt-bap-design-guidance). SRC-1: `README.md`, `CONTRIBUTING.md`, `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`.
- Research selects what the lead should see by assigning scoped tracks and asking for checked findings, selected raw support and gaps rather than demanding complete search histories. A short task or absent worker tools can bypass the handoff. The result is a prescribed division of working context, not evidence of isolation or compaction. See [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation), [RT-RTE-direct-research](runtime.md#rt-rte-direct-research) and [MEM-OBJ-track-findings](#mem-obj-track-findings).
- Design uses existing project conventions as input and new render evidence to guide corrections. Project code and visuals have effects through their normal project consumers. The design skill does not turn screenshots or fixes into a reusable instruction update. See [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery) and [MEM-ABS-local-trace-admission](#mem-abs-local-trace-admission).

## Shared records

### Components

none declared in this member

### Operative objects

#### MEM-OBJ-skill-description
Label: Skill frontmatter description
Part of: [RT-OBJ-plugin-manifests](runtime.md#rt-obj-plugin-manifests)

Each `SKILL.md` stores a natural-language `description` value in Git-tracked YAML frontmatter. The field is a named metadata slot, but its value describes what the skill does and when to use it. The research value distinguishes broad investigations from simple lookups; the design value targets creation or redesign of web interfaces. The contribution guide requires the field for discovery and installation; its intended consumer is the external discovery path in [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation). The prose can inform selection without supplying either instruction body. Unlike a symbolic name or path, the value states task-fit guidance, not a fixed predicate. It is shipped contributor-authored text, not a summary derived from task traces. Its actual reader, matching policy, delivery to any agent and effect on activation are uninspected; the declared role does not show which hosts read the field or whether the prose changes a selection. SRC-1: `CONTRIBUTING.md`, `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`; the two header passages are retained in [RT-OBJ-plugin-manifests](runtime.md#rt-obj-plugin-manifests) and the discovery passage in [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation).

#### MEM-OBJ-track-findings
Label: Track findings and supporting excerpts

Natural-language selections made by the research worker from external source material, with exact excerpts or raw outputs for key numbers and a gap list. Raw support can carry source text or structured values; the prompt does not prescribe a raw trace schema or a complete transcript return. The lead receives selected material through the host's worker-return channel to judge evidence and plan follow-up; message encoding, physical storage and recovery are unspecified. Only the handoff is prescribed, not a durable trace archive. No counterpart: [RT-OBJ-deep-research](runtime.md#rt-obj-deep-research) is the instruction, not the findings it requests. SRC-1: `skills/deep-research/SKILL.md`.

> 3. Keep evidence primary: tell subagents to verify claims against primary sources rather than search snippets, include exact quotes or raw outputs for key numbers, and return partial verified findings plus remaining gaps when they hit their search budget instead of looping.
> --- `skills/deep-research/SKILL.md`

#### MEM-OBJ-final-report
Label: Final research report

Derived natural-language synthesis, with source links for human inspection, a short summary and an unresolved section where needed. The lead admits content from the research inputs, not from a required schema or human content approval. The named storage destination is the host session artifact directory when available; format, path naming, durability and reload API are unspecified. A short chat pointer and key decisions are separate access information and summary, not the full evidence payload. Direct headless reply instead carries the answer through the host chat channel; persistence there is unspecified. The intended reader is the user, not a later agent configured to learn from the report. No counterpart: [RT-OBJ-deep-research](runtime.md#rt-obj-deep-research) is the producer's guidance, not this work product. SRC-1: `skills/deep-research/SKILL.md`.

> 5. Synthesize: write the final report to the session Artifact Directory Path when available, or reply directly in headless runs, using Simplified Technical English, inline clickable citations, a 2-sentence top-line summary, and a brief Unresolved section whenever sources conflict or data is missing. When writing an artifact, keep chat output to a short pointer and key decisions.
> --- `skills/deep-research/SKILL.md`

#### MEM-OBJ-project-code
Label: Project code, tokens and page copy

Project files mediated by the host. Existing framework and design tokens are task inputs with initial provenance outside the skill; code and tokens are symbolic at the build/render consumer. Page copy is natural language for readers even when embedded in code. The coding agent edits and checks these parts using the brief, existing conventions and review evidence; the project runtime/browser consumes their executable and display effects, not the reasoning behind them. The skill does not require a design rationale record. No counterpart: [RT-OBJ-frontend-design](runtime.md#rt-obj-frontend-design) is the advisory prose, not the project substrate or its content. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

> In an existing codebase, respect its established framework and design
> tokens; when starting fresh, define clean theme tokens
> --- `skills/gemini-frontend-design/SKILL.md`

#### MEM-OBJ-project-visuals
Label: Project visuals and relative references

Generated visuals are requested as project content selected by the coding agent and produced by an external tool; exact artifact encoding and generation backend are unspecified. A project-relative path is a symbolic locator consumed by the build or browser, not the visual content. Without generation the prompt allows inline SVG, CSS/Canvas or user-supplied assets: the first two are symbolic code producing visuals, while supplied asset encoding and provenance are unspecified. The rendering consumer and coding agent can use the result in the same task; no later design-agent reuse or rationale file is specified. Distinct from [RT-OBJ-frontend-design](runtime.md#rt-obj-frontend-design), which supplies the guidance. SRC-1: `skills/gemini-frontend-design/SKILL.md`; fallback passage in [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery).

> Where imagery earns its place and an image-generation tool
> (such as `generate_image`) is available, generate custom visuals saved
> inside the project with project-relative paths, using **one unique
> visual per item**.
> --- `skills/gemini-frontend-design/SKILL.md`

#### MEM-OBJ-rendered-screenshots
Label: Rendered desktop and mobile screenshots

Visual captures of the current project rendered through the external server/browser path, not a textual critique, a model checkpoint or proof of acceptance. The coding agent is told to inspect the images directly; screenshot encoding, capture destination, retention and any model-visible adaptation are unspecified. The agent, not a screenshot parser, uses the evidence against the checklist to decide fixes. No counterpart: [RT-OBJ-frontend-design](runtime.md#rt-obj-frontend-design) is the checklist guidance, not its task-local input. SRC-1: `skills/gemini-frontend-design/SKILL.md`; capture passage in [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery).

### Routes

none declared in this member

### Claims

none declared in this member

### Evidenced absences

#### MEM-ABS-local-trace-admission
Label: No shipped trace-to-guidance loop

- implementation conclusion status: absent

At SRC-1 `6a5e364114af46a31afd64f833a41e3d83271da6`, `git ls-tree -r --name-only 6a5e364114af46a31afd64f833a41e3d83271da6` enumerates the shipped paths; inspection of `README.md`, `CONTRIBUTING.md`, `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md` and the manifest paths verifies the division. The prescribed destinations for findings, reports and fixes are task products or task inputs; the only documented route to changing Git-tracked guidance is contribution/review. No shipped evaluator, trace store, checkpoint writer/reader, or procedure feeding those task results into skill updates is present. This is distinct from [RT-ABS-local-dispatch](runtime.md#rt-abs-local-dispatch), which addresses task execution, not the input/output chain for subsequent guidance. It does not exclude manual inspiration from evaluations or host-managed retention, compaction, resumes, or provider updates. SRC-1: contribution passage in [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution), final-report passage in [MEM-OBJ-final-report](#mem-obj-final-report), and render passage in [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery).

### Behavioral-authority paths

none declared in this member

## Annotations

#### On [RT-OBJ-plugin-manifests](runtime.md#rt-obj-plugin-manifests)

The `name`, package identity/version and path fields carry symbolic identifiers or locators. A skill path is access metadata, not the body it locates; the prose in [MEM-OBJ-skill-description](#mem-obj-skill-description) is assessed separately. SRC-1: `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`; discovery passage in [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation).

#### On [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

Working-context selection: the lead uses task breadth, need for live/authenticated full pages, and model speed/thinking to choose tracks and worker role. For broad topics the prose recommends three to five questions, capped at two to three on slow or high-thinking models; the worker budget is eight to twelve searches or tool steps at most, not a context-window or output-token limit. The lead supplies an angle, time frame and source scope per task. Only that supplied material and the requested findings crossing back are described. This resembles a separate work frame at the handoff, but DemoLab does not specify inherited messages, shared files, destruction of worker context or a reference through which to reload it. Evidence selection does not rule out the host also exposing traces. SRC-1: `skills/deep-research/SKILL.md`; budget passage in the annotated route and return passage in [MEM-OBJ-track-findings](#mem-obj-track-findings).

#### On [RT-RTE-direct-research](runtime.md#rt-rte-direct-research)

The lead uses the host's current context instead of worker-specific frames. When unfamiliarity triggers an orientation search, it supplies current-task evidence for scoping; it is not a retained index. The source does not specify how the host trims or reloads accumulated direct results. SRC-1: `skills/deep-research/SKILL.md`.

#### On [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery)

Project conventions are selected from the existing codebase, not from a DemoLab lookup keyed by task similarity. The agent checks code and copy and, conditionally, asks the host to render the current project. It selects desktop opening and scrolled views and a fixed mobile viewport; no token budget or screenshot retention is specified. The project is consumed by the browser, then captures by the coding agent, then fixes by the project. This is task-local feedback, not a specified mechanism for bringing evicted model context back. SRC-1: `skills/gemini-frontend-design/SKILL.md`; project and capture support in [MEM-OBJ-project-code](#mem-obj-project-code) and the annotated route.

#### On [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution)

A human contributor authors the replacement or addition; an approving human review is the declared admission rule, distinct from the Git merge that persists it. The guide also declares a contributor agreement requirement outside the technical submission checklist; neither rule establishes platform enforcement. No per-task human approval of research evidence or design edits follows from that rule. No prescribed evaluation result, trace or retained rationale is required as input to approval or delivered with the installed skill body. A changed skill can be used on a later install, but installed guidance is not an automatic trace-fed update. SRC-1: `CONTRIBUTING.md`, `README.md`; approval passage in the annotated route.

## Write side

The shipped guidance is edited and admitted through [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution); the user selects a distribution through [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation). The initial content's detailed lineage, including how any evaluation shaped a rule, is not established. Withholding approval prevents admission under the declared policy, but technical enforcement and withdrawal from already installed copies are unspecified. The README evaluations do not constitute an admission gate or a readable retained update ([RT-CLM-reported-preferences](runtime.md#rt-clm-reported-preferences), [MEM-ABS-local-trace-admission](#mem-abs-local-trace-admission)).

Research workers, or the lead in the direct branch, acquire external evidence. The skill prefers primary evidence to snippets, not a host-implemented trust ranking or validation rule. Worker selection preserves some raw support and unresolved gaps; the lead determines which findings and citations to include. The user supplies scope, not per-item approval. Budget exhaustion requests partial results, and cancellation requests dropping a straggler from the wait, not deleting its evidence or session. One targeted follow-up is reserved for important gaps; a fresh verifier is conditional on stakes or data intensity. Neither rejection of unsupported conclusions nor source conflict requires trace erasure: the report can expose conflicts or missing data. No subsequent correction, expiry or withdrawal procedure for a written report is specified. See [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation), [RT-RTE-direct-research](runtime.md#rt-rte-direct-research), [MEM-OBJ-track-findings](#mem-obj-track-findings), [MEM-OBJ-final-report](#mem-obj-final-report). SRC-1: `skills/deep-research/SKILL.md`.

> 4. Resolve gaps and avoid straggler stalls: read findings as they arrive. If most subagents finish and one track stalls, cancel the stalled worker and move on. Run one targeted follow-up pass only if important gaps remain, and spawn a fresh verification subagent only for high-stakes or data-heavy reports.
> --- `skills/deep-research/SKILL.md`

For design, the brief and project constrain the agent's choices; the agent decides whether visual content merits generation and applies edits using host tools. Code and copy audit and conditional screenshots inform one focused fix pass, not a mandatory independent acceptance oracle. That pass can replace a design choice in the project; no screenshot cleanup, asset garbage collection, rollback, or admission of a reusable critique is directed. Existing user-supplied inputs remain distinct from automatically generated assets and agent-authored code. See [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery), [MEM-OBJ-project-code](#mem-obj-project-code), [MEM-OBJ-project-visuals](#mem-obj-project-visuals), [MEM-OBJ-rendered-screenshots](#mem-obj-rendered-screenshots). SRC-1: `skills/gemini-frontend-design/SKILL.md`.

## Read-back

Installed guidance is intended for task-time loading, not retained task experience. The installation request is explicit; the later activation trigger, actual use of [MEM-OBJ-skill-description](#mem-obj-skill-description) or other selector inputs, delivery method and window budget depend on the external host. No independently initiated supply of accumulated task material is established. See [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation), [RT-BAP-research-guidance](runtime.md#rt-bap-research-guidance), [RT-BAP-design-guidance](runtime.md#rt-bap-design-guidance).

Research workers deliver findings as requested by the lead; arrival timing is not unsolicited retrieval from a store. The lead uses the returns to synthesize or choose follow-up. The fresh verification role does not specify what earlier findings or traces are carried into its work. Chat carries either the full headless answer or a pointer and key decisions if an artifact is written. The latter affords a user lookup of the file, but does not configure an agent to resolve the pointer later. Neither the summary nor the report is specified to replace an accumulated model window. See [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation), [MEM-OBJ-track-findings](#mem-obj-track-findings), [MEM-OBJ-final-report](#mem-obj-final-report). SRC-1: `skills/deep-research/SKILL.md`.

The design prompt affords successive use of project state: the coding agent is directed to honor existing conventions and the rendered project uses referenced assets. This can carry prior work into a redesign when it is present in the supplied codebase. No lineage from an earlier DemoLab invocation, retrieval selector for agent experience, or mechanism loading the earlier critique is specified. Within a task the rendering and screenshot path requests evidence of the project's current state, not an accumulated memory checkpoint. See [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery), [MEM-OBJ-project-code](#mem-obj-project-code), [MEM-OBJ-project-visuals](#mem-obj-project-visuals), [MEM-OBJ-rendered-screenshots](#mem-obj-rendered-screenshots). SRC-1: `skills/gemini-frontend-design/SKILL.md`.

## Integration issues

- [MEM-OBJ-skill-description](#mem-obj-skill-description) is a material part of [RT-OBJ-plugin-manifests](runtime.md#rt-obj-plugin-manifests), not a duplicate. The description can inform discovery without carrying the skill body; conversely, `./skills` is a locator, not the payload. The host's actual use of each field remains unresolved, and installed or matched metadata does not prove body delivery ([RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation)). SRC-1: `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`.
- Qualify the later-read-back limit in [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery) without changing the no-prescribed-later-load finding: `skills/gemini-frontend-design/SKILL.md` explicitly addresses an existing codebase. [MEM-OBJ-project-code](#mem-obj-project-code) documents the afforded reuse of project conventions, without attributing that project's provenance to earlier skill runs.
- In [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation), the word “fresh” and track-specific handoffs in `skills/deep-research/SKILL.md` do not resolve worker inheritance, the verifier's exact inputs, trace persistence, post-cancellation visibility, or recovery. [MEM-OBJ-track-findings](#mem-obj-track-findings) describes the requested payload only; missing host evidence prevents session isolation and reload claims. The artifact-directory and headless branches in that same file leave other no-directory conditions, file lifetime, and post-delivery access unresolved ([MEM-OBJ-final-report](#mem-obj-final-report)).
- The design tool availability branches do not resolve the generation backend or artifact encoding, or how screenshots get to the agent and whether they are retained. The no-browser/screenshot case still has a code and copy audit, not a demonstrated equivalent visual check. SRC-1: `skills/gemini-frontend-design/SKILL.md`; [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery), [MEM-OBJ-project-visuals](#mem-obj-project-visuals), [MEM-OBJ-rendered-screenshots](#mem-obj-rendered-screenshots), [RT-CMP-host-model](runtime.md#rt-cmp-host-model).
- The source cannot resolve external model mutability or host/provider session and checkpoint operation. The install and contribution paths also leave caches, updating already installed copies, uninstall and rollback unspecified. These gaps limit claims about later delivery and invalidation, not the documented user install and human contribution roles. SRC-1: `README.md`, `CONTRIBUTING.md`, both skill files (`skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`); [RT-CMP-host-model](runtime.md#rt-cmp-host-model), [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation), [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution).
- Evaluation inputs, outcomes beyond the reported rates, and links from evaluation to individual skill edits are unresolved. No component-level benefit or evidence-responsive guidance revision follows from the rates. SRC-1: `README.md`, `CONTRIBUTING.md`; [RT-CLM-reported-preferences](runtime.md#rt-clm-reported-preferences), [MEM-ABS-local-trace-admission](#mem-abs-local-trace-admission).
- No duplicate of a supplied record is intended. Apart from the separately declared description part, the new operative objects are outputs or project inputs, not the instruction bodies; the bounded trace-admission absence concerns a different responsibility from the absent local dispatcher.

## Limitations and checks

Rechecked the boundary revision against the source checkout HEAD and used explicit commit objects for tree enumeration and blob inspection. The method worktree HEAD was `72f6f26652d8a5d2567dccbab7a0a5e78855ec08`; the job, worker rules, member types and record contract read were the invocation's supplied files. Neither the target nor its tools, services or evaluations were run. The available source cannot establish actual activation, deployed context isolation, persistent host read-back, compliance with prescribed budgets or causal benefit.

Validation: the deterministic memory member content check passed. It does not check invocation residue or establish claim support or job acceptance.
