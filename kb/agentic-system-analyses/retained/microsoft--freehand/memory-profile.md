---
type: agentic-system-analyses/types/agentic-system-memory-profile.md
description: "How FreeHand retains and selects session history, project guidance, workspace checkpoints and evidence for later consumers."
run-id: AAS-2026-12-05-freehand-10ee08ec852a-01
source-identity: "https://github.com/microsoft/freehand"
reviewed-boundary: "ddfc641a3c62e972b70ceefa6d6d584ab5460648"
memory-comparison:
  version: 2
  scope: "Material accumulated or changed through use in FreeHand sessions, including editable and derived history, mutable guidance, workspace checkpoints, evidence files, helper products, and their selection and recovery state. External provider retention and downstream trial-copy use are unresolved at their interfaces. The unchanged shipped prompt, transient helper windows, task products as such, external grading and provider weights have no established role as accumulated FreeHand memory."
  axes:
    storage_substrate:
      assessment: partial
      units:
        - scope: "Session history and its copies"
          assessment: known
          findings:
            - value: "files"
              basis: wired
              records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-last-good","memory.md#mem-obj-archive","memory.md#mem-rte-session-branch","memory.md#mem-obj-summary","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-reasoning-summary"]
              note: "Session JSON persists native items, summaries and opaque fields. Recovery, archive and fork use distinct file copies."
          records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-last-good","memory.md#mem-obj-archive","memory.md#mem-rte-session-branch","memory.md#mem-obj-summary","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-reasoning-summary"]
          note: "Session JSON persists native items, summaries and opaque fields. Recovery, archive and fork use distinct file copies."
        - scope: "Session evidence and access records"
          assessment: known
          findings:
            - value: "files"
              basis: wired
              records: ["memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","epistemic.md#epi-obj-tool-output","epistemic.md#epi-obj-session-usage","epistemic.md#epi-obj-next-message","memory.md#mem-obj-snapshots"]
              note: "The journal, trace blobs and index, command outputs, usage, suggestion state and checkpoint index are files."
          records: ["memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","epistemic.md#epi-obj-tool-output","epistemic.md#epi-obj-session-usage","epistemic.md#epi-obj-next-message","memory.md#mem-obj-snapshots"]
          note: "The journal, trace blobs and index, command outputs, usage, suggestion state and checkpoint index are files."
        - scope: "Mutable guidance"
          assessment: known
          findings:
            - value: "files"
              basis: wired
              records: ["runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions"]
              note: "A later session can read changed prompt and instruction files."
          records: ["runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions"]
          note: "A later session can read changed prompt and instruction files."
        - scope: "Workspace checkpoint contents"
          assessment: known
          findings:
            - value: "repo"
              basis: wired
              records: ["memory.md#mem-obj-snapshots"]
              note: "Git objects hold the covered files in a workdir-keyed or legacy session repository."
          records: ["memory.md#mem-obj-snapshots"]
          note: "Git objects hold the covered files in a workdir-keyed or legacy session repository."
        - scope: "Remote replay and cache state"
          assessment: not-determinable
          findings: []
          records: ["memory.md#mem-obj-reasoning-payload","runtime.md#rt-rte-coding-turn","runtime.md#rt-cmp-model"]
          note: "The client can replay eligible fields. The records do not identify a remote retained object or its substrate."
      records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-last-good","memory.md#mem-obj-archive","memory.md#mem-rte-session-branch","memory.md#mem-obj-summary","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-reasoning-summary","memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","epistemic.md#epi-obj-tool-output","epistemic.md#epi-obj-session-usage","epistemic.md#epi-obj-next-message","memory.md#mem-obj-snapshots","runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions","runtime.md#rt-rte-coding-turn","runtime.md#rt-cmp-model"]
      note: "Local persistence and Git checkpoints are identifiable. External retention behind provider replay and cache hints is unresolved."
    representational_form:
      assessment: partial
      units:
        - scope: "Text interpreted by people and models"
          assessment: known
          findings:
            - value: "natural-language"
              basis: wired
              records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-reasoning-summary","memory.md#mem-obj-summary","epistemic.md#epi-obj-tool-output","runtime.md#rt-bap-session-instructions","epistemic.md#epi-obj-next-message","memory.md#mem-obj-journal"]
              note: "Dialogue, generated summaries, visible reasoning, output excerpts, instructions and suggested messages convey meaning through language."
          records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-reasoning-summary","memory.md#mem-obj-summary","epistemic.md#epi-obj-tool-output","runtime.md#rt-bap-session-instructions","epistemic.md#epi-obj-next-message","memory.md#mem-obj-journal"]
          note: "Dialogue, generated summaries, visible reasoning, output excerpts, instructions and suggested messages convey meaning through language."
        - scope: "Access, compatibility and control fields"
          assessment: known
          findings:
            - value: "symbolic"
              basis: wired
              records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-calltrace","memory.md#mem-obj-snapshots","memory.md#mem-obj-journal","epistemic.md#epi-obj-session-usage","epistemic.md#epi-obj-next-message","memory.md#mem-rte-session-branch"]
              note: "Roles, call associations, signed-block markers, hashes, indices, counters, turn status and pending-edit flags have fixed program consumers."
          records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-calltrace","memory.md#mem-obj-snapshots","memory.md#mem-obj-journal","epistemic.md#epi-obj-session-usage","epistemic.md#epi-obj-next-message","memory.md#mem-rte-session-branch"]
          note: "Roles, call associations, signed-block markers, hashes, indices, counters, turn status and pending-edit flags have fixed program consumers."
        - scope: "Provider-interpreted reasoning"
          assessment: not-determinable
          findings: []
          records: ["memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-reasoning-summary"]
          note: "Encryption and redaction hide the representation used in inference. The readable summary has a separate display consumer."
        - scope: "Image data, arbitrary file contents and output bytes"
          assessment: not-determinable
          findings: []
          records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-snapshots","epistemic.md#epi-obj-tool-output"]
          note: "Adapter handling, file restoration and byte capture establish the containers. The records do not classify every payload at a later interpreter."
      records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-reasoning-summary","memory.md#mem-obj-summary","epistemic.md#epi-obj-tool-output","runtime.md#rt-bap-session-instructions","epistemic.md#epi-obj-next-message","memory.md#mem-obj-journal","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-calltrace","memory.md#mem-obj-snapshots","epistemic.md#epi-obj-session-usage","memory.md#mem-rte-session-branch"]
      note: "The consumer determines the form. Local visibility of text or a field marker does not resolve opaque reasoning, image interpretation or arbitrary checkpoint contents."
    lineage:
      assessment: partial
      units:
        - scope: "Directly composed text"
          assessment: known
          findings:
            - value: "authored"
              basis: afforded
              records: ["runtime.md#rt-obj-transcript","runtime.md#rt-rte-transcript-edit","memory.md#mem-rte-project-instructions","runtime.md#rt-bap-session-instructions"]
              note: "Users compose messages or edit history. A model can author replacement prose and project guidance."
          records: ["runtime.md#rt-obj-transcript","runtime.md#rt-rte-transcript-edit","memory.md#mem-rte-project-instructions","runtime.md#rt-bap-session-instructions"]
          note: "Users compose messages or edit history. A model can author replacement prose and project guidance."
        - scope: "Foreground user submissions and replies"
          assessment: known
          findings:
            - value: "authored"
              basis: wired
              records: ["runtime.md#rt-obj-transcript","runtime.md#rt-rte-coding-turn"]
              note: "The turn stores user-authored requests and model-authored replies."
          records: ["runtime.md#rt-obj-transcript","runtime.md#rt-rte-coding-turn"]
          note: "The turn stores user-authored requests and model-authored replies."
        - scope: "Incoming materials"
          assessment: known
          findings:
            - value: "imported"
              basis: wired
              records: ["runtime.md#rt-bap-session-instructions","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-snapshots","memory.md#mem-obj-reasoning-payload"]
              note: "Instruction files, process output, workspace bytes and provider-returned fields enter local retained state from their respective producers."
          records: ["runtime.md#rt-bap-session-instructions","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-snapshots","memory.md#mem-obj-reasoning-payload"]
          note: "Instruction files, process output, workspace bytes and provider-returned fields enter local retained state from their respective producers."
        - scope: "Captured experience and derived products"
          assessment: known
          findings:
            - value: "trace-extracted"
              basis: wired
              records: ["memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message"]
              note: "Journal events and trace frames record activity. Summary prose and predicted messages derive from selected prior activity."
          records: ["memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message"]
          note: "Journal events and trace frames record activity. Summary prose and predicted messages derive from selected prior activity."
        - scope: "Generated prose"
          assessment: known
          findings:
            - value: "authored"
              basis: wired
              records: ["memory.md#mem-obj-summary","epistemic.md#epi-obj-next-message"]
              note: "The helper model authors the summary or predicted utterance on a compatible provider."
          records: ["memory.md#mem-obj-summary","epistemic.md#epi-obj-next-message"]
          note: "The helper model authors the summary or predicted utterance on a compatible provider."
        - scope: "Structured derivatives and copies"
          assessment: known
          findings:
            - value: "other-compiled"
              basis: wired
              records: ["epistemic.md#epi-obj-session-usage","epistemic.md#epi-rte-session-meter","memory.md#mem-obj-last-good","memory.md#mem-obj-archive","memory.md#mem-rte-session-branch","memory.md#mem-obj-snapshots"]
              note: "Code computes usage, checkpoint references and selected branch state, and copies saved lists into recovery or archive files."
          records: ["epistemic.md#epi-obj-session-usage","epistemic.md#epi-rte-session-meter","memory.md#mem-obj-last-good","memory.md#mem-obj-archive","memory.md#mem-rte-session-branch","memory.md#mem-obj-snapshots"]
          note: "Code computes usage, checkpoint references and selected branch state, and copies saved lists into recovery or archive files."
        - scope: "Saved reminders and repair diagnostics"
          assessment: known
          findings:
            - value: "other-compiled"
              basis: wired
              records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload"]
              note: "Code constructs a retained note from the applicable runtime condition."
          records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload"]
          note: "Code constructs a retained note from the applicable runtime condition."
        - scope: "Prior origins"
          assessment: not-determinable
          findings: []
          records: ["runtime.md#rt-bap-session-instructions","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload"]
          note: "Installation, successful parsing and opaque provider output do not reveal earlier derivation or identify an arbitrary file writer."
      records: ["runtime.md#rt-obj-transcript","runtime.md#rt-rte-transcript-edit","memory.md#mem-rte-project-instructions","runtime.md#rt-bap-session-instructions","runtime.md#rt-rte-coding-turn","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-snapshots","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","epistemic.md#epi-obj-session-usage","epistemic.md#epi-rte-session-meter","memory.md#mem-obj-last-good","memory.md#mem-obj-archive","memory.md#mem-rte-session-branch"]
      note: "The records identify authors, capture paths and computed projections for specific parts. They do not identify the origin of every installed instruction, edited prefix or opaque field."
    behavioral_authority:
      assessment: partial
      units:
        - scope: "Foreground history, summary and command evidence"
          assessment: known
          findings:
            - value: "knowledge"
              basis: wired
              records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-summary","epistemic.md#epi-obj-tool-output","runtime.md#rt-rte-coding-turn"]
              note: "The coding model receives selected evidence about prior work and pending tasks."
          records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-summary","epistemic.md#epi-obj-tool-output","runtime.md#rt-rte-coding-turn"]
          note: "The coding model receives selected evidence about prior work and pending tasks."
        - scope: "Human evidence and navigation"
          assessment: known
          findings:
            - value: "knowledge"
              basis: wired
              records: ["memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","memory.md#mem-obj-reasoning-summary","epistemic.md#epi-obj-next-message","epistemic.md#epi-rte-usage-report"]
              note: "People can inspect prior dialogue, reconstructed requests, reasoning previews, draft suggestions and usage totals."
          records: ["memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","memory.md#mem-obj-reasoning-summary","epistemic.md#epi-obj-next-message","epistemic.md#epi-rte-usage-report"]
          note: "People can inspect prior dialogue, reconstructed requests, reasoning previews, draft suggestions and usage totals."
        - scope: "Changed standing directions and progress reminders"
          assessment: known
          findings:
            - value: "instruction"
              basis: wired
              records: ["runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions","runtime.md#rt-rte-coding-turn"]
              note: "The model receives eligible project guidance, the loaded session prompt and saved reminders as directions."
          records: ["runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions","runtime.md#rt-rte-coding-turn"]
          note: "The model receives eligible project guidance, the loaded session prompt and saved reminders as directions."
        - scope: "Prior experience at the compactor"
          assessment: known
          findings:
            - value: "learning"
              basis: wired
              records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary"]
              note: "Projected dialogue, tool results and previous summaries feed a durable replacement for future model input."
          records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary"]
          note: "Projected dialogue, tool results and previous summaries feed a durable replacement for future model input."
        - scope: "Prior messages and tool results at the foreground editor"
          assessment: known
          findings:
            - value: "learning"
              basis: afforded
              records: ["runtime.md#rt-rte-transcript-edit","runtime.md#rt-obj-transcript","epistemic.md#epi-obj-tool-output"]
              note: "The foreground model can use earlier messages and tool results to write a shorter saved history through bash. The loader can supply that revision on a later call."
          records: ["runtime.md#rt-rte-transcript-edit","runtime.md#rt-obj-transcript","epistemic.md#epi-obj-tool-output"]
          note: "The model decides whether and how to edit. The records establish the available write and reload path."
        - scope: "Dialogue at the suggestion worker"
          assessment: known
          findings:
            - value: "learning"
              basis: wired
              records: ["memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","memory.md#mem-obj-journal"]
              note: "Selected conversation feeds the update that supplies a saved proposed utterance to the composer."
          records: ["memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","memory.md#mem-obj-journal"]
          note: "Selected conversation feeds the update that supplies a saved proposed utterance to the composer."
        - scope: "Turn, branch and recovery selectors"
          assessment: known
          findings:
            - value: "routing"
              basis: wired
              records: ["memory.md#mem-rte-session-branch","memory.md#mem-obj-last-good","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-snapshots","memory.md#mem-obj-journal"]
              note: "Turn numbers, checkpoint references and pending-edit state direct the loader or controller to a prefix, restore point or fallback."
          records: ["memory.md#mem-rte-session-branch","memory.md#mem-obj-last-good","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-snapshots","memory.md#mem-obj-journal"]
          note: "Turn numbers, checkpoint references and pending-edit state direct the loader or controller to a prefix, restore point or fallback."
        - scope: "Usage at the budget check"
          assessment: known
          findings:
            - value: "enforcement"
              basis: wired
              records: ["epistemic.md#epi-obj-session-usage","epistemic.md#epi-rte-session-meter"]
              note: "Accumulated cost can stop the loop at the configured cap."
          records: ["epistemic.md#epi-obj-session-usage","epistemic.md#epi-rte-session-meter"]
          note: "Accumulated cost can stop the loop at the configured cap."
        - scope: "Stored baseline at admission checks"
          assessment: known
          findings:
            - value: "validation"
              basis: wired
              records: ["runtime.md#rt-rte-rolling-summary","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-calltrace"]
              note: "A saved hash checks for concurrent change before replacement. The trace reader checks reconstructed requests against their recorded hash."
          records: ["runtime.md#rt-rte-rolling-summary","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-calltrace"]
          note: "A saved hash checks for concurrent change before replacement. The trace reader checks reconstructed requests against their recorded hash."
        - scope: "Concurrent-change veto"
          assessment: known
          findings:
            - value: "enforcement"
              basis: wired
              records: ["runtime.md#rt-rte-rolling-summary"]
              note: "A changed baseline prevents the proposed compacted history from replacing the active list."
          records: ["runtime.md#rt-rte-rolling-summary"]
          note: "A changed baseline prevents the proposed compacted history from replacing the active list."
        - scope: "Turn state at the suggestion worker"
          assessment: known
          findings:
            - value: "enforcement"
              basis: wired
              records: ["memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message"]
              note: "Saved attempt status limits another prediction for the same turn."
          records: ["memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message"]
          note: "Saved attempt status limits another prediction for the same turn."
        - scope: "Silence accumulated during the current turn"
          assessment: known
          findings:
            - value: "learning"
              basis: wired
              records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-obj-transcript"]
              note: "The progress tracker carries silence across responses in a turn. Its count or elapsed-time condition triggers a saved progress reminder for subsequent model requests."
          records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-obj-transcript"]
          note: "The tracker resets for a new turn. An emitted reminder can persist in the transcript across turns."
        - scope: "Saved repair diagnostic at the foreground model"
          assessment: known
          findings:
            - value: "knowledge"
              basis: wired
              records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload"]
              note: "After a recognized rejection, the next model request can carry a saved diagnostic explaining why earlier items changed."
          records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-last-good"]
          note: "The current request error triggers repair. The loader can restore a retained baseline or strip rejected items. The records identify no retained rejection history used by the repair decision."
        - scope: "Opaque reasoning at the provider"
          assessment: not-determinable
          findings: []
          records: ["memory.md#mem-obj-reasoning-payload"]
          note: "The adapter can replay an eligible field. Its effect on inference is unknown."
      records: ["runtime.md#rt-obj-transcript","memory.md#mem-obj-summary","epistemic.md#epi-obj-tool-output","runtime.md#rt-rte-coding-turn","memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","memory.md#mem-obj-reasoning-summary","epistemic.md#epi-obj-next-message","epistemic.md#epi-rte-usage-report","runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions","runtime.md#rt-rte-rolling-summary","memory.md#mem-rte-suggest-message","memory.md#mem-rte-session-branch","memory.md#mem-obj-last-good","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-snapshots","epistemic.md#epi-obj-session-usage","epistemic.md#epi-rte-session-meter","memory.md#mem-obj-reasoning-payload"]
      note: "Recorded effects include model guidance, update inputs and deterministic controls. Replay of opaque data leaves its force at inference unresolved."
    write_agency:
      assessment: partial
      units:
        - scope: "Ordinary saves and captures"
          assessment: known
          findings:
            - value: "automatic"
              basis: wired
              records: ["runtime.md#rt-obj-transcript","runtime.md#rt-rte-coding-turn","memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-snapshots","memory.md#mem-obj-last-good","memory.md#mem-obj-archive","epistemic.md#epi-obj-session-usage"]
              note: "Code appends results, updates usage, records events and request blobs, takes eligible checkpoints and writes recovery or archive files."
          records: ["runtime.md#rt-obj-transcript","runtime.md#rt-rte-coding-turn","memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-snapshots","memory.md#mem-obj-last-good","memory.md#mem-obj-archive","epistemic.md#epi-obj-session-usage"]
          note: "Code appends results, updates usage, records events and request blobs, takes eligible checkpoints and writes recovery or archive files."
        - scope: "Summary, prediction and title admission"
          assessment: known
          findings:
            - value: "automatic"
              basis: wired
              records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","memory.md#mem-obj-journal"]
              note: "Code admits eligible generated products. Saving a suggestion precedes the person's decision to use it."
          records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","memory.md#mem-obj-journal"]
          note: "Code admits eligible generated products. Saving a suggestion precedes the person's decision to use it."
        - scope: "Progress reminders and repairs"
          assessment: known
          findings:
            - value: "automatic"
              basis: wired
              records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload"]
              note: "Silence or compatibility conditions cause code to save guidance or repair saved items."
          records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload"]
          note: "Silence or compatibility conditions cause code to save guidance or repair saved items."
        - scope: "Terminal edit, submitted text, shared shell output and suggestion send"
          assessment: known
          findings:
            - value: "manual"
              basis: wired
              records: ["runtime.md#rt-rte-transcript-edit","runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-command-execution","memory.md#mem-rte-suggest-message"]
              note: "A person chooses the replacement text, submits a message or selects shell output to share. Sending a proposed message takes a separate decision."
          records: ["runtime.md#rt-rte-transcript-edit","runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-command-execution","memory.md#mem-rte-suggest-message"]
          note: "A person chooses the replacement text, submits a message or selects shell output to share. Sending a proposed message takes a separate decision."
        - scope: "Branch, rewind and file restore"
          assessment: known
          findings:
            - value: "manual"
              basis: wired
              records: ["memory.md#mem-rte-session-branch","memory.md#mem-obj-snapshots","memory.md#mem-obj-journal"]
              note: "A person selects the conversation or reply, rewind boundary or files to restore."
          records: ["memory.md#mem-rte-session-branch","memory.md#mem-obj-snapshots","memory.md#mem-obj-journal"]
          note: "A person selects the conversation or reply, rewind boundary or files to restore."
        - scope: "Model-directed edit or project authoring"
          assessment: known
          findings:
            - value: "automatic"
              basis: afforded
              records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-rte-project-instructions"]
              note: "A successful model-chosen shell write can adopt the exact replacement without a second human decision."
          records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-rte-project-instructions"]
          note: "A successful model-chosen shell write can adopt the exact replacement without a second human decision."
        - scope: "Personal edits to guidance"
          assessment: known
          findings:
            - value: "manual"
              basis: afforded
              records: ["memory.md#mem-rte-project-instructions","runtime.md#rt-bap-session-instructions"]
              note: "A person can directly change the project instructions."
          records: ["memory.md#mem-rte-project-instructions","runtime.md#rt-bap-session-instructions"]
          note: "A person can directly change the project instructions."
        - scope: "Original file admission or unattributed replacement"
          assessment: not-determinable
          findings: []
          records: ["runtime.md#rt-bap-session-instructions","runtime.md#rt-rte-transcript-edit"]
          note: "A trust decision or changed hash does not identify who admitted that content."
      records: ["runtime.md#rt-obj-transcript","runtime.md#rt-rte-coding-turn","memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-snapshots","memory.md#mem-obj-last-good","memory.md#mem-obj-archive","epistemic.md#epi-obj-session-usage","runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload","runtime.md#rt-rte-command-execution","memory.md#mem-rte-session-branch","memory.md#mem-rte-project-instructions","runtime.md#rt-bap-session-instructions"]
      note: "Software and human admission are both established. The provenance and controlling decision for arbitrary existing instruction files or external edits remain open."
    curation_operations:
      assessment: partial
      units:
        - scope: "Rolling summary on compatible providers"
          assessment: known
          findings:
            - value: "consolidate"
              basis: wired
              records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary"]
              note: "The compactor replaces earlier retained history with shorter prose and keeps a native suffix."
          records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary"]
          note: "The compactor replaces earlier retained history with shorter prose and keeps a native suffix."
        - scope: "Updating an existing rolling summary"
          assessment: known
          findings:
            - value: "evolve"
              basis: wired
              records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary"]
              note: "A later pass can recognize the previous summary and rewrite it using later evidence."
          records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary"]
          note: "A later pass can recognize the previous summary and rewrite it using later evidence."
        - scope: "Editing the saved prefix"
          assessment: known
          findings:
            - value: "evolve"
              basis: wired
              records: ["runtime.md#rt-rte-transcript-edit"]
              note: "The loader adopts an edited prefix while preserving the unsaved tail."
          records: ["runtime.md#rt-rte-transcript-edit"]
          note: "The loader adopts an edited prefix while preserving the unsaved tail."
        - scope: "Selective shortening by the foreground model"
          assessment: known
          findings:
            - value: "consolidate"
              basis: afforded
              records: ["runtime.md#rt-rte-transcript-edit"]
              note: "The editable transcript affords compressing or dropping selected prior content."
          records: ["runtime.md#rt-rte-transcript-edit"]
          note: "The editable transcript affords compressing or dropping selected prior content."
        - scope: "Repeated request blobs"
          assessment: known
          findings:
            - value: "dedup"
              basis: wired
              records: ["memory.md#mem-obj-calltrace"]
              note: "Trace storage deduplicates blobs while preserving reconstruction through its index."
          records: ["memory.md#mem-obj-calltrace"]
          note: "Trace storage deduplicates blobs while preserving reconstruction through its index."
        - scope: "Rewind and rejected edit"
          assessment: known
          findings:
            - value: "invalidate"
              basis: wired
              records: ["memory.md#mem-obj-journal","memory.md#mem-rte-session-branch","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-last-good"]
              note: "Rewind markers withdraw later turns from the active view while journal history can survive. Recovery withdraws a rejected edit from active use."
          records: ["memory.md#mem-obj-journal","memory.md#mem-rte-session-branch","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-last-good"]
          note: "Rewind markers withdraw later turns from the active view while journal history can survive. Recovery withdraws a rejected edit from active use."
        - scope: "Age-based cleanup"
          assessment: known
          findings:
            - value: "decay"
              basis: wired
              records: ["epistemic.md#epi-rte-output-cleanup","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-archive"]
              note: "Cleanup can remove old full outputs and compaction archives while excerpts and paths survive."
          records: ["epistemic.md#epi-rte-output-cleanup","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-archive"]
          note: "Cleanup can remove old full outputs and compaction archives while excerpts and paths survive."
        - scope: "Predicted next message"
          assessment: known
          findings:
            - value: "synthesize"
              basis: wired
              records: ["memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message"]
              note: "On accepting adapters a helper creates a new conjecture about a person's next utterance from earlier dialogue and saves an eligible draft."
          records: ["memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message"]
          note: "On accepting adapters a helper creates a new conjecture about a person's next utterance from earlier dialogue and saves an eligible draft."
        - scope: "Semantic changes inside an arbitrary replacement"
          assessment: not-determinable
          findings: []
          records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-summary"]
          note: "Admission checks syntax, size or compatibility. A particular edit's consolidation, new claim or other semantic change cannot be inferred."
      records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-calltrace","memory.md#mem-obj-journal","memory.md#mem-rte-session-branch","memory.md#mem-obj-last-good","epistemic.md#epi-rte-output-cleanup","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-archive","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message"]
      note: "Specific transformations have implemented consumers. The contents of arbitrary edits and the semantic fidelity of generated prose are unresolved."
    read_back_direction:
      assessment: partial
      units:
        - scope: "Requested conversations, evidence and restore points"
          assessment: known
          findings:
            - value: "pull"
              basis: wired
              records: ["memory.md#mem-rte-session-branch","memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","memory.md#mem-obj-snapshots","epistemic.md#epi-rte-usage-report","runtime.md#rt-rte-command-execution"]
              note: "A person selects a session, reply, diff, trace or usage report. A model can request a file or range through bash."
          records: ["memory.md#mem-rte-session-branch","memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","memory.md#mem-obj-snapshots","epistemic.md#epi-rte-usage-report","runtime.md#rt-rte-command-execution"]
          note: "A person selects a session, reply, diff, trace or usage report. A model can request a file or range through bash."
        - scope: "Requested archive inspection"
          assessment: known
          findings:
            - value: "pull"
              basis: afforded
              records: ["memory.md#mem-obj-archive","runtime.md#rt-rte-command-execution"]
              note: "A shell read can retrieve a selected pre-compaction archive if the file is still accessible."
          records: ["memory.md#mem-obj-archive","runtime.md#rt-rte-command-execution"]
          note: "A shell read can retrieve a selected pre-compaction archive if the file is still accessible."
        - scope: "Foreground reconstruction"
          assessment: known
          findings:
            - value: "push"
              basis: wired
              records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-last-good","memory.md#mem-obj-reasoning-payload"]
              note: "At a later call the runtime supplies eligible saved items, including an admitted summary, retained suffix or restored copy."
          records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-last-good","memory.md#mem-obj-reasoning-payload"]
          note: "At a later call the runtime supplies eligible saved items, including an admitted summary, retained suffix or restored copy."
        - scope: "Startup instructions"
          assessment: known
          findings:
            - value: "push"
              basis: wired
              records: ["runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions"]
              note: "On an eligible start the runtime supplies discovered directions. A later model request can fetch a skill body."
          records: ["runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions"]
          note: "On an eligible start the runtime supplies discovered directions. A later model request can fetch a skill body."
        - scope: "Helper inputs and admitted summary"
          assessment: known
          findings:
            - value: "push"
              basis: wired
              records: ["memory.md#mem-obj-journal","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","runtime.md#rt-rte-rolling-summary"]
              note: "Code supplies selected history to compatible helpers. A successful summary enters subsequent foreground input."
          records: ["memory.md#mem-obj-journal","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","runtime.md#rt-rte-rolling-summary"]
          note: "Code supplies selected history to compatible helpers. An eligible prediction is published for the composer and a successful summary enters subsequent foreground input."
        - scope: "Downstream trial and service consumers"
          assessment: uninspected
          findings: []
          records: ["workflow.md#wf-rte-harbor-trial","memory.md#mem-obj-reasoning-payload"]
          note: "The host requests a copy. Subsequent trial use and provider-internal consumption beyond the replay interface are uninspected."
      records: ["memory.md#mem-rte-session-branch","memory.md#mem-obj-journal","memory.md#mem-obj-calltrace","memory.md#mem-obj-snapshots","epistemic.md#epi-rte-usage-report","runtime.md#rt-rte-command-execution","memory.md#mem-obj-archive","runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-last-good","memory.md#mem-obj-reasoning-payload","runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","workflow.md#wf-rte-harbor-trial"]
      note: "Local requests and automatic deliveries are traced. The later use of the collected Harbor copy and retention inside the provider are uninspected."
    read_back_signal:
      assessment: partial
      units:
        - scope: "Automatic foreground projection"
          assessment: known
          findings:
            - value: "coarse"
              basis: wired
              records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-summary"]
              note: "Before inference the adapter selects eligible native items by type, available payload and send settings. The adopted summary travels with the active list."
          records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-summary"]
          note: "Before inference the adapter selects eligible native items by type, available payload and send settings. The adopted summary travels with the active list."
        - scope: "Startup project discovery"
          assessment: known
          findings:
            - value: "coarse"
              basis: wired
              records: ["runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions"]
              note: "Trust and applicable working-directory ancestry determine which changed project guidance is included, subject to per-file clipping."
          records: ["runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions"]
          note: "Trust and applicable working-directory ancestry determine which changed project guidance is included, subject to per-file clipping."
        - scope: "Name and path matching at startup"
          assessment: known
          findings:
            - value: "identifier"
              basis: wired
              records: ["runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions"]
              note: "The project path selects matching instruction files, and discovery resolves same-name skill entries before supplying their selected metadata."
          records: ["runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions"]
          note: "The project path selects matching instruction files, and discovery resolves same-name skill entries before supplying their selected metadata."
        - scope: "Helper windows"
          assessment: known
          findings:
            - value: "coarse"
              basis: wired
              records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-rte-suggest-message","memory.md#mem-obj-journal"]
              note: "A threshold or overflow selects a tool-pair-safe prefix for compaction. Suggestion and title workers select dialogue by role, position and character budget."
          records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-rte-suggest-message","memory.md#mem-obj-journal"]
          note: "A threshold or overflow selects a tool-pair-safe prefix for compaction. Suggestion and title workers select dialogue by role, position and character budget."
        - scope: "Saved suggestion on reload"
          assessment: not-determinable
          findings: []
          records: ["memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message"]
          note: "The interface can reload saved suggestion state. The records do not identify a push selector for that read. The turn check discards stale completions before saving a new draft."
        - scope: "Recovery supply"
          assessment: known
          findings:
            - value: "coarse"
              basis: wired
              records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-last-good"]
              note: "On a recognized rejection, pending-edit state and availability select the saved baseline for subsequent input."
          records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-last-good"]
          note: "On a recognized rejection, pending-edit state and availability select the saved baseline for subsequent input."
        - scope: "External downstream selection"
          assessment: uninspected
          findings: []
          records: ["workflow.md#wf-rte-harbor-trial","memory.md#mem-obj-reasoning-payload"]
          note: "No later selector for a trial copy or provider-side retention has been traced."
      records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload","memory.md#mem-obj-summary","runtime.md#rt-bap-session-instructions","memory.md#mem-rte-project-instructions","runtime.md#rt-rte-rolling-summary","memory.md#mem-rte-suggest-message","memory.md#mem-obj-journal","epistemic.md#epi-obj-next-message","memory.md#mem-obj-last-good","workflow.md#wf-rte-harbor-trial"]
      note: "Startup discovery resolves matching names. Other traced pushes use eligibility, position or budgets. Selection on suggestion reload and inside external services remains unresolved."
    trace_learning:
      assessment: partial
      units:
        - scope: "Rolling summary on an accepting adapter"
          assessment: known
          findings:
            - value: "yes"
              basis: wired
              records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary"]
              note: "Code selects prior session and tool activity, admits a generated summary and supplies it to subsequent foreground calls, including after resume."
          records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary"]
          note: "Code selects prior session and tool activity, admits a generated summary and supplies it to subsequent foreground calls, including after resume."
        - scope: "Model-directed transcript shortening"
          assessment: known
          findings:
            - value: "yes"
              basis: afforded
              records: ["runtime.md#rt-rte-transcript-edit","runtime.md#rt-obj-transcript"]
              note: "A model can use accumulated history to author a replacement for later invocations without per-edit human approval."
          records: ["runtime.md#rt-rte-transcript-edit","runtime.md#rt-obj-transcript"]
          note: "A model can use accumulated history to author a replacement for later invocations without per-edit human approval."
        - scope: "Composer suggestion on an accepting adapter"
          assessment: known
          findings:
            - value: "yes"
              basis: wired
              records: ["memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","memory.md#mem-obj-journal"]
              note: "Code admits a prediction derived from dialogue for later display and insertion. A person controls admission to the foreground conversation."
          records: ["memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","memory.md#mem-obj-journal"]
          note: "Code admits a prediction derived from dialogue for later display and insertion. A person controls admission to the foreground conversation."
        - scope: "Saved progress reminder"
          assessment: known
          findings:
            - value: "yes"
              basis: wired
              records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-obj-transcript"]
              note: "A per-turn silence counter or timer triggers a saved instruction. It can reach later requests and resume while retained."
          records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-obj-transcript"]
          note: "A per-turn silence counter or timer triggers a saved instruction. It can reach later requests and resume while retained."
        - scope: "Automatic title"
          assessment: known
          findings:
            - value: "yes"
              basis: wired
              records: ["memory.md#mem-obj-journal","runtime.md#rt-rte-coding-turn"]
              note: "First request and reply can produce a saved session name used for later display and navigation."
          records: ["memory.md#mem-obj-journal","runtime.md#rt-rte-coding-turn"]
          note: "First request and reply can produce a saved session name used for later display and navigation."
        - scope: "Persisted request-history repair"
          assessment: known
          findings:
            - value: "yes"
              basis: wired
              records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload","runtime.md#rt-rte-coding-turn"]
              note: "A recognized provider rejection can automatically remove incompatible earlier material and save a diagnostic or replacement that shapes the retry and later input."
          records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload","runtime.md#rt-rte-coding-turn"]
          note: "A recognized provider rejection can automatically remove incompatible earlier material and save a diagnostic or replacement that shapes the retry and later input."
        - scope: "External retention and unassigned edits"
          assessment: not-determinable
          findings: []
          records: ["memory.md#mem-obj-reasoning-payload","runtime.md#rt-rte-transcript-edit","runtime.md#rt-bap-session-instructions"]
          note: "The records do not show provider-internal updates, or whether unidentified prior guidance and file replacements came from an automatic trace-fed process."
      records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","runtime.md#rt-rte-transcript-edit","runtime.md#rt-obj-transcript","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","memory.md#mem-obj-journal","runtime.md#rt-rte-coding-turn","memory.md#mem-obj-reasoning-payload","runtime.md#rt-bap-session-instructions"]
      note: "Automatic trace-fed writes produce durable inputs for later consumers. Some model-authored edits allow this path without requiring it. Opaque external processing and arbitrary replacement provenance prevent complete classification."
    trace_source:
      assessment: partial
      units:
        - scope: "Dialogue at compaction"
          assessment: known
          findings:
            - value: "session-logs"
              basis: wired
              records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary"]
              note: "The summarizer consumes projected prior conversational turns, sometimes via an earlier summary."
          records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary"]
          note: "The summarizer consumes projected prior conversational turns, sometimes via an earlier summary."
        - scope: "Tool material at compaction"
          assessment: known
          findings:
            - value: "tool-traces"
              basis: wired
              records: ["runtime.md#rt-rte-rolling-summary","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-summary"]
              note: "Supported tool calls and clipped results enter the same qualifying write when present."
          records: ["runtime.md#rt-rte-rolling-summary","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-summary"]
          note: "Supported tool calls and clipped results enter the same qualifying write when present."
        - scope: "Dialogue for titles and suggestions"
          assessment: known
          findings:
            - value: "session-logs"
              basis: wired
              records: ["memory.md#mem-obj-journal","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","runtime.md#rt-rte-coding-turn"]
              note: "The selected journal entries originate as user and assistant messages. Their journal envelope adds no distinct source."
          records: ["memory.md#mem-obj-journal","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","runtime.md#rt-rte-coding-turn"]
          note: "The selected journal entries originate as user and assistant messages. Their journal envelope adds no distinct source."
        - scope: "Conditional model-authored transcript edit"
          assessment: known
          findings:
            - value: "session-logs"
              basis: afforded
              records: ["runtime.md#rt-rte-transcript-edit","runtime.md#rt-obj-transcript"]
              note: "The foreground model can shorten or reorganize prior messages for later calls."
          records: ["runtime.md#rt-rte-transcript-edit","runtime.md#rt-obj-transcript"]
          note: "The foreground model can shorten or reorganize prior messages for later calls."
        - scope: "Conditional model editing of results"
          assessment: known
          findings:
            - value: "tool-traces"
              basis: afforded
              records: ["runtime.md#rt-rte-transcript-edit","epistemic.md#epi-obj-tool-output"]
              note: "The foreground model can shorten individual recorded tool results and retain the replacement."
          records: ["runtime.md#rt-rte-transcript-edit","epistemic.md#epi-obj-tool-output"]
          note: "The foreground model can shorten individual recorded tool results and retain the replacement."
        - scope: "Saved progress guidance"
          assessment: known
          findings:
            - value: "event-streams"
              basis: wired
              records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-obj-transcript"]
              note: "The trigger measures successive silent responses or elapsed silence during a turn. These runtime events determine admission of the fixed reminder."
          records: ["runtime.md#rt-rte-coding-turn","runtime.md#rt-obj-transcript"]
          note: "The trigger measures successive silent responses or elapsed silence during a turn. These runtime events determine admission of the fixed reminder."
        - scope: "Compatibility-driven repairs"
          assessment: known
          findings:
            - value: "event-streams"
              basis: wired
              records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload"]
              note: "The runtime consumes a request-rejection event when it strips rejected modality data and saves the corrected input."
          records: ["runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload"]
          note: "The runtime consumes a request-rejection event when it strips rejected modality data and saves the corrected input."
        - scope: "Mixed and opaque inputs"
          assessment: not-determinable
          findings: []
          records: ["runtime.md#rt-rte-rolling-summary","runtime.md#rt-rte-transcript-edit","memory.md#mem-obj-reasoning-payload","runtime.md#rt-bap-session-instructions","memory.md#mem-rte-suggest-message"]
          note: "The origin of arbitrary pasted, previously summarized or externally edited material and of any provider-internal updates cannot be reconstructed."
      records: ["runtime.md#rt-rte-rolling-summary","memory.md#mem-obj-summary","epistemic.md#epi-obj-tool-output","memory.md#mem-obj-journal","memory.md#mem-rte-suggest-message","epistemic.md#epi-obj-next-message","runtime.md#rt-rte-coding-turn","runtime.md#rt-rte-transcript-edit","runtime.md#rt-obj-transcript","memory.md#mem-obj-reasoning-payload","runtime.md#rt-bap-session-instructions"]
      note: "Original dialogue, tool interactions and runtime silence signals are identifiable. Edits and mixed-origin text leave some upstream inputs unresolved."
