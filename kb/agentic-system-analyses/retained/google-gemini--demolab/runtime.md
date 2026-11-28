---
type: agentic-system-analyses/types/agentic-system-runtime-report.md
description: "Runtime baseline of Gemini DemoLab's shipped skills and plugin declarations, through the handoff to external agent hosts."
run-id: AAS-2026-11-28-demolab-36e18f16e5b5-01
reviewed-boundary: "6a5e364114af46a31afd64f833a41e3d83271da6"
---

# Gemini DemoLab runtime report

## Runtime account

DemoLab ships reusable instructions, not the executor. Its consequential work is to give an external agent a research workflow or a frontend design and review workflow. A user installs an individual skill or the plugin, then supplies a task to the host. The installation declarations stop at discovery; the instruction files prescribe what an agent should do if activated. The model, tool dispatch, and resulting effects lie beyond the frozen repository. Coverage here rechecks the pinned tree and the manifest, README, contribution guide and both skill bodies already in SRC-1, with no added evidence layer. No supplied traces establish activation, operation or benefit; the README's preferences are reported results, not independently inspectable runs ([RT-CLM-reported-preferences](#rt-clm-reported-preferences)).

### Entry and ordinary research invocation

The README names Vercel and Context7 for individual skill installation and Antigravity, Claude Code, Cursor and Codex for plugin installation. The Codex and Claude Code marketplace entries point to the repository root. The Codex and Cursor plugin manifests explicitly point to `./skills`; the Claude Code and root plugin manifests identify the package without that field. The skill files have names and task descriptions. Neither installing nor matching a description establishes that a given host loaded the body. [RT-RTE-skill-installation](#rt-rte-skill-installation) separates the user and installer decisions from the later agent decision. SRC-1: `README.md`, `.agents/plugins/marketplace.json`, `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `plugin.json`, `CONTRIBUTING.md`.

For an ordinary broad research request after activation, the foreground agent is the lead and next-step owner. It considers the user's request, clarifies genuinely ambiguous scope and may map unfamiliar terrain with a quick search. It splits the topic into non-overlapping questions; model speed or thinking level changes the recommended number of tracks. It proposes per-track angle, time frame, source scope and work budget, and asks the host to run research workers concurrently, with a browser role when live or authenticated full pages are needed. Workers are instructed to prefer primary evidence and return quotes or raw outputs for important numbers, verified partial findings and gaps. The lead consumes those returns as they arrive. It can cancel a straggler after most tracks finish, run targeted follow-up for important gaps and use a fresh verification worker only for high-stakes or data-heavy work. It then writes a cited report to the session artifact directory when available, keeping chat to a pointer and key decisions, or replies directly in a headless run. The prompt does not resolve every other missing-directory condition. This is the prescribed path, not an executed example. [RT-RTE-research-delegation](#rt-rte-research-delegation); SRC-1: `skills/deep-research/SKILL.md`.

### Forcing cases and controls

1. **No subagent tools, or a narrow request.** Lack of subagent tools selects direct execution of search tracks by the lead. A narrow request can be answered directly or with at most two workers under the body, even though the discovery description discourages use for simple factual lookups. These are prompt branches, not a demonstrated host reachability rule. In direct execution there is no prescribed separate worker context or return channel; host handling of the lead's context remains unknown. [RT-RTE-direct-research](#rt-rte-direct-research); SRC-1: `skills/deep-research/SKILL.md`.
2. **No image-generation tool.** After a user design brief activates the design skill, the coding agent chooses a visual direction from the brief and existing project conventions and builds the site through host tools. If imagery is appropriate but generation is unavailable, the prompt calls for inline SVG, CSS/Canvas or user-supplied assets instead. When generation is available and used, it calls for unique visuals per item saved inside the project and referenced by relative paths. Availability is an input to the agent's choice, not a grant made by DemoLab. [RT-RTE-frontend-delivery](#rt-rte-frontend-delivery); SRC-1: `skills/gemini-frontend-design/SKILL.md`.
3. **No browser or screenshot tools.** The design skill still calls for a code and copy checklist. Its local-server and desktop/mobile capture procedure is conditional on tool availability; it names no substitute visual check for the no-tool case. The general instruction to verify visually does not establish an enforced stop or observed delivery in that case. With the tools, the coding agent is to inspect opening and scrolled desktop views plus a mobile view and apply fixes in one focused pass. The repository does not give a terminal response schema or deployment action. [RT-RTE-frontend-delivery](#rt-rte-frontend-delivery); SRC-1: `skills/gemini-frontend-design/SKILL.md`.

The owner of the research budget, source checks, cancellation and output choice is the interpreting agent at the planning, worker instruction and synthesis steps. The owner of the design checks is the interpreting agent at build and pre-delivery review. Both have **best effort** strength: prose is the only in-boundary control on the prescribed paths. Research requires host contracts for search, dispatch, completion, cancellation and output writes, or direct tools in the fallback. Design requires host project access and, for the optional paths, image generation and rendering tools. The manifest's install policy is a declaration addressed to the installer, not evidence of task-time enforcement. For these controls, doctrine conclusion status is `claimed`; operation conclusion status is `uninspected`. SRC-1: `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`, `.agents/plugins/marketplace.json`.

The capability surface requested by the prompts includes browsing and web search, delegation, artifact/project writes, image generation and serving and inspecting a local page. The current grant set and deployed isolation envelope are not supplied. No DemoLab dispatcher mediates these effects ([RT-ABS-local-dispatch](#rt-abs-local-dispatch)). Direct provider calls and provider-native tools, host callbacks and extensions, shell or background processes, remote workers, manual workflow control and durable host resumes are not specified as DemoLab execution routes. If the host offers any of them, the skill text alone cannot constrain them. The research role names are not worker identities or permission grants, and local-server advice does not select a shell API. No conclusion about host bypass, actual context separation, permission approval or cross-host equivalence follows. [RT-CMP-host-model](#rt-cmp-host-model) separates model mutability from prompt revision. SRC-1: both skill files (`skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`) and `README.md`.

### Change admission

A research report or site edit changes the requested work product, not the installed skills. The lead chooses what evidence to include and what to leave unresolved; the coding agent decides what to edit or fix using the design guidance and, when available, rendered feedback. Neither route specifies a mandatory external approval, automatic rollback or later loading of the work product as skill guidance. The distinct path for changing the shipped instructions is contributor edit or addition, pull request and approving review before merge, followed by external installation to affect a host. This is a declared human review policy, not an inspected merge gate, update service or runtime self-edit loop. The frozen boundary does not support conclusions about actual enforcement or rollback of a release. [RT-RTE-research-delegation](#rt-rte-research-delegation), [RT-RTE-frontend-delivery](#rt-rte-frontend-delivery), [RT-RTE-skill-contribution](#rt-rte-skill-contribution); SRC-1: `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`, `CONTRIBUTING.md`, `README.md`.

## Shared records

### Components

#### RT-CMP-host-model
Label: Host-supplied agent model

The skills address a lead, possible research/browser/verification workers, and a coding agent; the README names Gemini 4 as an evaluation family, not a runtime binding. The reasoning model is distributed-parametric, with provider/host weight storage outside the boundary. No parameter change is prescribed; whether parameters change during actual operation is uninspected. Exact model version is not pinned by the skills; whether the host selects a mutable endpoint, or that endpoint resolves to another model, is uninspected. Lead and workers need not share model versions; no routing or independent model choice is established. The optional image-generation tool is an external capability with no specified backend: whether it uses a model, its parameter updates, version and endpoint mutability are uninspected. SRC-1: `README.md`, `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`.

### Operative objects

#### RT-OBJ-deep-research
Label: deep-research instruction body

Natural-language workflow in the Git-tracked Markdown body, distinct from the YAML discovery fields. The lead is its intended consumer; workers receive task instructions rather than a specified copy of the body. SRC-1: `skills/deep-research/SKILL.md`.

#### RT-OBJ-frontend-design
Label: gemini-frontend-design instruction body

Natural-language design guidance and review checklist in the Git-tracked Markdown body. The checklist uses Markdown syntax but is addressed to the coding agent, not a shipped executable validator. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

#### RT-OBJ-plugin-manifests
Label: DemoLab discovery and packaging declarations

The Git-tracked JSON manifests encode package names, versions and paths symbolically. The Git-tracked skill YAML provides symbolic metadata: `name` is an identifier, and `description` is a named field used for discovery. The value of `description` is natural-language guidance about when to use the skill, not a symbolic selection rule. The source does not establish whether a host matches this text by a fixed rule, passes it to a model or human for interpretation, or uses it another way. SRC-1: `.agents/plugins/marketplace.json`, `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `plugin.json`, `CONTRIBUTING.md`, `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`.

> Use for broad surveys, multi-angle investigations, or exhaustive comparisons. Do not use for simple factual lookups.
> --- `skills/deep-research/SKILL.md:3-3`

> Use when creating or redesigning web interfaces, covering layout, color, typography, custom imagery, and motion.
> --- `skills/gemini-frontend-design/SKILL.md:3-3`

### Routes

#### RT-RTE-skill-installation
Label: Skill installation and discovery

A user chooses the individual skill or plugin. The external installer consumes registration and skill metadata; a later host selection would supply the instruction body to the agent. The package changes available guidance rather than defining new executable tools. The user chooses what to install and can decline installation; installer validation, failure handling, uninstall, activation and replacement semantics are unspecified. The README commands guide that choice. This is setup, not an experiment; there is no answer oracle. SRC-1: `README.md`, `CONTRIBUTING.md`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`.

- Immediate return: Intended installed skill or plugin; no installer response contract in the source.
- Later read-back: inapplicable — later consumption of installed static instructions is not material accumulated through task use.
- Delegated visibility: inapplicable — no worker handoff on the installation route.
- Selection predicate: User selects skill or plugin; named metadata aids discovery, while actual host activation is unspecified.
- Invalidation or expiry: uninspected — installer update, cache and removal are external.
- Activation or effect: Declares a path to discovery and instruction delivery; neither actual delivery nor behavior change established.
- Evidence limits: Documentation and manifests, not a host implementation or installation trace.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> Add a `SKILL.md` with required `name` and `description` YAML frontmatter so it can be discovered and installed via [`npx skills`](https://github.com/vercel-labs/skills):
> --- `CONTRIBUTING.md`

#### RT-RTE-research-delegation
Label: Delegated research and synthesis

The user's open research request gives the lead scope. The lead sets work tracks and budgets and can cancel a straggler. Workers propose evidence; the lead chooses follow-up, what enters the report and what remains unresolved. Primary sources provide references for individual claims, not a supplied answer key or automatic correctness test. The body guides report admission through primary evidence and limited verification. There is no prescribed human sign-off at synthesis or rollback after writing; partial returns and a targeted follow-up are the prescribed recovery. SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: Track findings and gaps to the lead, then a session report and brief chat pointer, or direct headless reply.
- Later read-back: inapplicable — worker returns are ordinary current-task state and no later report reload is prescribed.
- Delegated visibility: Task-specific angle, time frame, source scope and budget are requested; inherited context, shared state and isolation are uninspected because dispatch is external.
- Selection predicate: Broad or complex work with subagent tools; full-page needs select the browser role, and gaps or stakes shape follow-up.
- Invalidation or expiry: Requested per-worker budget and straggler cancellation govern stopping, not retained-material invalidation.
- Activation or effect: Requests parallel evidence gathering and synthesis; no observed compliance or improvement.
- Evidence limits: The body alone cannot establish worker scheduling, enforcement, tool grants or write durability.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> Give each subagent a distinct angle, time frame, source scope, and a budget of at most 8 to 12 web searches or tool steps.
> --- `skills/deep-research/SKILL.md`

#### RT-RTE-direct-research
Label: Direct research fallback

The lead becomes the search executor through host tools when workers are unavailable. For narrow work the body permits a direct answer even though the description discourages activation for simple lookups. The lead owns search and report decisions as in [RT-RTE-research-delegation](#rt-rte-research-delegation), without separate worker proposals or vetoes; no reference answer is supplied. The worker budget and cancellation text do not establish a counter or cancel gate for direct calls. SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: Search evidence to the foreground agent, with synthesis or a direct answer to the user.
- Later read-back: inapplicable — no later consumer of accumulated material is prescribed.
- Delegated visibility: inapplicable — direct execution has no specified delegate.
- Selection predicate: No subagent tools selects direct tracks; narrow or factual scope permits a direct answer.
- Invalidation or expiry: No separate direct-track timeout or expiry is stated; follow-up is conditioned on important remaining gaps.
- Activation or effect: Reassigns track work to the lead in the instructions; actual reachability and execution are uninspected.
- Evidence limits: No host record establishes that the description or body decides activation in practice.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

#### RT-RTE-frontend-delivery
Label: Frontend build and review

A user's design brief and the project supply constraints; the coding agent proposes and applies site edits through the host, audits code and copy, and judges renders when available. The user sets the brief but the skill specifies no per-edit approval. The rendered page is evidence against the checklist, not an independently supplied expected page or answer oracle. This open-request mode admits fixes through the coding agent's review, with a single focused visual fix pass prescribed. The project changes persist subject to host storage; the instructions do not prescribe deployment, rollback or behavior-guidance revision. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

- Immediate return: Project edits and possibly image assets; no fixed chat response is specified.
- Later read-back: inapplicable — immediate code and render inspection is task state, not a prescribed later agent load of completed work.
- Delegated visibility: inapplicable — no subagent handoff specified; optional tools consume their task inputs under external contracts.
- Selection predicate: Build or redesign brief; appropriate imagery and available generation tool select custom generation; browser or screenshot availability selects concrete render checks.
- Invalidation or expiry: No expiry for project assets specified; a focused fix can replace work during review.
- Activation or effect: Prescribes project edits and conditional rendered review, not proof either occurred or improved the site.
- Evidence limits: No executable checklist, tool grant, approval record, project trace or release evidence.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> If no image-generation tool is available, craft
> bespoke inline SVGs, CSS/Canvas visuals, or user-supplied assets - never
> guess external image URLs or hardcode machine-local filesystem paths.
> --- `skills/gemini-frontend-design/SKILL.md`

> When browser or screenshot tools are available, run the local dev or
> HTTP server so web fonts and project assets load, capture **both desktop
> (opening viewport AND scrolled below-the-fold sections at true desktop
> viewport height) and `390x844` mobile views**, and inspect the rendered
> screenshots directly.
> --- `skills/gemini-frontend-design/SKILL.md`

#### RT-RTE-skill-contribution
Label: Skill contribution and review

A contributor proposes a patch or new skill. The guide specifies directory layout, YAML discovery fields and contribution checks. An approving reviewer is required by policy before a merge, so withheld approval can prevent admission under that policy. It is ordinary maintenance with no prescribed benchmark oracle or automatic improvement trigger. An accepted edit persists in Git; it can shape subsequent installs, not an already running host by itself. Actual merge permissions, release propagation and rollback are not specified by the guide. SRC-1: `CONTRIBUTING.md`, `README.md`.

- Immediate return: Proposed pull request, then a merged revision if accepted.
- Later read-back: Later installation can consume a changed skill; no automatic reload of an installed copy or task-trace-driven update is specified.
- Delegated visibility: inapplicable — contributor and reviewer are human roles, not runtime workers.
- Selection predicate: A proposed repository contribution; approval before merge is the declared prerequisite.
- Invalidation or expiry: uninspected — no release deactivation or rollback procedure in the guide.
- Activation or effect: Can change the distributed instruction artifact; later host delivery and behavior change are unverified.
- Evidence limits: Contribution policy only, not platform enforcement or a trace of review and rollout.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> All submissions, including submissions by project members, require a pull request and at least one approving review before merging.
> --- `CONTRIBUTING.md`

### Claims

#### RT-CLM-reported-preferences
Label: Reported evaluation preferences

The README reports that blind evaluation judges preferred the research skill's outputs more than 90% of the time on Gemini 4 models, and reports design preferences of 67% against no skill and 75% against popular third-party frontend skills. These are reported whole-skill comparisons, not evidence about an individual tool path or rule, a deployed version or a reproducible benefit from the available sources. SRC-1: `README.md`.

### Evidenced absences

#### RT-ABS-local-dispatch
Label: No shipped local dispatcher

- implementation conclusion status: absent

The full tracked-path query `git ls-tree -r --name-only 6a5e364114af46a31afd64f833a41e3d83271da6` and inspection of `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`, `README.md` and the registered manifest paths show instruction bodies and registration declarations, not a target-local worker launcher, executable budget or review gate, or companion tool script. This is absence at the pinned shipped-artifact boundary, not absence in an enclosing host. SRC-1: `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`, `.codex-plugin/plugin.json`, `README.md`, `CONTRIBUTING.md`.

### Behavioral-authority paths

#### RT-BAP-research-guidance
Label: Research guidance to lead

The host is expected to deliver [RT-OBJ-deep-research](#rt-obj-deep-research) to the lead when activated. Its prose guides decisions for that research task; a second channel carries lead-written track instructions to workers. Force is advisory to the interpreting agents, not tool-level enforcement. Neither precedence nor continued retention after the task is specified. SRC-1: `CONTRIBUTING.md`, `skills/deep-research/SKILL.md`.

#### RT-BAP-design-guidance
Label: Design guidance to coding agent

The host is expected to deliver [RT-OBJ-frontend-design](#rt-obj-frontend-design) on activation. Its design rules and checklist guide task-local edits and corrections as prose. Render results are inputs to critique through external tools, not an executable accept/reject gate. No continued authority after the task is established. SRC-1: `CONTRIBUTING.md`, `skills/gemini-frontend-design/SKILL.md`.

## Annotations

none
