---
type: "agentic-system-analyses/types/agentic-system-memory-profile.md"
description: "Gemini DemoLab memory profile: afforded project convention reuse, token authoring, and bounded trace-learning coverage."
run-id: "AAS-2026-11-28-demolab-36e18f16e5b5-01"
source-identity: "https://github.com/google-gemini/demolab"
reviewed-boundary: "6a5e364114af46a31afd64f833a41e3d83271da6"
memory-comparison:
  version: 2
  scope: "The shipped skills at the host handoff. Includes afforded reuse of framework code and design tokens in a supplied project, fresh-project token definition as a route into that reusable state, and possible trace-informed changes to those conventions. Assesses whether the shipped artifact turns research or design experience into later skill guidance, without counting static skill bodies or discovery metadata as memory. Excludes current-task worker and verifier handoffs, transient render and capture state, report and chat delivery, other work products without a later reuse path, and external host or provider session state, checkpoints, caches and weights."
  axes:
    storage_substrate:
      assessment: "known"
      units:
        - scope: "Existing project framework code and design tokens used as conventions on a design task"
          assessment: "known"
          findings:
            - value: "files"
              basis: "afforded"
              records: ["memory.md#mem-obj-project-code"]
              note: "The coding agent can use conventions stored in the supplied codebase."
          records: ["memory.md#mem-obj-project-code"]
          note: "Project files carry both parts, including newly defined tokens if the project is supplied again."
      records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery"]
      note: "The afforded reuse path takes its conventions from project files; this is not a profile of the host filesystem or session storage."
    representational_form:
      assessment: "known"
      units:
        - scope: "Existing framework code"
          assessment: "known"
          findings:
            - value: "symbolic"
              basis: "afforded"
              records: ["memory.md#mem-obj-project-code"]
              note: "The coding agent reads framework conventions from code that the build or browser interprets under fixed rules."
          records: ["memory.md#mem-obj-project-code"]
          note: "The framework is project code, with fixed semantics at the project consumer."
        - scope: "Existing design tokens"
          assessment: "known"
          findings:
            - value: "symbolic"
              basis: "afforded"
              records: ["memory.md#mem-obj-project-code"]
              note: "Tokens encode project design settings, not standing natural-language directions."
          records: ["memory.md#mem-obj-project-code"]
          note: "Tokens are localized values read as conventions and applied by project code."
      records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery"]
      note: "The retained parts on this reuse path are code and tokens, including fresh-project tokens when later presented as existing conventions. The records do not establish reuse of copy or visual output as conventions."
    lineage:
      assessment: "partial"
      units:
        - scope: "Inherited framework code and design tokens in a supplied project"
          assessment: "not-determinable"
          findings: []
          records: ["memory.md#mem-obj-project-code"]
          note: "The origin of conventions already present on task entry is not recorded; reuse does not identify who produced them or whether they came from prior task traces."
        - scope: "Design tokens defined for a fresh project under the design skill"
          assessment: "known"
          findings:
            - value: "authored"
              basis: "afforded"
              records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery"]
              note: "The skill directs the coding agent to define theme tokens when starting fresh. These are authored project settings that can serve as existing conventions if the project is supplied again."
          records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery"]
          note: "The fresh-project instruction identifies how new tokens are produced; no actual later reuse is recorded."
        - scope: "Derivation of later-reused conventions through render-informed fixes"
          assessment: "not-determinable"
          findings: []
          records: ["memory.md#mem-obj-project-code", "epistemic.md#epi-rte-apply-fixes"]
          note: "The fix pass changes the project, but the records do not identify a later-reused convention derived from it."
      records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery", "epistemic.md#epi-rte-apply-fixes"]
      note: "Fresh token definition supplies a known derivation path without resolving inherited conventions or whether render-informed fixes produce conventions consumed later."
    behavioral_authority:
      assessment: "known"
      units:
        - scope: "Existing project framework code and design tokens used as conventions on a design task"
          assessment: "known"
          findings:
            - value: "knowledge"
              basis: "afforded"
              records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery"]
              note: "The code and token values inform the coding agent's choices for this project; they supply reference context rather than a separate standing instruction body."
          records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery"]
          note: "The coding agent is told to consult and respect the existing framework and tokens when designing."
      records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery"]
      note: "The documented reuse gives existing project conventions contextual force at the coding agent, not an enforcement or validation gate."
    write_agency:
      assessment: "partial"
      units:
        - scope: "Original admission of inherited framework code and design tokens"
          assessment: "not-determinable"
          findings: []
          records: ["memory.md#mem-obj-project-code"]
          note: "The records do not identify who supplied or approved the conventions already present in the project."
        - scope: "Admission of newly defined tokens in a fresh project"
          assessment: "known"
          findings:
            - value: "automatic"
              basis: "afforded"
              records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery"]
              note: "The coding agent defines the tokens and applies project edits through host tools without a prescribed human decision on each retained change. The user's brief initiates the work, not per-content approval."
          records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery"]
          note: "This classifies the prescribed agent admission on the fresh-project path, not observed writes or an external host's approval policy."
        - scope: "Admission of later-reused convention changes through render-informed fixes"
          assessment: "not-determinable"
          findings: []
          records: ["memory.md#mem-obj-project-code", "epistemic.md#epi-rte-apply-fixes"]
          note: "The coding agent applies current-task fixes, but the records do not establish that those writes admit any changed conventions on the later reuse path."
      records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery", "epistemic.md#epi-rte-apply-fixes"]
      note: "Fresh token admission is classifiable; initial admission of inherited conventions is not. It also remains unresolved whether a render-informed fix admits a change to a convention on the later reuse path."
    curation_operations:
      assessment: "not-determinable"
      units:
        - scope: "Maintenance of existing framework and token conventions"
          assessment: "not-determinable"
          findings: []
          records: ["memory.md#mem-obj-project-code", "epistemic.md#epi-rte-apply-fixes"]
          note: "A focused fix changes the current work product. The records do not show which retained conventions are revised, withdrawn, or otherwise curated for later consumption."
      records: ["memory.md#mem-obj-project-code", "epistemic.md#epi-rte-apply-fixes", "memory.md#mem-abs-local-trace-admission"]
      note: "The records describe reuse of existing conventions and task-local fixes, not an established transformation that maintains the retained conventions for later use."
    read_back_direction:
      assessment: "known"
      units:
        - scope: "Coding agent consultation of existing project conventions"
          assessment: "known"
          findings:
            - value: "pull"
              basis: "afforded"
              records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery"]
              note: "The agent consults the supplied project to obtain its existing conventions for the design task."
          records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery", "runtime.md#rt-abs-local-dispatch"]
          note: "The documented design path directs the agent to look to the existing codebase for the framework and tokens, not a separate memory injector."
      records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery", "runtime.md#rt-abs-local-dispatch"]
      note: "The scoped affordance is consultation of an existing codebase on request by the coding agent. No shipped independent selector supplies these retained conventions; host-managed context supply is outside the frozen boundary."
    read_back_signal:
      assessment: "inapplicable"
      units:
        - scope: "Selection of existing conventions from the supplied project"
          assessment: "inapplicable"
          findings: []
          records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery", "runtime.md#rt-abs-local-dispatch"]
          note: "There is no in-boundary push operation on this route whose selector could be classified."
      records: ["memory.md#mem-obj-project-code", "runtime.md#rt-rte-frontend-delivery", "runtime.md#rt-abs-local-dispatch"]
      note: "The assessed design reuse path is pull-only within the shipped boundary. External host selection and static skill discovery are not push routes on this memory inventory."
    trace_learning:
      assessment: "partial"
      units:
        - scope: "Shipped research and design feedback into subsequent skill guidance"
          assessment: "known"
          findings:
            - value: "no"
              basis: "wired"
              records: ["memory.md#mem-abs-local-trace-admission", "runtime.md#rt-rte-skill-contribution"]
              note: "The bounded source search finds no shipped automatic path from task traces to subsequent skill guidance. Human-reviewed contribution is the documented route to changing shipped guidance."
          records: ["memory.md#mem-abs-local-trace-admission", "runtime.md#rt-rte-skill-contribution"]
          note: "The negative covers updates to skill guidance, not updates to project conventions."
        - scope: "Render-informed project fixes that could change conventions used in a later design task"
          assessment: "not-determinable"
          findings: []
          records: ["memory.md#mem-obj-rendered-screenshots", "epistemic.md#epi-rte-apply-fixes", "memory.md#mem-obj-project-code"]
          note: "The agent is told to inspect captures and apply fixes, and later tasks can consult existing conventions. The records do not connect a capture-informed edit to retained framework code or tokens that a later task would consult. The potential learned output is a changed convention, not a saved screenshot or critique."
      records: ["memory.md#mem-abs-local-trace-admission", "runtime.md#rt-rte-skill-contribution", "memory.md#mem-obj-rendered-screenshots", "epistemic.md#epi-rte-apply-fixes", "memory.md#mem-obj-project-code"]
      note: "The local negative for shipped skill guidance does not enter the system union because the project convention update path remains unresolved. The external host and provider are outside this inventory."
    trace_source:
      assessment: "not-determinable"
      units:
        - scope: "Original inputs to automatic trace-fed updates of shipped skill guidance"
          assessment: "inapplicable"
          findings: []
          records: ["memory.md#mem-abs-local-trace-admission", "runtime.md#rt-rte-skill-contribution"]
          note: "The bounded absence of a qualifying write on this path leaves no learning input to classify here."
        - scope: "Original inputs to possible trace-fed changes of later-reused project conventions"
          assessment: "not-determinable"
          findings: []
          records: ["memory.md#mem-obj-rendered-screenshots", "epistemic.md#epi-rte-apply-fixes", "memory.md#mem-obj-project-code"]
          note: "Screenshots supply task-local render evidence. The records do not identify which inputs, if any, feed an automatic edit retained and consumed as a convention later, so no original trace source can be assigned."
      records: ["memory.md#mem-abs-local-trace-admission", "runtime.md#rt-rte-skill-contribution", "memory.md#mem-obj-rendered-screenshots", "epistemic.md#epi-rte-apply-fixes", "memory.md#mem-obj-project-code"]
      note: "Source classification is unresolved rather than inapplicable across the inventory. A capture used for a current fix does not by itself establish the input to a qualifying update."