---

# FreeHand memory profile

## Comparison rationale

FreeHand can show a person an event that the foreground model no longer receives. The journal serves the interface, the trace reader reconstructs a local request, and the active transcript supplies adapter-eligible items for inference. Even within one reasoning item, visible prose and an encrypted field have different readers. Neither a readable preview nor a successful follow-up request reveals how the provider used the field. [MEM-OBJ-journal](memory.md#mem-obj-journal), [MEM-OBJ-calltrace](memory.md#mem-obj-calltrace), [MEM-OBJ-reasoning-summary](memory.md#mem-obj-reasoning-summary), [MEM-OBJ-reasoning-payload](memory.md#mem-obj-reasoning-payload)

Reconciliation assigns the generated summary to [MEM-OBJ-summary](memory.md#mem-obj-summary) and the prediction route to [MEM-RTE-suggest-message](memory.md#mem-rte-suggest-message). Each supersession contributes one mechanism to the comparison. On compatible providers, earlier activity feeds a durable replacement or draft. The summary enters later model input automatically. A suggestion reaches the composer, where the person decides what to send. Copilot rejects both capped generation requests before inference. It can still receive an existing summary in foreground history. These distinctions bound the positive trace-learning findings to their producers and consumers. [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary), [EPI-OBJ-next-message](epistemic.md#epi-obj-next-message)

Choosing a session is a requested read. Supplying its eligible items on the next model call is a separate automatic operation. A model that follows a path to recover clipped output makes another requested read. Cleanup can remove the backing file while the excerpt and path survive. Similarly, a branch can inherit the parent's pending-edit flag without inheriting its recovery copy. An eligible ordinary save creates that copy, which can include unsent items. Its availability licenses a recovery attempt and supplies no verdict on prior provider acceptance. [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn), [RT-RTE-command-execution](runtime.md#rt-rte-command-execution), [EPI-RTE-output-cleanup](epistemic.md#epi-rte-output-cleanup), [MEM-RTE-session-branch](memory.md#mem-rte-session-branch), [MEM-OBJ-last-good](memory.md#mem-obj-last-good)

A trusted project start can supply changed instructions even when their original writer is unknown. The built-in authoring task affords a model-chosen write. Discovery wires later delivery once eligible content exists. Neither path establishes compliance. Likewise, the Harbor adapter can collect a session directory, but the records identify no later trial reader or score-fed update. The evidence supports implementation and affordances. Activation, fidelity and improvement remain unmeasured. [MEM-RTE-project-instructions](memory.md#mem-rte-project-instructions), [RT-BAP-session-instructions](runtime.md#rt-bap-session-instructions), [WF-RTE-harbor-trial](workflow.md#wf-rte-harbor-trial)

This mapping used the accepted members only. No additional frozen-source reads were needed.
