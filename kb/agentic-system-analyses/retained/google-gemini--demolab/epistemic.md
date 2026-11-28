---
type: agentic-system-analyses/types/agentic-system-epistemic-report.md
description: "Gemini DemoLab's prescribed evidence checks, reliance and handoffs at the frozen skill boundary."
run-id: AAS-2026-11-28-demolab-36e18f16e5b5-01
reviewed-boundary: "6a5e364114af46a31afd64f833a41e3d83271da6"
---

# Gemini DemoLab epistemic report

## Source-and-claim boundary

How do DemoLab's two skill files tell agents to acquire, check and rely on evidence, and what does the shipped package actually establish? Scope and sources: see [Boundary and evidence](boundary.md#boundary-and-evidence) and [Source register](boundary.md#source-register). The assessment stops at the handoff to the host. The source classes are doctrine/design and reported operation, not inspected host execution. Warrant claims: see [EPI-CLM-primary-verification](#epi-clm-primary-verification) and [RT-CLM-reported-preferences](runtime.md#rt-clm-reported-preferences).

| Entry point or operation | Frozen coverage | Record or limit |
|---|---|---|
| Plugin/skill install, list and discovery | Direct reads: SRC-1 `README.md`, `.agents/plugins/marketplace.json`, `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `plugin.json`, both skill headers and `CONTRIBUTING.md` | See [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation). The documented CLI and editor commands invoke external clients; discovery metadata is not a model binding or a task-time authority grant. No install/activation trace. |
| Hook, CLI dispatch and registered-tool surface | Direct full-tree listing and manifest reads at the frozen revision; direct skill reads | See [RT-ABS-local-dispatch](runtime.md#rt-abs-local-dispatch). No shipped executable or tool registration makes the skill's named capabilities callable. No in-boundary deterministic text-processing implementation to trace. Host routing, enforcement and cleanup remain outside scope. |
| Research: direct lookup, search, browse, delegation, partial return, verification, citation, artifact write and delivery | Direct full body: SRC-1: `skills/deep-research/SKILL.md` | See [RT-RTE-direct-research](runtime.md#rt-rte-direct-research), [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation) and the research rows below. No paired sources, worker returns, verifier responses and report; prevents judging synthesis fidelity, acceptance or actual cancellation and late-result handling. |
| Design: project and brief, asset choices, code and copy checks, render and correction | Direct full body: SRC-1: `skills/gemini-frontend-design/SKILL.md` | See [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery) and the design rows below. No project diff, copy, measured audit, screenshots or approval history; prevents judging actual compliance, truth of copy and effect of fixes. |
| Contribution and distribution | Direct read: SRC-1: `CONTRIBUTING.md` | See [EPI-RTE-review-submission](#epi-rte-review-submission) and [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution). The guide separately requires a contributor agreement; the technical checklist and approving-review policy do not exhaust contributor eligibility. No review, merge or update trace; prevents attributing later behavior to changed instructions or establishing platform enforcement. |
| Reported preferences | Direct read: SRC-1: `README.md` | See [RT-CLM-reported-preferences](runtime.md#rt-clm-reported-preferences). Missing cases, judge inputs and rubric, individual results and assignment/control details prevent independent reproduction and causal attribution. |
| Host/provider internals, live tools, filesystem and session state | Supplied runtime finding; not inspected, outside boundary | See [RT-CMP-host-model](runtime.md#rt-cmp-host-model). No prescribed parameter update, no exact model pin and endpoint mutability uninspected. No access to learned representations or generated tool outputs; truth-apt provider state not determinable. Host read-back, live permissions and cross-host equivalence are unassessed. |
| Repository ownership, ignore rules and legal terms | Deliberately excluded as in boundary | No conclusion about ownership enforcement, untracked development artifacts or licensing obligations. |

Adverse cases checked against source: the simple-lookup description does not rule out the lead's direct-answer branch after activation; the verifier is conditional, not required for all reports. Cancelling a worker need not revoke evidence already returned. General visual-verification prose does not manufacture screenshot access or an enforcing release stop. No correction to a supplied record is required by these distinctions.

## Epistemic-object inventory

| Object ID | Candidate truth-apt content or none | Claimed role | Evidence source ID and local anchor | Gap/limit |
|---|---|---|---|---|
| [RT-OBJ-plugin-manifests](runtime.md#rt-obj-plugin-manifests) | Package identity, version and discovery declarations; descriptions are task guidance | see [RT-OBJ-plugin-manifests](runtime.md#rt-obj-plugin-manifests) | SRC-1: `.codex-plugin/plugin.json` | Declarations are not evidence that tools were granted or guidance delivered. |
| [RT-OBJ-deep-research](runtime.md#rt-obj-deep-research) | Primarily directives, not topic facts | see [RT-BAP-research-guidance](runtime.md#rt-bap-research-guidance) | SRC-1: `skills/deep-research/SKILL.md` | A prescription to verify is not a verified claim. |
| [RT-OBJ-frontend-design](runtime.md#rt-obj-frontend-design) | Primarily design directives and review criteria, not findings about a candidate site | see [RT-BAP-design-guidance](runtime.md#rt-bap-design-guidance) | SRC-1: `skills/gemini-frontend-design/SKILL.md` | Numeric design criteria do not establish measured compliance. |
| [RT-CMP-host-model](runtime.md#rt-cmp-host-model) | not determinable | see [RT-CMP-host-model](runtime.md#rt-cmp-host-model) | SRC-1: `README.md` | No inspectable distributed-parametric state. |
| [EPI-OBJ-source-material](#epi-obj-source-material) | Source statements and measurements about the requested topic; no individual propositions supplied | Evidence for track claims | SRC-1: `skills/deep-research/SKILL.md` | Original source validity, version and tool extraction fidelity unknown. |
| [EPI-OBJ-track-findings](#epi-obj-track-findings) | Topic-scoped candidate claims, evidence excerpts and unresolved questions | Intermediate handoff to lead | SRC-1: `skills/deep-research/SKILL.md` | No enforced result schema or evidence completeness. |
| [EPI-OBJ-cited-report](#epi-obj-cited-report) | User-scoped factual assertions and any stated unresolved matters | User-facing synthesis | SRC-1: `skills/deep-research/SKILL.md` | No supplied report instance, acceptance trace or later agent read-back. Only the artifact branch prescribes file storage; headless chat persistence is unspecified. |
| [EPI-OBJ-site-code](#epi-obj-site-code) | Inspectable properties of the candidate page; design choices themselves are not propositions | Site to build, audit and edit | SRC-1: `skills/gemini-frontend-design/SKILL.md` | A source-level check does not establish the rendered result. |
| [EPI-OBJ-generated-copy](#epi-obj-generated-copy) | Potential factual claims about the product and its benefits; actual propositions not determinable | Visitor-facing copy and audit input | SRC-1: `skills/gemini-frontend-design/SKILL.md` | Stylistic audit is not a source check for product claims. |
| [EPI-OBJ-rendered-views](#epi-obj-rendered-views) | Evidence of visible layout in sampled views | Pre-delivery inspection input | SRC-1: `skills/gemini-frontend-design/SKILL.md` | Not evidence of all states, viewports, accessibility or user preference. |
| [EPI-OBJ-reviewed-patch](#epi-obj-reviewed-patch) | May change instruction content; propositions of any future patch not determinable | Human-reviewed candidate for distribution | SRC-1: `CONTRIBUTING.md` | No actual proposal, review rationale or merge trace is supplied. |

## Authority-route ledger

The routes below are prescribed, not observed. Installation and maintainer admission are included because they respectively select and change instructions with intended authority over later tasks.

| Route ID | Route function | Architectural status | Object/candidate ID | Content/update relation | Transition or check target | Evaluator/condition and domain | Activation and timing | Possible or observed result | Implemented force | Epistemic authority and scope | Operational authority | Behavioral-authority path | Evidence source ID and local anchor | Claim IDs or none | Mismatch marker or none | Gap/limit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [EPI-RTE-acquire-sources](#epi-rte-acquire-sources) | content transformation | doctrine only | [EPI-OBJ-source-material](#epi-obj-source-material) | truth-apt transformation: acquisition/import | Sources for bounded research tracks | External search/browser returns; lead or worker chooses material within angle, time and scope | Unfamiliar-topic orientation or track search; browser role for full-page need; lead substitutes when no workers | Source or snippet available, missing, or partial | None in artifact; advisory prescription | Source warrant unknown at import; search delivery does not validate original claims | Evidence becomes eligible for worker or lead consideration | Worker or lead via external search/browser result, advisory, current task | SRC-1: `skills/deep-research/SKILL.md` | none | none | Tool output, authentication and snapshot fidelity uninspected. |
| [EPI-RTE-check-primary](#epi-rte-check-primary) | check/evidence production | doctrine only | [EPI-OBJ-track-findings](#epi-obj-track-findings) | no content change | Individual topic claims and key numbers | Researching agent compares to primary sources, not snippets; exact excerpts or raw outputs support key numbers | Before worker return; direct fallback lacks separate worker | Corroboration, contradiction or unresolved gap | None in artifact; advisory prescription | At most case-specific corroboration within the original source's domain; primary does not mean true | Evidence can support a partial return or prompt follow-up | Lead via findings, excerpts and gaps, advisory, current synthesis | SRC-1: `skills/deep-research/SKILL.md` | [EPI-CLM-primary-verification](#epi-clm-primary-verification) | none | No independence guarantee, reconciliation method or operative threshold. |
| [EPI-RTE-select-partials](#epi-rte-select-partials) | operational admission/selection/consumption | doctrine only | [EPI-OBJ-track-findings](#epi-obj-track-findings) | no content change | Track at search budget or stalled after most finish | Worker judges budget exhaustion; lead judges straggling; no executable counter or latency threshold | During gathering | Return verified subset plus gaps, or cancel stalled worker and move on | None in artifact; advisory instructions request stopping or cancellation prescription | No warrant from completion or cancellation | Lets synthesis proceed without a complete set of track results | Lead via partial worker return or host cancellation, advisory policy, current task | SRC-1: `skills/deep-research/SKILL.md` | none | none | Cancellation effectiveness and treatment of late returns are unknown. |
| [EPI-RTE-review-gaps](#epi-rte-review-gaps) | operational admission/selection/consumption | doctrine only | [EPI-OBJ-track-findings](#epi-obj-track-findings) | no content change | Important remaining gaps or a high-stakes/data-heavy report | Lead interprets importance, stakes and data load; no supplied oracle | After reading available track results | One targeted follow-up for important gaps; a fresh verification worker only in the specified class | None in artifact; advisory prescription | Fresh worker identity does not establish independent evidence or correctness | Changes the next search or delegation decision; does not block a report by rule | Lead via findings/gaps and workflow prose, advisory, current task | SRC-1: `skills/deep-research/SKILL.md` | [EPI-CLM-primary-verification](#epi-clm-primary-verification) | none | No verifier prompt, return contract, required finding or veto specified; the preceding stopping record preserves the source passage. |
| [EPI-RTE-synthesize-report](#epi-rte-synthesize-report) | content transformation | doctrine only | [EPI-OBJ-cited-report](#epi-obj-cited-report) | truth-apt transformation: indeterminate | Track evidence or direct evidence to final user-facing assertions | Lead interprets, combines and rewrites evidence; no entailment checker | At synthesis | Cited assertions and unresolved matters | None in artifact; advisory prescription | Citations make a source inspectable, not semantic preservation or entailment | Lets lead construct the task answer | User via report or direct answer, advisory, task delivery | SRC-1: `skills/deep-research/SKILL.md` | [EPI-CLM-primary-verification](#epi-clm-primary-verification) | none | Without paired inputs and output, cannot separate paraphrase, derivation or non-entailed conjecture. |
| [EPI-RTE-disclose-uncertainty](#epi-rte-disclose-uncertainty) | disposition/acceptance | doctrine only | [EPI-OBJ-cited-report](#epi-obj-cited-report) | no content change | Inclusion and reliance on candidate report claims | Lead uses evidence, conflicts and missing data; sources are references, not an independently supplied answer key | Before publication | Include a cited claim, qualify it or expose unresolved conflict or missing data; no prescribed recorded acceptance decision | None in artifact; advisory prescription | Intended reliance is user interpretation of cited research for this request; no validated acceptance criterion for every claim | Lead can withhold unverified material or disclose a gap without stopping delivery | User via report text and Unresolved section, advisory, task delivery | SRC-1: `skills/deep-research/SKILL.md` | [EPI-CLM-primary-verification](#epi-clm-primary-verification) | none | No required claim-by-claim decision, human sign-off, verification veto or later withdrawal protocol. |
| [EPI-RTE-store-report](#epi-rte-store-report) | retention | doctrine only | [EPI-OBJ-cited-report](#epi-obj-cited-report) | no content change | Write the full report to the session artifact directory | The lead uses the host session Artifact Directory Path on the artifact branch | At synthesis when the session path is available and used | Final report file | None in artifact; advisory prescription | Adds no warrant | Places the full report at the session path; see [EPI-RTE-point-to-artifact](#epi-rte-point-to-artifact) for delivery | Lead via host file write, advisory prescription, storage horizon unspecified | SRC-1: `skills/deep-research/SKILL.md` | none | none | No observed write or specified durability, later agent load, or general missing-path policy. |
| [EPI-RTE-point-to-artifact](#epi-rte-point-to-artifact) | operational admission/selection/consumption | doctrine only | [EPI-OBJ-cited-report](#epi-obj-cited-report) | no content change | Deliver access information for the written report | The lead keeps chat to a short pointer and key decisions | When writing the artifact using the available session path | Chat pointer and key decisions, not the full report | None in artifact; advisory prescription | Adds no warrant | Directs the user to the file for the full evidence | User via chat pointer to a separate file, advisory, current task | SRC-1: `skills/deep-research/SKILL.md` | none | none | No observed delivery, user access or host chat persistence. |
| [EPI-RTE-reply-headless](#epi-rte-reply-headless) | operational admission/selection/consumption | doctrine only | [EPI-OBJ-cited-report](#epi-obj-cited-report) | no content change | Deliver the synthesized answer itself | The lead replies directly in a headless run | At synthesis in a headless run | Direct chat reply with the full answer, not a pointer | None in artifact; advisory prescription | Adds no warrant | Delivers the answer without a prescribed artifact write | User via direct host reply, advisory, current task | SRC-1: `skills/deep-research/SKILL.md` | none | none | No reply retention mechanism prescribed; host chat persistence uninspected. This branch does not settle every non-headless missing-path case. |
| [EPI-RTE-audit-code](#epi-rte-audit-code) | check/evidence production | doctrine only | [EPI-OBJ-site-code](#epi-obj-site-code) | no content change | Candidate code and layout against pre-delivery checklist | Coding agent judges brief fit and inspects format, typography, decorative UI and explicit CSS transition/reduced-motion rules | Before finishing, also when no screenshot tools | Possible compliance judgments or issues | None in artifact; advisory prescription | Only inspected properties in the project; prose checklist is not proof of WCAG compliance | Findings can guide current edits | Coding agent via checklist and candidate code, advisory, current build | SRC-1: `skills/gemini-frontend-design/SKILL.md` | none | none | No executable validator or evidence of measurements; numeric criteria are not an oracle for overall design. |
| [EPI-RTE-audit-copy](#epi-rte-audit-copy) | check/evidence production | doctrine only | [EPI-OBJ-generated-copy](#epi-obj-generated-copy) | no content change | Generated headlines and copy in candidate site | Coding agent inspects directness, benefits, punctuation and markup; preserve user-supplied text | Before finishing | Stylistic/format issues, not verified product facts | None in artifact; advisory prescription | Only compliance with checked writing rules; no warrant about actual capability claims | Can prompt copy edits without authenticating factual content | Coding agent via code/copy checklist, advisory, current build | SRC-1: `skills/gemini-frontend-design/SKILL.md` | none | none | No concrete copy, source comparison or facts evaluator. |
| [EPI-RTE-capture-views](#epi-rte-capture-views) | check/evidence production | doctrine only | [EPI-OBJ-rendered-views](#epi-obj-rendered-views) | no content change | What the served page displays at requested views | Host browser/screenshot tools produce visual evidence, not a correctness decision | When tools are available, after build; desktop opening and scrolled, mobile 390×844 | Screenshots or no prescribed concrete capture in the no-tool case | None in artifact; advisory prescription | Evidence only of sampled render under the actual environment | Available views supply evidence for visual inspection | Coding agent via screenshots, advisory, current build | SRC-1: `skills/gemini-frontend-design/SKILL.md` | none | none | No measurement, runtime trace or substitute concrete visual procedure specified. |
| [EPI-RTE-critique-views](#epi-rte-critique-views) | check/evidence production | doctrine only | [EPI-OBJ-rendered-views](#epi-obj-rendered-views) | no content change | Navigation, collisions, overflow, typography and aesthetic continuity in sampled renders | Coding agent interprets screenshots against visual criteria; no expected output page | Before completion, concrete screenshot procedure conditional on tools | Observed-in-principle defects, or no defect noticed in sampled views | None in artifact; advisory prescription | Sample-limited judgments; animation behavior and accessibility need different evidence | Raises issues for the edit pass | Coding agent via visual inspection, advisory, current build | SRC-1: `skills/gemini-frontend-design/SKILL.md` | none | none | No evidence a full state space, contrast computation or post-fix repeat was checked. |
| [EPI-RTE-apply-fixes](#epi-rte-apply-fixes) | disposition/acceptance | doctrine only | [EPI-OBJ-site-code](#epi-obj-site-code) | non-truth-apt policy/content update: revise project implementation or presentation, not skill policy | Detected design defects in the current brief | Coding agent proposes and decides corrections; brief and checklist supply guidance; no user veto specified at this step | After review, one focused visual fix pass | Apply fixes, or leave as built if none identified | None in artifact; advisory prescription | No recorded acceptance for site truth or comprehensive compliance; intended use is delivery against brief | Changes project files for the current task, not installed instructions | Coding agent applies file edits via host tools, advisory decision rule, project horizon | SRC-1: `skills/gemini-frontend-design/SKILL.md` | none | none | No mandatory recheck, rollback, approval or deployment gate; persistence depends on project storage. |
| [EPI-RTE-review-submission](#epi-rte-review-submission) | check/evidence production | doctrine only | [EPI-OBJ-reviewed-patch](#epi-obj-reviewed-patch) | no content change | Repository submission against contribution requirements | Contributor checks copyright header, public APIs, secrets and internal references; no executable check established | Before opening pull request | Issues to correct or submission judged ready | None in artifact; advisory prescription | Readiness against checklist only; no research-claim evaluator | May change or defer proposed patch before review | Contributor via contribution guide and patch, advisory, submission | SRC-1: `CONTRIBUTING.md` | none | none | Reviewer's own detailed checking and actual enforcement are not specified. |
| [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation) | operational admission/selection/consumption | doctrine only | [RT-OBJ-plugin-manifests](runtime.md#rt-obj-plugin-manifests) | no content change | Selection of package and task guidance | User and host/installer; see [RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation) | Setup, followed by possible activation | Guidance available, not necessarily selected | No in-boundary gate | No truth license | Intended availability of guidance | External installer via registration, then agent via activation, advisory task guidance | SRC-1: `.codex-plugin/plugin.json` | none | none | No activation or removal evidence. |
| [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution) | disposition/acceptance | doctrine only | [EPI-OBJ-reviewed-patch](#epi-obj-reviewed-patch) | non-truth-apt policy/content update: replace or add distributed task instructions | Patch readiness for repository merge | Human approving review, not a truth oracle; see [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution) | After proposal and before merge | Approval or withheld approval | Declared prerequisite, no inspected gate | Permission to merge under project policy, not truth of revised guidance | Can block merge under the policy; merged instruction may reach later installs | Maintainer via pull request review, policy prerequisite; later agent via separately installed prose, advisory | SRC-1: `CONTRIBUTING.md` | none | none | No release, rollback or observed review decision. |

 
## System-claim versus route comparison

| Claim ID | Claimed operation or warrant | Source, layer | Doctrine/design support | Implemented routes | Observed-run support | Causal support and design limits | Supported conclusion | Mismatch/unknown |
|---|---|---|---|---|---|---|---|---|
| [EPI-CLM-primary-verification](#epi-clm-primary-verification) | Verify primary sources and synthesize cited reports | SRC-1: `README.md` (doctrine/design) | See [EPI-RTE-check-primary](#epi-rte-check-primary), [EPI-RTE-review-gaps](#epi-rte-review-gaps), [EPI-RTE-synthesize-report](#epi-rte-synthesize-report) | none shipped; host execution external | none | No trace pairs or controlled component contrast | A primary-source checking prescription for worker claims, with a distinct conditional verifier path | Does not license universal verification, separate worker operation on all requests or correctness of synthesis. |
| [RT-CLM-reported-preferences](runtime.md#rt-clm-reported-preferences) | Research preference on Gemini 4; design preference against no skill and third-party skills | SRC-1: `README.md` (reported operation) | See [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation) and [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery) for the different prescribed paths | no shipped benchmark or scorer | attributed counts/preferences only, no inspectable runs | Whole-skill contrasts at most; research baseline unspecified; protocol, assignment and sampling unknown; no component intervention | Reported output preferences, not a fact-check accuracy or accessibility result | Effect size, reproducibility and which instructions contributed remain unknown. |

## Bounded conclusion

- **Research:** The lead/worker prescription imports external material with unknown source warrant. It asks workers to compare individual claims with primary sources, bring back evidence for key numbers, and reveal gaps; the lead can continue on partial evidence, commission limited follow-up or disclose conflict. See [EPI-RTE-acquire-sources](#epi-rte-acquire-sources), [EPI-RTE-check-primary](#epi-rte-check-primary), [EPI-RTE-select-partials](#epi-rte-select-partials) and [EPI-RTE-disclose-uncertainty](#epi-rte-disclose-uncertainty). These are advisory task-local decisions. Primary corroboration is not blanket acceptance, and a fresh worker has no specified verdict or veto.
- **Research output:** The cited report is intended for the user's current question. Its synthesis relation is indeterminate without paired evidence and conclusions; neither warranted derivation nor accepted ampliative conjecture is demonstrated. See [EPI-RTE-synthesize-report](#epi-rte-synthesize-report). When the session artifact path is available and used, the lead writes the report there and sends a short pointer and key decisions in chat. In headless runs the lead instead replies directly, with no retention mechanism specified. See [EPI-RTE-store-report](#epi-rte-store-report), [EPI-RTE-point-to-artifact](#epi-rte-point-to-artifact), [EPI-RTE-reply-headless](#epi-rte-reply-headless). Neither branch establishes later agent read-back, lifecycle integration or a claim withdrawal mechanism.
- **Design:** The code and copy audit checks task criteria. Captures give the agent different evidence: the appearance of a served candidate in particular views. The agent is told to fix detected issues, not to certify every viewport or fact in generated copy. This changes the work product and leaves no specified recorded acceptance or mandatory post-fix test. See [EPI-RTE-audit-code](#epi-rte-audit-code), [EPI-RTE-audit-copy](#epi-rte-audit-copy), [EPI-RTE-critique-views](#epi-rte-critique-views) and [EPI-RTE-apply-fixes](#epi-rte-apply-fixes).
- **Later behavior:** Scope, budget, stakes and tool availability can change the lead's workflow choices under unchanged guidance. Human-approved contributions can change what a later installer makes available. Neither is evidence of autonomous skill revision. Task-local critique of a site is not evidence of reflection on the skill's own operation. The shipped paths do not establish trace-fed learning, exercised self-improvement, or a criticism-driven theory revision loop; external model behavior and realized benefit remain unassessed. See [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution), [RT-CMP-host-model](runtime.md#rt-cmp-host-model) and [RT-CLM-reported-preferences](runtime.md#rt-clm-reported-preferences).

## Shared records

### Operative objects

#### EPI-OBJ-source-material
Label: Search and browser source material

Natural-language source text and potentially structured raw outputs supplied through external search or browser tools; storage unspecified. Distinct from the instruction body; input sought by [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation) and [RT-RTE-direct-research](runtime.md#rt-rte-direct-research). SRC-1: `skills/deep-research/SKILL.md`.

#### EPI-OBJ-track-findings
Label: Track findings and gaps

Natural-language findings with exact quotations or raw outputs for key numbers; external task-return channel, no prescribed durable store. Output part of [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation); distinct from source material and the final report. SRC-1: `skills/deep-research/SKILL.md`.

#### EPI-OBJ-cited-report
Label: Cited report or answer

Natural-language text with links. On the artifact branch the report is stored in the host session directory; a separate chat message carries only the pointer and key decisions. In headless runs chat carries the answer itself; host retention is unspecified. Terminal output part of [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation); [RT-RTE-direct-research](runtime.md#rt-rte-direct-research) can also return an answer. SRC-1: `skills/deep-research/SKILL.md`.

#### EPI-OBJ-site-code
Label: Project code and layout

Symbolic HTML, CSS and JS, plus possible project assets in a host-managed filesystem. Product part of [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery), not the instruction body. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

#### EPI-OBJ-generated-copy
Label: Generated site copy

Natural-language copy in HTML or JS in the project. A separately checked part of [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery), not runtime guidance. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

#### EPI-OBJ-rendered-views
Label: Rendered screenshots

Image captures of host-served page; storage and persistence unspecified. Evidence-producing part of [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery); not the source audit. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

#### EPI-OBJ-reviewed-patch
Label: Proposed contribution

Mixed Markdown guidance and symbolic metadata in a Git patch or pull request. Candidate in [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution); not the already shipped instruction bodies. SRC-1: `CONTRIBUTING.md`.

### Routes

#### EPI-RTE-acquire-sources
Label: Search and full-page intake

Spans [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation) and [RT-RTE-direct-research](runtime.md#rt-rte-direct-research); this is source intake, not dispatch or publication.
External search/browser returns; lead or worker chooses material within angle, time and scope. Unfamiliar-topic orientation or track search; browser role for full-page need; lead substitutes when no workers. Source or snippet available, missing, or partial. Worker or lead via external search/browser result, advisory, current task. SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: Source or snippet available, missing, or partial.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: Browser and research roles receive track scope; exact host result visibility is uninspected..
- Selection predicate: Unfamiliar-topic orientation or track search; browser role for full-page need; lead substitutes when no workers.
- Invalidation or expiry: No retained-claim invalidation specified; bounded to the stated task or submission.
- Activation or effect: Evidence becomes eligible for worker or lead consideration.
- Evidence limits: Tool output, authentication and snapshot fidelity uninspected.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected


#### EPI-RTE-check-primary
Label: Primary-source check

Part of: [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

Material subroute with its own consumer or decision. 
Researching agent compares to primary sources, not snippets; exact excerpts or raw outputs support key numbers. Before worker return; direct fallback lacks separate worker. Corroboration, contradiction or unresolved gap. Lead via findings, excerpts and gaps, advisory, current synthesis. SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: Corroboration, contradiction or unresolved gap.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: Prescribed track-specific inputs only; inheritance, verifier context and host visibility are uninspected.
- Selection predicate: Before worker return; direct fallback lacks separate worker.
- Invalidation or expiry: No retained-claim invalidation specified; bounded to the stated task or submission.
- Activation or effect: Evidence can support a partial return or prompt follow-up.
- Evidence limits: No independence guarantee, reconciliation method or operative threshold.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> 3. Keep evidence primary: tell subagents to verify claims against primary sources rather than search snippets, include exact quotes or raw outputs for key numbers, and return partial verified findings plus remaining gaps when they hit their search budget instead of looping.
> --- `skills/deep-research/SKILL.md`

#### EPI-RTE-select-partials
Label: Worker stopping and partial return

Part of: [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

Material subroute with its own consumer or decision. 
Worker judges budget exhaustion; lead judges straggling; no executable counter or latency threshold. During gathering. Return verified subset plus gaps, or cancel stalled worker and move on. Lead via partial worker return or host cancellation, advisory policy, current task. SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: Return verified subset plus gaps, or cancel stalled worker and move on.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: Prescribed track-specific inputs only; inheritance, verifier context and host visibility are uninspected.
- Selection predicate: During gathering.
- Invalidation or expiry: Requested cancellation withdraws further work, not a stored claim..
- Activation or effect: Lets synthesis proceed without a complete set of track results.
- Evidence limits: Cancellation effectiveness and treatment of late returns are unknown.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> 4. Resolve gaps and avoid straggler stalls: read findings as they arrive. If most subagents finish and one track stalls, cancel the stalled worker and move on. Run one targeted follow-up pass only if important gaps remain, and spawn a fresh verification subagent only for high-stakes or data-heavy reports.
> --- `skills/deep-research/SKILL.md`

#### EPI-RTE-review-gaps
Label: Gap follow-up and verifier selection

Part of: [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

Material subroute with its own consumer or decision. 
Lead interprets importance, stakes and data load; no supplied oracle. After reading available track results. One targeted follow-up for important gaps; a fresh verification worker only in the specified class. Lead via findings/gaps and workflow prose, advisory, current task. SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: One targeted follow-up for important gaps; a fresh verification worker only in the specified class.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: Prescribed track-specific inputs only; inheritance, verifier context and host visibility are uninspected.
- Selection predicate: After reading available track results.
- Invalidation or expiry: No retained-claim invalidation specified; bounded to the stated task or submission.
- Activation or effect: Changes the next search or delegation decision; does not block a report by rule.
- Evidence limits: No verifier prompt, return contract, required finding or veto specified; the preceding stopping record preserves the source passage.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected


#### EPI-RTE-synthesize-report
Label: Evidence-to-report synthesis

Part of: [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

Material subroute with its own consumer or decision. 
Lead interprets, combines and rewrites evidence; no entailment checker. At synthesis. Cited assertions and unresolved matters. User via report or direct answer, advisory, task delivery. SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: Cited assertions and unresolved matters.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: Prescribed track-specific inputs only; inheritance, verifier context and host visibility are uninspected.
- Selection predicate: At synthesis.
- Invalidation or expiry: No retained-claim invalidation specified; bounded to the stated task or submission.
- Activation or effect: Lets lead construct the task answer.
- Evidence limits: Without paired inputs and output, cannot separate paraphrase, derivation or non-entailed conjecture.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> 5. Synthesize: write the final report to the session Artifact Directory Path when available, or reply directly in headless runs, using Simplified Technical English, inline clickable citations, a 2-sentence top-line summary, and a brief Unresolved section whenever sources conflict or data is missing. When writing an artifact, keep chat output to a short pointer and key decisions.
> --- `skills/deep-research/SKILL.md`

#### EPI-RTE-disclose-uncertainty
Label: Report disposition and disclosure

Part of: [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

Material subroute with its own consumer or decision. 
Lead uses evidence, conflicts and missing data; sources are references, not an independently supplied answer key. Before publication. Include a cited claim, qualify it or expose unresolved conflict or missing data; no prescribed recorded acceptance decision. User via report text and Unresolved section, advisory, task delivery. SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: Include a cited claim, qualify it or expose unresolved conflict or missing data; no prescribed recorded acceptance decision.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: Prescribed track-specific inputs only; inheritance, verifier context and host visibility are uninspected.
- Selection predicate: Before publication.
- Invalidation or expiry: No retained-claim invalidation specified; bounded to the stated task or submission.
- Activation or effect: Lead can withhold unverified material or disclose a gap without stopping delivery.
- Evidence limits: No required claim-by-claim decision, human sign-off, verification veto or later withdrawal protocol.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected


#### EPI-RTE-store-report
Label: Session report write

Part of: [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

The lead uses the host session Artifact Directory Path on the artifact branch. Lead via host file write, advisory prescription, storage horizon unspecified. Distinct from [EPI-RTE-point-to-artifact](#epi-rte-point-to-artifact) and [EPI-RTE-reply-headless](#epi-rte-reply-headless). See the synthesis clause in [EPI-RTE-synthesize-report](#epi-rte-synthesize-report). SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: Final report file.
- Later read-back: No later agent load prescribed; user access through the pointer is delivery, not read-back.
- Delegated visibility: inapplicable — this step is assigned to the lead, with no worker handoff.
- Selection predicate: At synthesis when the session path is available and used.
- Invalidation or expiry: No expiry or withdrawal policy is prescribed for this result.
- Activation or effect: Places the full report at the session path; see [EPI-RTE-point-to-artifact](#epi-rte-point-to-artifact) for delivery.
- Evidence limits: No observed write or specified durability, later agent load, or general missing-path policy.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected


#### EPI-RTE-point-to-artifact
Label: Artifact pointer delivery

Part of: [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

The lead keeps chat to a short pointer and key decisions. User via chat pointer to a separate file, advisory, current task. Distinct from [EPI-RTE-store-report](#epi-rte-store-report) and [EPI-RTE-reply-headless](#epi-rte-reply-headless). See the synthesis clause in [EPI-RTE-synthesize-report](#epi-rte-synthesize-report). SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: Chat pointer and key decisions, not the full report.
- Later read-back: inapplicable — the pointer is for user delivery, with no prescribed retention or later agent load.
- Delegated visibility: inapplicable — this step is assigned to the lead, with no worker handoff.
- Selection predicate: When writing the artifact using the available session path.
- Invalidation or expiry: No expiry or withdrawal policy is prescribed for this result.
- Activation or effect: Directs the user to the file for the full evidence.
- Evidence limits: No observed delivery, user access or host chat persistence.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected


#### EPI-RTE-reply-headless
Label: Direct headless delivery

Part of: [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

The lead replies directly in a headless run. User via direct host reply, advisory, current task. Distinct from [EPI-RTE-store-report](#epi-rte-store-report) and [EPI-RTE-point-to-artifact](#epi-rte-point-to-artifact). See the synthesis clause in [EPI-RTE-synthesize-report](#epi-rte-synthesize-report). SRC-1: `skills/deep-research/SKILL.md`.

- Immediate return: Direct chat reply with the full answer, not a pointer.
- Later read-back: inapplicable — no retention or later agent load is prescribed for the reply.
- Delegated visibility: inapplicable — this step is assigned to the lead, with no worker handoff.
- Selection predicate: At synthesis in a headless run.
- Invalidation or expiry: No expiry or withdrawal policy is prescribed for this result.
- Activation or effect: Delivers the answer without a prescribed artifact write.
- Evidence limits: No reply retention mechanism prescribed; host chat persistence uninspected. This branch does not settle every non-headless missing-path case.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected


#### EPI-RTE-audit-code
Label: Code and layout audit

Part of: [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery)

Material subroute with its own consumer or decision. 
Coding agent judges brief fit and inspects format, typography, decorative UI and explicit CSS transition/reduced-motion rules. Before finishing, also when no screenshot tools. Possible compliance judgments or issues. Coding agent via checklist and candidate code, advisory, current build. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

- Immediate return: Possible compliance judgments or issues.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: inapplicable — no delegated agent specified.
- Selection predicate: Before finishing, also when no screenshot tools.
- Invalidation or expiry: No retained-claim invalidation specified; bounded to the stated task or submission.
- Activation or effect: Findings can guide current edits.
- Evidence limits: No executable validator or evidence of measurements; numeric criteria are not an oracle for overall design.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> 1.  **Audit your code and copy against every item before finishing**:
> --- `skills/gemini-frontend-design/SKILL.md`

#### EPI-RTE-audit-copy
Label: Copy audit

Part of: [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery)

Material subroute with its own consumer or decision. 
Coding agent inspects directness, benefits, punctuation and markup; preserve user-supplied text. Before finishing. Stylistic/format issues, not verified product facts. Coding agent via code/copy checklist, advisory, current build. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

- Immediate return: Stylistic/format issues, not verified product facts.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: inapplicable — no delegated agent specified.
- Selection predicate: Before finishing.
- Invalidation or expiry: No retained-claim invalidation specified; bounded to the stated task or submission.
- Activation or effect: Can prompt copy edits without authenticating factual content.
- Evidence limits: No concrete copy, source comparison or facts evaluator.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> keep headlines whole without `<br><em>` italic splits, and avoid em-dashes
> or spaced en-dashes in generated copy (always preserve user-supplied text
> verbatim).
> --- `skills/gemini-frontend-design/SKILL.md`

#### EPI-RTE-capture-views
Label: Sampled render evidence

Part of: [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery)

Material subroute with its own consumer or decision. Capture clause quoted in [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery).
Host browser/screenshot tools produce visual evidence, not a correctness decision. When tools are available, after build; desktop opening and scrolled, mobile 390×844. Screenshots or no prescribed concrete capture in the no-tool case. Coding agent via screenshots, advisory, current build. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

- Immediate return: Screenshots or no prescribed concrete capture in the no-tool case.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: inapplicable — no delegated agent specified.
- Selection predicate: When tools are available, after build; desktop opening and scrolled, mobile 390×844.
- Invalidation or expiry: No retained-claim invalidation specified; bounded to the stated task or submission.
- Activation or effect: Available views supply evidence for visual inspection.
- Evidence limits: No measurement, runtime trace or substitute concrete visual procedure specified.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected


#### EPI-RTE-critique-views
Label: Rendered layout critique

Part of: [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery)

Material subroute with its own consumer or decision. 
Coding agent interprets screenshots against visual criteria; no expected output page. Before completion, concrete screenshot procedure conditional on tools. Observed-in-principle defects, or no defect noticed in sampled views. Coding agent via visual inspection, advisory, current build. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

- Immediate return: Observed-in-principle defects, or no defect noticed in sampled views.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: inapplicable — no delegated agent specified.
- Selection predicate: Before completion, concrete screenshot procedure conditional on tools.
- Invalidation or expiry: No retained-claim invalidation specified; bounded to the stated task or submission.
- Activation or effect: Raises issues for the edit pass.
- Evidence limits: No evidence a full state space, contrast computation or post-fix repeat was checked.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> Verify single-line desktop navigation, clean scrolled header separation,
> zero text/visual collisions, sustained visual ambition and 3-size body
> hierarchy all the way to the footer, and zero horizontal overflow or
> clipped display words on desktop and mobile. Apply any fixes in a single
> focused pass.
> --- `skills/gemini-frontend-design/SKILL.md`

#### EPI-RTE-apply-fixes
Label: Task-local correction

Part of: [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery)

Material subroute with its own consumer or decision. 
Coding agent proposes and decides corrections; brief and checklist supply guidance; no user veto specified at this step. After review, one focused visual fix pass. Apply fixes, or leave as built if none identified. Coding agent applies file edits via host tools, advisory decision rule, project horizon. SRC-1: `skills/gemini-frontend-design/SKILL.md`.

- Immediate return: Apply fixes, or leave as built if none identified.
- Later read-back: inapplicable — no prescribed later agent loading of completed work..
- Delegated visibility: inapplicable — no delegated agent specified.
- Selection predicate: After review, one focused visual fix pass.
- Invalidation or expiry: Fixes can replace project content; no rollback prescribed..
- Activation or effect: Changes project files for the current task, not installed instructions.
- Evidence limits: No mandatory recheck, rollback, approval or deployment gate; persistence depends on project storage.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected


#### EPI-RTE-review-submission
Label: Contribution checklist review

Part of: [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution)

Material subroute with its own consumer or decision. 
Contributor checks copyright header, public APIs, secrets and internal references; no executable check established. Before opening pull request. Issues to correct or submission judged ready. Contributor via contribution guide and patch, advisory, submission. SRC-1: `CONTRIBUTING.md`.

- Immediate return: Issues to correct or submission judged ready.
- Later read-back: inapplicable — current-task material with no prescribed later agent load.
- Delegated visibility: inapplicable — no delegated agent specified.
- Selection predicate: Before opening pull request.
- Invalidation or expiry: No retained-claim invalidation specified; bounded to the stated task or submission.
- Activation or effect: May change or defer proposed patch before review.
- Evidence limits: This is the pre-PR technical checklist, not the separate contributor agreement requirement. Reviewer's own detailed checking and actual enforcement are not specified.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

> Before opening a pull request, verify that your submission meets these requirements:
> --- `CONTRIBUTING.md`

> 2. **Public APIs Only**: Use only publicly available Gemini APIs and services.
> 3. **No Secrets or Credentials**: Never commit API keys, `.env` files, or credentials.
> --- `CONTRIBUTING.md`


### Claims

#### EPI-CLM-primary-verification
Label: Primary-source verification and cited synthesis

SRC-1: `README.md` describes the research skill as verifying primary sources and synthesizing cited reports. This concerns the requested workflow, distinct from the comparative preference outcome in [RT-CLM-reported-preferences](runtime.md#rt-clm-reported-preferences). The prescribed checks are scoped by [EPI-RTE-check-primary](#epi-rte-check-primary) and [EPI-RTE-review-gaps](#epi-rte-review-gaps).

> Conduct deep, multi-agent research on complex topics by spawning parallel subagents that independently search, verify primary sources, and synthesize cited reports.
> --- `README.md`

The separate preference claim in [RT-CLM-reported-preferences](runtime.md#rt-clm-reported-preferences) is supported as reported operation by:

> topics, verify primary sources, and synthesize cited reports. Tested across
> hundreds of blind evaluations with Gemini 4 models, judges preferred the
> output generated with this skill more than 90% of the time.
> --- `README.md`

> Our evaluations found that users prefer frontend designs
> generated with this skill over frontend designs with no skills 67% of the
> time, and 75% of the time against popular third-party frontend design skills.
> --- `README.md`