---

# Gemini DemoLab memory profile

## Comparison rationale

**Reuse is not provenance.** The design skill can draw on an existing project's framework and design tokens when a later task supplies that project. [MEM-OBJ-project-code](memory.md#mem-obj-project-code) supports that affordance. [RT-RTE-frontend-delivery](runtime.md#rt-rte-frontend-delivery) does not prescribe reloading a completed site or its critique. Existing conventions can guide edits without a known earlier DemoLab invocation, known admission decision or known maintenance history. The fresh-project branch does identify a producer and admission route: the coding agent defines and applies theme tokens, which can guide a later task if the project is supplied again. That supports afforded authored lineage and automatic admission without establishing either for inherited conventions. The generated imagery and fallback asset branches concern the current project's rendering; the asset paths are locators, not evidence of a memory selector ([MEM-OBJ-project-visuals](memory.md#mem-obj-project-visuals)).

**Handoffs and persistence do not by themselves establish read-back.** Research findings return to the lead as requested for the current task, including in the partial-return case; direct search lacks even that delegation step. The fresh verifier has no specified retained input or later consumer. The report file and chat pointer deliver the answer to the user; the direct headless reply delivers the answer instead, without a specified store. Neither branch establishes an agent reload. See [MEM-OBJ-track-findings](memory.md#mem-obj-track-findings), [RT-RTE-direct-research](runtime.md#rt-rte-direct-research), [WF-RTE-escalated-verification](workflow.md#wf-rte-escalated-verification), [MEM-OBJ-final-report](memory.md#mem-obj-final-report) and [EPI-RTE-point-to-artifact](epistemic.md#epi-rte-point-to-artifact). Rendered screenshots are evidence for a current fix, not a retained critique consumed later ([MEM-OBJ-rendered-screenshots](memory.md#mem-obj-rendered-screenshots), [EPI-RTE-apply-fixes](epistemic.md#epi-rte-apply-fixes)). A fix could instead leave a changed convention for later reuse. The records do not settle whether the fixes reach those parts, so neither trace learning nor its source is resolved for that path.

**Changing distribution is not learning from use.** Installation makes shipped instructions available; human-approved contributions can change what later installs receive. Neither is an automatic trace-fed write. Reported evaluation preferences do not show which result led to which edit. The negative covers shipped updates to subsequent skill guidance, not trace-informed changes to reusable project conventions or retention and updates by the host or provider ([RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation), [RT-RTE-skill-contribution](runtime.md#rt-rte-skill-contribution), [RT-CLM-reported-preferences](runtime.md#rt-clm-reported-preferences), [MEM-ABS-local-trace-admission](memory.md#mem-abs-local-trace-admission), [RT-CMP-host-model](runtime.md#rt-cmp-host-model)).

Reconciliation canonicalizes the worker findings, final report and screenshots in the memory member. Those supersessions affect which records support the task-only exclusions, not which controlled values are supported. No frozen source reads were needed for this profile.
