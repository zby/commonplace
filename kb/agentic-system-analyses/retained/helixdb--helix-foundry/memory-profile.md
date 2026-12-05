---
type: agentic-system-analyses/types/agentic-system-memory-profile.md
description: "Memory profile of Helix Foundry at fa7bf4d: ontology versions, carried review decisions, saved extraction work, thread history, agent-written pieces, labels and use-case assessments; engine internals opaque"
run-id: AAS-2026-12-05-helix-foundry-91ed8e9c4ea7-01
source-identity: "https://github.com/helixdb/helix-foundry"
reviewed-boundary: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
memory-comparison:
  version: 2
  scope: "Included: material that Foundry's own code retains through use and delivers to a later engine call, model call, agent tool call or person who then acts: ontology versions and the current-version pointer; a waiting generation's opaque engine turn state, questions and answers; review decisions and each load's copied decision list; graph loads with facts and held claims in HelixDB; saved per-document extraction work; Analyst question records; Founder thread transcripts and the CLI helper's resumed session and history-in-words; API-source pieces sent by agents and apps; Founder version suggestions; self-healing findings and dismissals; review labels; model review advice; company research rows; use-case runs and their assessments; and the write, maintenance and read-back routes over them. Excluded: Founder's shipped system prompt and other static code; shipped sample extractions (static shipped data); stored document reads as an acquisition product recorded for lineage only; connector sync, Slack feed and enrichment internals (data ingestion); HelixDB's internal storage and indexing; hosted Helix retention; and the ontology-agent engine's internals, which are an access gap. The automation worker's retention between runs is included but uninspected."
  axes:
    storage_substrate:
      assessment: partial
      units:
        - scope: "MySQL-held retained records: ontology versions and current pointer, generation turn state and questions, review decisions and load decision lists, Analyst question records, Founder transcripts, API-source piece batches, suggestions, heal findings and dismissals, review labels, review advice, company research rows, use-case runs and assessments"
          assessment: known
          findings:
            - value: rdbms
              basis: wired
              records: [runtime.md#rt-obj-ontology-version, runtime.md#rt-obj-turn-state, runtime.md#rt-obj-review-decision, memory.md#mem-obj-load-decision-list, memory.md#mem-obj-analyst-question, runtime.md#rt-obj-founder-transcript, memory.md#mem-obj-event-piece, memory.md#mem-obj-version-suggestions, runtime.md#rt-obj-heal-finding, epistemic.md#epi-obj-review-label, runtime.md#rt-obj-review-advice, memory.md#mem-obj-company-research, memory.md#mem-obj-use-case-run]
              note: "Each record names MySQL tables written by Foundry's store or workers at the implementation layer. The engine's turn state is an opaque payload, but its substrate is a MySQL column; encoding opacity does not change substrate."
          records: [runtime.md#rt-obj-ontology-version, runtime.md#rt-obj-turn-state, runtime.md#rt-obj-review-decision, memory.md#mem-obj-load-decision-list, memory.md#mem-obj-analyst-question, runtime.md#rt-obj-founder-transcript, memory.md#mem-obj-event-piece, memory.md#mem-obj-version-suggestions, runtime.md#rt-obj-heal-finding, epistemic.md#epi-obj-review-label, runtime.md#rt-obj-review-advice, memory.md#mem-obj-company-research, memory.md#mem-obj-use-case-run]
          note: "Complete for the named MySQL objects; each record states its table."
        - scope: "Graph loads: facts, held claims, reviews and evidence quotes written into HelixDB"
          assessment: known
          findings:
            - value: graph
              basis: wired
              records: [runtime.md#rt-obj-load, epistemic.md#epi-obj-held-claim]
              note: "Loads are HelixDB graph writes; Foundry's review-card code reads held-claim reviews from the load at the implementation layer, while the engine's write semantics are contract-level. HelixDB internals are excluded."
          records: [runtime.md#rt-obj-load, epistemic.md#epi-obj-held-claim]
          note: "The substrate is known; graph-internal indexing is outside the boundary and is not a storage-substrate question."
        - scope: "Object-storage blobs: saved per-document extraction artifacts and API-source piece table snapshots and documents"
          assessment: known
          findings:
            - value: files
              basis: wired
              records: [memory.md#mem-obj-extraction-artifact, memory.md#mem-obj-event-piece]
              note: "Artifacts are stored under a path prefix in the data bucket and staged as files into the job directory; piece snapshots and documents live in object storage. Classified as files because they are path-keyed blobs, not a queryable service object."
          records: [memory.md#mem-obj-extraction-artifact, memory.md#mem-obj-event-piece, memory.md#mem-rte-extraction-replay]
          note: "Storage and staging are implementation; artifact content is opaque, which affects form, not substrate."
        - scope: "The CLI helper's own resumed Claude Code or Codex session on the owner's computer"
          assessment: uninspected
          findings: []
          records: [memory.md#mem-rte-helper-history, runtime.md#rt-cmp-agent-host]
          note: "The records locate the session in the CLI's own storage on the owner's computer, outside the target; its substrate was not inspected, which prevents classifying the retained session store."
      records: [runtime.md#rt-obj-ontology-version, runtime.md#rt-obj-turn-state, runtime.md#rt-obj-review-decision, memory.md#mem-obj-load-decision-list, memory.md#mem-obj-analyst-question, runtime.md#rt-obj-founder-transcript, memory.md#mem-obj-event-piece, memory.md#mem-obj-version-suggestions, runtime.md#rt-obj-heal-finding, epistemic.md#epi-obj-review-label, runtime.md#rt-obj-review-advice, memory.md#mem-obj-company-research, memory.md#mem-obj-use-case-run, runtime.md#rt-obj-load, epistemic.md#epi-obj-held-claim, memory.md#mem-obj-extraction-artifact, memory.md#mem-rte-extraction-replay, memory.md#mem-rte-helper-history, runtime.md#rt-cmp-agent-host]
      note: "Foundry's retained memory is MySQL rows, HelixDB graph loads and object-storage files. Partial because the CLI helper's own session store is included as a read-back source but uninspected."
    representational_form:
      assessment: partial
      units:
        - scope: "Symbolic retained records consumed by Foundry code rules: review decisions and load decision lists, review labels, heal findings and dismissals, the current-version pointer, review advice option and evidence ids"
          assessment: known
          findings:
            - value: symbolic
              basis: wired
              records: [runtime.md#rt-obj-review-decision, memory.md#mem-obj-load-decision-list, epistemic.md#epi-obj-review-label, runtime.md#rt-obj-heal-finding, runtime.md#rt-bap-current-version, runtime.md#rt-obj-review-advice, memory.md#mem-rte-decision-carry, epistemic.md#epi-rte-band-precision]
              note: "Fixed code consumes localized fields: the graph worker filters decisions against the version's types, the precision SQL bands labels, dismissal rules compare support, and the pointer selects a version."
          records: [runtime.md#rt-obj-review-decision, memory.md#mem-obj-load-decision-list, epistemic.md#epi-obj-review-label, runtime.md#rt-obj-heal-finding, runtime.md#rt-bap-current-version, runtime.md#rt-obj-review-advice, memory.md#mem-rte-decision-carry, epistemic.md#epi-rte-band-precision]
          note: "Complete for the named symbolic records and their code consumers."
        - scope: "Ontology version definitions: structured TOML and JSON items with embedded natural-language descriptions"
          assessment: known
          findings:
            - value: symbolic
              basis: wired
              records: [runtime.md#rt-obj-ontology-version, memory.md#mem-rte-decision-carry]
              note: "The definition is structured mappings and types; Foundry's graph worker parses the version's types to decide which decisions it still takes."
            - value: natural-language
              basis: claimed
              records: [runtime.md#rt-obj-ontology-version]
              note: "Descriptions inside the version are read by the engine's models; that consumption is engine-internal and known only from the contract."
          records: [runtime.md#rt-obj-ontology-version, memory.md#mem-rte-decision-carry]
          note: "The mixed object is split by consumption path: symbolic for code, natural language for engine models."
        - scope: "Text delivered to models or people: Founder transcripts and helper history, Analyst question and answer text, recalled piece text, suggestion prompts, company research, use-case requests and answers, review advice rationale"
          assessment: known
          findings:
            - value: natural-language
              basis: wired
              records: [runtime.md#rt-obj-founder-transcript, memory.md#mem-rte-helper-history, memory.md#mem-obj-analyst-question, memory.md#mem-obj-event-piece, memory.md#mem-obj-version-suggestions, memory.md#mem-obj-company-research, memory.md#mem-obj-use-case-run, runtime.md#rt-obj-review-advice]
              note: "Foundry delivers this text into model messages, tool outputs or pages, where interpretation gives it consequence."
            - value: symbolic
              basis: wired
              records: [runtime.md#rt-obj-founder-transcript, memory.md#mem-obj-analyst-question, epistemic.md#epi-obj-analyst-answer, memory.md#mem-obj-use-case-run]
              note: "The same objects carry symbolic parts: transcript tool-call blocks, answer citations and typed queries, and recorded use-case calls."
          records: [runtime.md#rt-obj-founder-transcript, memory.md#mem-rte-helper-history, memory.md#mem-obj-analyst-question, epistemic.md#epi-obj-analyst-answer, memory.md#mem-obj-event-piece, memory.md#mem-obj-version-suggestions, memory.md#mem-obj-company-research, memory.md#mem-obj-use-case-run, runtime.md#rt-obj-review-advice]
          note: "Mixed objects are split into their natural-language and symbolic parts."
        - scope: "Graph loads: facts and held-claim records with document quotes"
          assessment: known
          findings:
            - value: symbolic
              basis: wired
              records: [epistemic.md#epi-obj-held-claim, runtime.md#rt-obj-load]
              note: "Foundry's review-card code reads held claims as records with keys, places, suggested links and scores."
            - value: natural-language
              basis: wired
              records: [epistemic.md#epi-obj-held-claim, runtime.md#rt-rte-review-advice]
              note: "Statements and quotes are shown on cards to people and sent to the verify model for advice."
          records: [runtime.md#rt-obj-load, epistemic.md#epi-obj-held-claim, runtime.md#rt-rte-review-advice]
          note: "Classified at Foundry's consumption paths; the engine's own graph reads are contract-level."
        - scope: "Opaque engine payloads: generation turn state and saved extraction artifacts"
          assessment: not-determinable
          findings: []
          records: [runtime.md#rt-obj-turn-state, memory.md#mem-obj-extraction-artifact]
          note: "Foundry stores and returns both without reading them; their encoding and the engine's consumption are engine-defined and outside the boundary, so no form can be assigned."
      records: [runtime.md#rt-obj-review-decision, memory.md#mem-obj-load-decision-list, epistemic.md#epi-obj-review-label, runtime.md#rt-obj-heal-finding, runtime.md#rt-bap-current-version, runtime.md#rt-obj-review-advice, memory.md#mem-rte-decision-carry, epistemic.md#epi-rte-band-precision, runtime.md#rt-obj-ontology-version, runtime.md#rt-obj-founder-transcript, memory.md#mem-rte-helper-history, memory.md#mem-obj-analyst-question, epistemic.md#epi-obj-analyst-answer, memory.md#mem-obj-event-piece, memory.md#mem-obj-version-suggestions, memory.md#mem-obj-company-research, memory.md#mem-obj-use-case-run, runtime.md#rt-obj-load, epistemic.md#epi-obj-held-claim, runtime.md#rt-rte-review-advice, runtime.md#rt-obj-turn-state, memory.md#mem-obj-extraction-artifact]
      note: "Symbolic and natural-language forms are both supported; no retained material is parametric. Partial because the engine's opaque turn state and extraction artifacts cannot be classified."
    lineage:
      assessment: partial
      units:
        - scope: "Person- or caller-supplied retained content: review decisions and their load copies, decision withdrawals, review labels, heal dismissals, revision edits and given generation answers"
          assessment: known
          findings:
            - value: authored
              basis: wired
              records: [runtime.md#rt-obj-review-decision, memory.md#mem-obj-load-decision-list, memory.md#mem-rte-decision-withdraw, epistemic.md#epi-obj-review-label, runtime.md#rt-rte-heal-audit, runtime.md#rt-rte-version-promotion, runtime.md#rt-rte-ontology-generation]
              note: "Each is written directly from a settle, label, dismissal, edit or answer request; load copies are copies of those authored decisions."
          records: [runtime.md#rt-obj-review-decision, memory.md#mem-obj-load-decision-list, memory.md#mem-rte-decision-withdraw, epistemic.md#epi-obj-review-label, runtime.md#rt-rte-heal-audit, runtime.md#rt-rte-version-promotion, runtime.md#rt-rte-ontology-generation]
          note: "Complete for the named authored objects; who the caller is belongs to write agency."
        - scope: "Model- or engine-produced retained products: ontology drafts, turn state and recommended default answers, saved extraction artifacts, Analyst question results, suggestions, heal findings, review advice, company research"
          assessment: known
          findings:
            - value: other-compiled
              basis: wired
              records: [runtime.md#rt-obj-ontology-version, runtime.md#rt-rte-overdue-defaults, memory.md#mem-obj-extraction-artifact, memory.md#mem-obj-analyst-question, memory.md#mem-obj-version-suggestions, runtime.md#rt-obj-heal-finding, runtime.md#rt-obj-review-advice, memory.md#mem-obj-company-research]
              note: "Foundry stores outputs of engine calls or its own direct model calls over goals, documents, schemas, cards or fetched web pages. The derivation paths are wired; engine-internal transformations stay opaque."
          records: [runtime.md#rt-obj-ontology-version, runtime.md#rt-rte-overdue-defaults, memory.md#mem-obj-extraction-artifact, memory.md#mem-obj-analyst-question, memory.md#mem-obj-version-suggestions, runtime.md#rt-obj-heal-finding, runtime.md#rt-obj-review-advice, memory.md#mem-obj-company-research]
          note: "A known derivation path does not resolve what the engine did inside it."
        - scope: "Externally sourced retained data: graph loads built from company tables and documents, and API-source pieces sent by agents or apps"
          assessment: known
          findings:
            - value: imported
              basis: wired
              records: [runtime.md#rt-rte-graph-load, memory.md#mem-obj-event-piece, memory.md#mem-rte-agent-remember]
              note: "The graph worker stages company tables and documents for the engine; pieces arrive byte for byte from an external caller."
            - value: other-compiled
              basis: wired
              records: [runtime.md#rt-rte-graph-load, epistemic.md#epi-rte-verifier-holding]
              note: "Document facts and held claims in a load are produced by the engine's extract and verify models; the path is wired, the transformation is contract-level."
          records: [runtime.md#rt-rte-graph-load, epistemic.md#epi-rte-verifier-holding, memory.md#mem-obj-event-piece, memory.md#mem-rte-agent-remember]
          note: "How an external agent derived a piece before sending it is outside the boundary; Foundry's own admission is import."
        - scope: "Trace-derived retained material: Founder transcripts and helper history built from them, and use-case runs with their assessments"
          assessment: known
          findings:
            - value: trace-extracted
              basis: wired
              records: [runtime.md#rt-obj-founder-transcript, memory.md#mem-rte-helper-history, memory.md#mem-obj-use-case-run, memory.md#mem-rte-use-case-assessment]
              note: "The transcript is the recorded session with tool results cut at 16 KiB; helper history is a text-only cut of it; use-case runs record an external agent's calls and answer, and the stored assessment derives from that record."
          records: [runtime.md#rt-obj-founder-transcript, memory.md#mem-rte-helper-history, memory.md#mem-obj-use-case-run, memory.md#mem-rte-use-case-assessment]
          note: "Complete for the named trace-derived objects."
        - scope: "Content of the CLI helper's own resumed session"
          assessment: uninspected
          findings: []
          records: [memory.md#mem-rte-helper-history]
          note: "What the CLI retains in its own session is outside the target and was not inspected, which prevents stating its derivation."
      records: [runtime.md#rt-obj-review-decision, memory.md#mem-obj-load-decision-list, memory.md#mem-rte-decision-withdraw, epistemic.md#epi-obj-review-label, runtime.md#rt-rte-heal-audit, runtime.md#rt-rte-version-promotion, runtime.md#rt-rte-ontology-generation, runtime.md#rt-obj-ontology-version, runtime.md#rt-rte-overdue-defaults, memory.md#mem-obj-extraction-artifact, memory.md#mem-obj-analyst-question, memory.md#mem-obj-version-suggestions, runtime.md#rt-obj-heal-finding, runtime.md#rt-obj-review-advice, memory.md#mem-obj-company-research, runtime.md#rt-rte-graph-load, epistemic.md#epi-rte-verifier-holding, memory.md#mem-obj-event-piece, memory.md#mem-rte-agent-remember, runtime.md#rt-obj-founder-transcript, memory.md#mem-rte-helper-history, memory.md#mem-obj-use-case-run, memory.md#mem-rte-use-case-assessment]
      note: "All four lineages are present. Partial because the CLI's own session content is uninspected."
    behavioral_authority:
      assessment: partial
      units:
        - scope: "Current-version pointer and version definition at later loads, questions, audits and the decision carry"
          assessment: known
          findings:
            - value: routing
              basis: wired
              records: [runtime.md#rt-bap-current-version, runtime.md#rt-obj-ontology-version]
              note: "The pointer selects which version's mappings determine what is loaded and what can be asked."
            - value: validation
              basis: wired
              records: [memory.md#mem-rte-decision-carry]
              note: "The graph worker checks each decision against the version's types and leaves out those the version no longer takes."
          records: [runtime.md#rt-bap-current-version, runtime.md#rt-obj-ontology-version, memory.md#mem-rte-decision-carry]
          note: "Distinct consumers keep distinct findings."
        - scope: "Review decisions and load decision lists at the engine's Extract, Foundry's selector and Founder's reads"
          assessment: known
          findings:
            - value: enforcement
              basis: claimed
              records: [runtime.md#rt-bap-review-decisions, memory.md#mem-rte-decision-carry]
              note: "Per the contract, sent decisions resolve names, set values, release held claims and withdraw releases in the load the engine writes; engine application is uninspectable."
            - value: enforcement
              basis: wired
              records: [memory.md#mem-rte-decision-carry]
              note: "Foundry's selector itself leaves a rejected claim's releases out of what is sent."
            - value: knowledge
              basis: wired
              records: [epistemic.md#epi-rte-rule-suggestion, runtime.md#rt-rte-review-settlement]
              note: "Saved decisions feed the site's precedent suggestion to a reviewing person, and Founder reads them through a tool for a name's earlier choices."
          records: [runtime.md#rt-bap-review-decisions, memory.md#mem-rte-decision-carry, epistemic.md#epi-rte-rule-suggestion, runtime.md#rt-rte-review-settlement]
          note: "The engine-side override is claimed; Foundry-side exclusion and advisory delivery are wired."
        - scope: "Review labels through the band-precision aggregate at the confident_claim rule and the reviewing person"
          assessment: known
          findings:
            - value: validation
              basis: wired
              records: [epistemic.md#epi-bap-band-precision, epistemic.md#epi-rte-batch-approval]
              note: "The band's Wilson lower bound over labels is the criterion deciding whether a held claim's card may join a batch release."
            - value: knowledge
              basis: wired
              records: [epistemic.md#epi-rte-rule-suggestion, epistemic.md#epi-bap-band-precision]
              note: "The measured share right is shown as a per-card suggestion with its counts."
          records: [epistemic.md#epi-obj-review-label, epistemic.md#epi-rte-band-precision, epistemic.md#epi-bap-band-precision, epistemic.md#epi-rte-batch-approval, epistemic.md#epi-rte-rule-suggestion, epistemic.md#epi-abs-certified-acceptance]
          note: "Labels never reach the engine's acceptance gate; a person still confirms every batch."
        - scope: "Conversation history at later model calls: Founder transcript, helper session and history, Founder tool reads of stored questions"
          assessment: known
          findings:
            - value: knowledge
              basis: wired
              records: [runtime.md#rt-bap-thread-history, runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, memory.md#mem-obj-analyst-question]
              note: "Foundry builds the model messages from stored turns, and tools return stored answers as data; compliance is unobserved."
          records: [runtime.md#rt-bap-thread-history, runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, memory.md#mem-obj-analyst-question]
          note: "Natural-language context within a thread or through a tool."
        - scope: "Material pushed into engine calls whose consumer effect the records state: Analyst history and goal at Ask, saved extraction work at Extract, given and code-defaulted generation answers at Turn"
          assessment: known
          findings:
            - value: knowledge
              basis: claimed
              records: [memory.md#mem-bap-analyst-history, runtime.md#rt-rte-analyst-ask, memory.md#mem-bap-replayed-extraction]
              note: "Foundry delivers history, goal and staged artifacts; per the contract the Ask model reads history as context and replayed work supplies a document's facts. Engine use is uninspectable, and the replay condition is an unresolved conflict."
            - value: instruction
              basis: claimed
              records: [runtime.md#rt-rte-overdue-defaults, runtime.md#rt-rte-ontology-generation]
              note: "Answers, including code-defaulted ones, are said to steer the next drafting turn; how the engine applies them is internal."
          records: [memory.md#mem-bap-analyst-history, runtime.md#rt-rte-analyst-ask, memory.md#mem-bap-replayed-extraction, memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-overdue-defaults, runtime.md#rt-rte-ontology-generation]
          note: "Complete for the named delivered parts: delivery is wired, and the force at the engine consumer is contract-level. The opaque turn state is a separate unit."
        - scope: "Opaque engine turn state returned to the engine at the next Turn of a waiting generation"
          assessment: not-determinable
          findings: []
          records: [runtime.md#rt-obj-turn-state, runtime.md#rt-rte-ontology-generation]
          note: "Foundry stores the state and sends it back as it came without reading or transforming it; the records state no consumer effect for it, so its force at the engine cannot be classified. This prevents saying whether retained session state routes, instructs or informs the next drafting turn."
        - scope: "Agent- and person-facing reads of retained products: recalled pieces, review advice, heal findings and dismissals, suggestions, use-case assessments, company research at the goal call, held claims on cards"
          assessment: known
          findings:
            - value: knowledge
              basis: wired
              records: [memory.md#mem-bap-recalled-pieces, runtime.md#rt-rte-review-advice, runtime.md#rt-rte-heal-audit, memory.md#mem-rte-suggestion-feed, memory.md#mem-rte-use-case-assessment, memory.md#mem-rte-research-goal, epistemic.md#epi-obj-held-claim]
              note: "Each is delivered as advice, evidence or context to an agent, a model call or a person; none decides an action without a person."
            - value: enforcement
              basis: wired
              records: [runtime.md#rt-rte-heal-audit]
              note: "A retained dismissal hides its finding from delivery until a later audit finds twice the support or another spelling."
            - value: ranking
              basis: wired
              records: [memory.md#mem-rte-suggestion-feed]
              note: "Open unmatched findings' support counts order which five become setup suggestions."
          records: [memory.md#mem-bap-recalled-pieces, runtime.md#rt-rte-review-advice, runtime.md#rt-rte-heal-audit, memory.md#mem-rte-suggestion-feed, memory.md#mem-rte-use-case-assessment, memory.md#mem-rte-research-goal, epistemic.md#epi-obj-held-claim]
          note: "Distinct effects on the same retained parts keep distinct findings."
        - scope: "Automation steps' use of retained material between runs"
          assessment: uninspected
          findings: []
          records: [runtime.md#rt-clm-workflow-approval]
          note: "The automation worker was not inspected; whether a step receives earlier runs' results, and with what force, cannot be stated."
      records: [runtime.md#rt-bap-current-version, runtime.md#rt-obj-ontology-version, memory.md#mem-rte-decision-carry, runtime.md#rt-bap-review-decisions, epistemic.md#epi-rte-rule-suggestion, runtime.md#rt-rte-review-settlement, epistemic.md#epi-obj-review-label, epistemic.md#epi-rte-band-precision, epistemic.md#epi-bap-band-precision, epistemic.md#epi-rte-batch-approval, epistemic.md#epi-abs-certified-acceptance, runtime.md#rt-bap-thread-history, runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, memory.md#mem-obj-analyst-question, memory.md#mem-bap-analyst-history, runtime.md#rt-rte-analyst-ask, memory.md#mem-bap-replayed-extraction, memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-overdue-defaults, runtime.md#rt-rte-ontology-generation, runtime.md#rt-obj-turn-state, memory.md#mem-bap-recalled-pieces, runtime.md#rt-rte-review-advice, runtime.md#rt-rte-heal-audit, memory.md#mem-rte-suggestion-feed, memory.md#mem-rte-use-case-assessment, memory.md#mem-rte-research-goal, epistemic.md#epi-obj-held-claim, runtime.md#rt-clm-workflow-approval]
      note: "Knowledge, routing, validation, enforcement, ranking and instruction are supported; no inspected retained part has learning authority. Partial because the opaque engine turn state's force is not determinable and automation steps' read of retained material is uninspected."
    write_agency:
      assessment: partial
      units:
        - scope: "Person-decided admissions through the site: single and batch settles, decision withdrawal, version promotion and revision edits, given generation answers, review labels, heal dismissals, Founder card clicks"
          assessment: known
          findings:
            - value: manual
              basis: wired
              records: [runtime.md#rt-rte-review-settlement, epistemic.md#epi-rte-batch-approval, memory.md#mem-rte-decision-withdraw, runtime.md#rt-rte-version-promotion, epistemic.md#epi-rte-spot-check-labelling, runtime.md#rt-rte-heal-audit, workflow.md#wf-rte-click-execute]
              note: "Each write follows a person's explicit choice of the content: a settle, a confirm after unticking, a deletion, a version choice, a verdict, a dismissal or a click on a Foundry-drawn card."
          records: [runtime.md#rt-rte-review-settlement, epistemic.md#epi-rte-batch-approval, memory.md#mem-rte-decision-withdraw, runtime.md#rt-rte-version-promotion, epistemic.md#epi-rte-spot-check-labelling, runtime.md#rt-rte-heal-audit, workflow.md#wf-rte-click-execute, runtime.md#rt-rte-founder-action-card]
          note: "Complete for the site paths; MCP paths to the same operations are a separate unit."
        - scope: "Code-rule adoption without a per-content decision: first-draft autoload, overdue default answers, automation steps running owner-approved action classes"
          assessment: known
          findings:
            - value: automatic
              basis: wired
              records: [runtime.md#rt-rte-first-draft-autoload, runtime.md#rt-rte-overdue-defaults, runtime.md#rt-rte-founder-action-card]
              note: "Choosing load_when_ready, letting a deadline pass or approving a spec is a workflow start, not approval of the draft, the defaults or the step's action."
          records: [runtime.md#rt-rte-first-draft-autoload, runtime.md#rt-rte-overdue-defaults, runtime.md#rt-rte-founder-action-card]
          note: "Code admits the content."
        - scope: "Worker and model writes of derived products: stored drafts, graph loads, saved extraction artifacts, Analyst question records, Founder transcripts and helper session ids, suggestions, heal findings, review advice, company research, use-case assessments"
          assessment: known
          findings:
            - value: automatic
              basis: wired
              records: [runtime.md#rt-rte-ontology-generation, runtime.md#rt-rte-graph-load, memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-analyst-ask, runtime.md#rt-obj-founder-transcript, memory.md#mem-rte-helper-history, memory.md#mem-rte-suggestion-feed, runtime.md#rt-rte-heal-audit, runtime.md#rt-rte-review-advice, memory.md#mem-rte-research-goal, memory.md#mem-rte-use-case-assessment]
              note: "Workers and handlers store model or engine output after parse or shape checks, with no person deciding the content."
          records: [runtime.md#rt-rte-ontology-generation, runtime.md#rt-rte-graph-load, memory.md#mem-rte-extraction-replay, memory.md#mem-obj-extraction-artifact, runtime.md#rt-rte-analyst-ask, runtime.md#rt-obj-founder-transcript, memory.md#mem-rte-helper-history, memory.md#mem-rte-suggestion-feed, runtime.md#rt-rte-heal-audit, runtime.md#rt-rte-review-advice, memory.md#mem-rte-research-goal, memory.md#mem-rte-use-case-assessment]
          note: "Complete for the named write mechanisms."
        - scope: "API-source piece sends by external MCP agents through helix_foundry_send_pieces"
          assessment: known
          findings:
            - value: automatic
              basis: wired
              records: [memory.md#mem-rte-agent-remember, memory.md#mem-clm-remember-later]
              note: "The calling agent decides content; admission is identity, schema and size only, and no person confirms piece content."
          records: [memory.md#mem-rte-agent-remember, memory.md#mem-clm-remember-later]
          note: "The send tool is explicitly unconfirmed."
        - scope: "Piece sends under a user's connector-management identity or a source send token by an unspecified sender"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-event-piece, memory.md#mem-rte-agent-remember]
          note: "The records name a user, a send-token holder or an agent under either identity as senders; generic caller identity does not establish whether a person decided the content, so manual versus automatic admission cannot be stated for these sends."
        - scope: "MCP ConfirmByCaller execution of settle_review, set_current_version, create_load, generate_ontology and answer_generation_questions"
          assessment: partial
          findings:
            - value: automatic
              basis: wired
              records: [runtime.md#rt-rte-mcp-execute]
              note: "When the client cannot elicit a form, the calling agent receives and spends the confirmation itself: the agent's word stands."
          records: [runtime.md#rt-rte-mcp-execute, workflow.md#wf-obj-confirmation-binding]
          note: "Unresolved: on the elicitation branch, whether a person answers depends on the client, and whether a hosted MCP session carries a person depends on the excluded host's OAuth; manual control there cannot be stated."
      records: [runtime.md#rt-rte-review-settlement, epistemic.md#epi-rte-batch-approval, memory.md#mem-rte-decision-withdraw, runtime.md#rt-rte-version-promotion, epistemic.md#epi-rte-spot-check-labelling, runtime.md#rt-rte-heal-audit, workflow.md#wf-rte-click-execute, runtime.md#rt-rte-founder-action-card, runtime.md#rt-rte-first-draft-autoload, runtime.md#rt-rte-overdue-defaults, runtime.md#rt-rte-ontology-generation, runtime.md#rt-rte-graph-load, memory.md#mem-rte-extraction-replay, memory.md#mem-obj-extraction-artifact, runtime.md#rt-rte-analyst-ask, runtime.md#rt-obj-founder-transcript, memory.md#mem-rte-helper-history, memory.md#mem-rte-suggestion-feed, runtime.md#rt-rte-review-advice, memory.md#mem-rte-research-goal, memory.md#mem-rte-use-case-assessment, memory.md#mem-rte-agent-remember, memory.md#mem-clm-remember-later, memory.md#mem-obj-event-piece, runtime.md#rt-rte-mcp-execute, workflow.md#wf-obj-confirmation-binding]
      note: "Both manual and automatic admission are wired. Partial because the MCP elicitation branch and piece sends under generic user or token identity leave human control unresolved."
    curation_operations:
      assessment: partial
      units:
        - scope: "Raising a version to current and held claims into the graph: person promotion, first-draft autoload, single and batch release"
          assessment: known
          findings:
            - value: promote
              basis: wired
              records: [runtime.md#rt-rte-version-promotion, runtime.md#rt-rte-first-draft-autoload, runtime.md#rt-rte-review-settlement, epistemic.md#epi-rte-batch-approval]
              note: "A version moves from stored to current; a held claim moves from review into the current load through a resend. The engine's write of the release is contract-level."
          records: [runtime.md#rt-rte-version-promotion, runtime.md#rt-rte-first-draft-autoload, runtime.md#rt-rte-review-settlement, epistemic.md#epi-rte-batch-approval]
          note: "Complete for the named promotion paths."
        - scope: "Revision of an existing version by put and remove edits"
          assessment: known
          findings:
            - value: evolve
              basis: wired
              records: [runtime.md#rt-rte-version-promotion]
              note: "Edits to a parent definition are stored as a new manual version; the parent stays available for rollback. Revise's dry-run is engine-side."
          records: [runtime.md#rt-rte-version-promotion]
          note: "The revision route is implemented on Foundry's side."
        - scope: "Withdrawing reliance while keeping records: decision withdrawal, stale and rejected decisions left out of the carry, heal dismissals, suggestions for a no-longer-current version"
          assessment: known
          findings:
            - value: invalidate
              basis: wired
              records: [memory.md#mem-rte-decision-withdraw, memory.md#mem-rte-decision-carry, runtime.md#rt-rte-heal-audit, memory.md#mem-rte-suggestion-feed]
              note: "A withdrawn release becomes a withdraw row; decisions the version no longer takes are omitted and counted stale; a dismissed finding is hidden but kept with its support; a stale suggestion row is finished as failed."
          records: [memory.md#mem-rte-decision-withdraw, memory.md#mem-rte-decision-carry, runtime.md#rt-rte-heal-audit, memory.md#mem-rte-suggestion-feed]
          note: "Complete for the named invalidation rules."
        - scope: "Forgetting by retention limits: the 200-message transcript cap and turn state dropped at a generation's end"
          assessment: known
          findings:
            - value: decay
              basis: wired
              records: [runtime.md#rt-obj-founder-transcript, runtime.md#rt-rte-ontology-generation]
              note: "Older transcript messages are deleted; the opaque turn state is dropped at a terminal outcome."
          records: [runtime.md#rt-obj-founder-transcript, runtime.md#rt-rte-founder-turn, runtime.md#rt-rte-ontology-generation]
          note: "Per-call stubbing and budgeted dropping change only the delivered view, not retained memory, and are not counted here."
        - scope: "Self-healing audit grouping of a load's reviews into stored findings"
          assessment: known
          findings:
            - value: consolidate
              basis: claimed
              records: [runtime.md#rt-rte-heal-audit, runtime.md#rt-obj-heal-finding]
              note: "Per the contract the audit groups reviews by canonical name and counts support, with no model; Foundry stores the findings and lets each complete audit replace earlier open ones."
          records: [runtime.md#rt-rte-heal-audit, runtime.md#rt-obj-heal-finding]
          note: "The grouping itself is engine code outside the boundary."
        - scope: "Saved extraction work failing to replay after an engine, prompt, model or document change"
          assessment: known
          findings:
            - value: invalidate
              basis: claimed
              records: [memory.md#mem-rte-extraction-replay]
              note: "Foundry comments state that replay fails under those changes while the artifact is kept; the decision is the engine's. The replay condition is an unresolved conflict with the runtime route."
          records: [memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-graph-load]
          note: "Contract-level evidence only."
        - scope: "Engine-side maintenance of loads: document removal and source-window expiry"
          assessment: known
          findings:
            - value: decay
              basis: claimed
              records: [epistemic.md#epi-rte-verifier-holding, runtime.md#rt-rte-graph-load]
              note: "Per contract, a removed document's facts have confidence recomputed and orphan facts deleted; documents leaving a source window are expired from loads."
          records: [epistemic.md#epi-rte-verifier-holding, runtime.md#rt-rte-graph-load]
          note: "Engine-internal; no implementation evidence."
        - scope: "Model-written suggestions and use-case assessments over retained inputs"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-rte-suggestion-feed, memory.md#mem-rte-use-case-assessment]
          note: "The suggest prompt and parser were not read and Assess is engine-internal; whether their outputs create claims absent from their inputs cannot be established, so synthesis is neither asserted nor excluded."
        - scope: "Automation steps' maintenance of retained material"
          assessment: uninspected
          findings: []
          records: [runtime.md#rt-clm-workflow-approval]
          note: "The automation worker was not inspected."
      records: [runtime.md#rt-rte-version-promotion, runtime.md#rt-rte-first-draft-autoload, runtime.md#rt-rte-review-settlement, epistemic.md#epi-rte-batch-approval, memory.md#mem-rte-decision-withdraw, memory.md#mem-rte-decision-carry, runtime.md#rt-rte-heal-audit, memory.md#mem-rte-suggestion-feed, runtime.md#rt-obj-founder-transcript, runtime.md#rt-rte-founder-turn, runtime.md#rt-rte-ontology-generation, runtime.md#rt-obj-heal-finding, memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-graph-load, epistemic.md#epi-rte-verifier-holding, memory.md#mem-rte-use-case-assessment, runtime.md#rt-clm-workflow-approval]
      note: "Promote, evolve, invalidate and decay are wired; consolidate and further invalidate and decay are claimed for engine-side routes. No dedup was found beyond replace-by-id key collisions. Partial because model-written products are not determinable and automation is uninspected."
    read_back_direction:
      assessment: partial
      units:
        - scope: "Code-selected delivery into later model and engine calls: Founder transcript, helper session and history, Analyst history and goal, decision carry, extraction replay, turn state and answers, current-version selection"
          assessment: known
          findings:
            - value: push
              basis: wired
              records: [runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, runtime.md#rt-rte-analyst-ask, memory.md#mem-rte-decision-carry, memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-ontology-generation, runtime.md#rt-bap-current-version]
              note: "Foundry code selects and supplies the retained material with each call; the consumer does not request it."
          records: [runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, runtime.md#rt-rte-analyst-ask, memory.md#mem-rte-decision-carry, memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-ontology-generation, runtime.md#rt-bap-current-version]
          note: "Complete for the named code-selected chains."
        - scope: "Code-selected delivery to a person on a page: suggestions, review advice, band precision on cards, heal findings"
          assessment: known
          findings:
            - value: push
              basis: wired
              records: [memory.md#mem-rte-suggestion-feed, runtime.md#rt-rte-review-advice, epistemic.md#epi-rte-band-precision, runtime.md#rt-rte-heal-audit]
              note: "Pages show the selected retained items without the person asking for them; a sent suggestion then enters Founder as the person's message."
          records: [memory.md#mem-rte-suggestion-feed, runtime.md#rt-rte-review-advice, epistemic.md#epi-rte-band-precision, epistemic.md#epi-bap-band-precision, runtime.md#rt-rte-heal-audit]
          note: "Complete for the named page deliveries."
        - scope: "Requested reads: piece recall, Founder tool reads of questions, decisions and versions, use-case assessment reads, the goal call's read of stored research"
          assessment: known
          findings:
            - value: pull
              basis: wired
              records: [memory.md#mem-rte-pieces-recall, memory.md#mem-obj-analyst-question, runtime.md#rt-rte-review-settlement, memory.md#mem-rte-use-case-assessment, memory.md#mem-rte-research-goal]
              note: "The agent's tool arguments or the request's named id fulfil the consumer's request; no automatic selector supplies them."
          records: [memory.md#mem-rte-pieces-recall, memory.md#mem-obj-analyst-question, runtime.md#rt-rte-review-settlement, memory.md#mem-rte-use-case-assessment, memory.md#mem-rte-research-goal]
          note: "Complete for the named pull routes."
        - scope: "The Analyst's tool loop over the load inside the engine"
          assessment: known
          findings:
            - value: pull
              basis: claimed
              records: [runtime.md#rt-rte-analyst-ask]
              note: "Per the contract the engine's ask model runs a tool loop over a read-only proxy; the loop itself is engine-internal."
          records: [runtime.md#rt-rte-analyst-ask]
          note: "Doctrine-level only."
        - scope: "Automation steps' read of earlier runs"
          assessment: uninspected
          findings: []
          records: [runtime.md#rt-clm-workflow-approval]
          note: "The automation worker was not inspected; whether a step receives earlier results is unknown."
      records: [runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, runtime.md#rt-rte-analyst-ask, memory.md#mem-rte-decision-carry, memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-ontology-generation, runtime.md#rt-bap-current-version, memory.md#mem-rte-suggestion-feed, runtime.md#rt-rte-review-advice, epistemic.md#epi-rte-band-precision, epistemic.md#epi-bap-band-precision, runtime.md#rt-rte-heal-audit, memory.md#mem-rte-pieces-recall, memory.md#mem-obj-analyst-question, runtime.md#rt-rte-review-settlement, memory.md#mem-rte-use-case-assessment, memory.md#mem-rte-research-goal, runtime.md#rt-clm-workflow-approval]
      note: "Push and pull both exist. Partial because the automation worker's read-back is uninspected."
    read_back_signal:
      assessment: partial
      units:
        - scope: "Thread-scoped push of conversation material: Founder transcript, helper session resume and history, Analyst history"
          assessment: known
          findings:
            - value: identifier
              basis: wired
              records: [runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, runtime.md#rt-rte-analyst-ask]
              note: "Trigger is each call of a thread's turn or question; the thread id, and the CLI session id for resume, select the delivered turns."
            - value: coarse
              basis: wired
              records: [runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, memory.md#mem-bap-analyst-history]
              note: "Within the thread, recency and budget cut the material: a token budget and 200-message cap, a 12,000-character cap, the five newest answered turns."
          records: [runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, runtime.md#rt-rte-analyst-ask, memory.md#mem-bap-analyst-history]
          note: "Targeted selection and budget filtering are kept as separate findings."
        - scope: "Push of carried state into engine calls: decision carry, extraction replay, turn state, current version, Analyst goal"
          assessment: known
          findings:
            - value: identifier
              basis: wired
              records: [memory.md#mem-rte-decision-carry, memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-ontology-generation, runtime.md#rt-bap-current-version, runtime.md#rt-rte-analyst-ask]
              note: "Graph jobs, turns and questions trigger selection by load and document ids, a refreshed document's recorded state or sample SHA-256, the generation id, the current-version pointer and the version's generation."
            - value: inferred-lexical
              basis: wired
              records: [memory.md#mem-rte-decision-carry]
              note: "Resolve aliases are added when a staged document's words name the alias's name."
          records: [memory.md#mem-rte-decision-carry, memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-ontology-generation, runtime.md#rt-bap-current-version, runtime.md#rt-rte-analyst-ask]
          note: "No embedding selection exists in Foundry's own code."
        - scope: "Push to a person on pages: suggestions and setup items, review advice, band precision on cards, heal findings"
          assessment: known
          findings:
            - value: identifier
              basis: wired
              records: [memory.md#mem-rte-suggestion-feed, runtime.md#rt-rte-review-advice, runtime.md#rt-rte-heal-audit]
              note: "A page read selects the current version's suggestion row, a card's stored advice while its choices are unchanged, and the current load's findings."
            - value: coarse
              basis: wired
              records: [memory.md#mem-rte-suggestion-feed, epistemic.md#epi-rte-band-precision]
              note: "Setup takes at most five open findings ordered by support; a card receives the precision of its verifier-score band, pooled over the ontology."
          records: [memory.md#mem-rte-suggestion-feed, runtime.md#rt-rte-review-advice, runtime.md#rt-rte-heal-audit, epistemic.md#epi-rte-band-precision]
          note: "Complete for the named page pushes."
        - scope: "Selection the engine performs over delivered decisions, history, saved work and state"
          assessment: not-determinable
          findings: []
          records: [runtime.md#rt-cmp-ontology-agent, memory.md#mem-abs-vector-retrieval]
          note: "Engine internals are an access gap; the embedding-retrieval absence covers Foundry and the contract only, so any engine-side selection signal is unknown."
        - scope: "Automation steps' selection of earlier run material"
          assessment: uninspected
          findings: []
          records: [runtime.md#rt-clm-workflow-approval]
          note: "Not inspected."
      records: [runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, runtime.md#rt-rte-analyst-ask, memory.md#mem-bap-analyst-history, memory.md#mem-rte-decision-carry, memory.md#mem-rte-extraction-replay, runtime.md#rt-rte-ontology-generation, runtime.md#rt-bap-current-version, memory.md#mem-rte-suggestion-feed, runtime.md#rt-rte-review-advice, runtime.md#rt-rte-heal-audit, epistemic.md#epi-rte-band-precision, runtime.md#rt-cmp-ontology-agent, memory.md#mem-abs-vector-retrieval, runtime.md#rt-clm-workflow-approval]
      note: "Foundry's push selection is identifier, coarse and one lexical alias rule; no inferred-embedding or inferred-judgment selector was found in its code. Partial because engine-internal and automation selection are unresolved."
    trace_learning:
      assessment: partial
      units:
        - scope: "Use-case run traces assessed by the engine's Assess and stored for later readers"
          assessment: known
          findings:
            - value: "yes"
              basis: wired
              records: [memory.md#mem-rte-use-case-assessment, memory.md#mem-obj-use-case-run]
              note: "The ask worker automatically assesses each finished run from its recorded calls and answer, stores the assessment, and the Usage page and MCP use-case tools deliver it to people and external agents as untrusted context. No Foundry route acts on it automatically, and activation is unobserved."
          records: [memory.md#mem-rte-use-case-assessment, memory.md#mem-obj-use-case-run, epistemic.md#epi-obj-workflow-assessment]
          note: "A qualifying automatic trace-fed write with a retained result and later consumers; improvement is not required and not shown."
        - scope: "Founder transcript and helper history in backend/agent"
          assessment: known
          findings:
            - value: "no"
              basis: wired
              records: [memory.md#mem-abs-founder-memory-store, runtime.md#rt-rte-founder-turn]
              note: "Founder has no code path writing derived memory across threads, and its compaction is rebuilt per call rather than stored; the bounded absence covers backend/agent."
          records: [memory.md#mem-abs-founder-memory-store, runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history]
          note: "Raw transcript retention alone does not qualify."
        - scope: "Role model parameters under Foundry's operation"
          assessment: known
          findings:
            - value: "no"
              basis: wired
              records: [runtime.md#rt-abs-weight-updates]
              note: "No fine-tuning or training path exists in backend, site or agent host."
          records: [runtime.md#rt-abs-weight-updates, runtime.md#rt-cmp-workspace-models]
          note: "Provider-side training is outside the absence's scope."
        - scope: "Saved extraction work replayed by later Extracts"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-extraction-artifact, memory.md#mem-bap-replayed-extraction]
          note: "The artifact records model work and is reused, but its content and replay are engine-defined and no evidenced absence bounds a qualifying derived write here."
        - scope: "Analyst question records delivered as history to later questions"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-analyst-question, memory.md#mem-bap-analyst-history]
          note: "Stored answers are re-sent as plain-text history built per call; no record establishes a derived durable artifact or bounds its absence."
        - scope: "API-source pieces written by external agents"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-rte-agent-remember, memory.md#mem-clm-remember-later]
          note: "The tool invites agents to record what they learned, decided or did, but whether a send is an automatic trace-fed write depends on the external agent, outside the boundary."
        - scope: "Engine-internal writes: drafting turn state and load writing"
          assessment: not-determinable
          findings: []
          records: [runtime.md#rt-obj-turn-state, runtime.md#rt-cmp-ontology-agent]
          note: "Opaque engine state and writes cannot be classified."
        - scope: "Self-healing findings written automatically from a load's reviews by the engine's Audit and consumed by setup suggestions and people"
          assessment: not-determinable
          findings: []
          records: [runtime.md#rt-rte-heal-audit, runtime.md#rt-obj-heal-finding, memory.md#mem-rte-suggestion-feed]
          note: "The memory member lists this as a trace-fed transformation with a retained result and later consumers, but the input is the engine's extraction reviews, whose status as activity traces the records do not settle, and the Audit grouping is contract-level only. Neither a qualifying write nor its bounded absence is established."
        - scope: "The CLI helper's own resumed Claude Code or Codex session on the owner's computer"
          assessment: uninspected
          findings: []
          records: [memory.md#mem-rte-helper-history, runtime.md#rt-cmp-agent-host]
          note: "What the CLI writes into its own session and later resumes is outside the inspected code; whether it derives durable guidance from the turns cannot be stated."
        - scope: "Automation steps' retention between runs"
          assessment: uninspected
          findings: []
          records: [runtime.md#rt-clm-workflow-approval]
          note: "The automation worker was not inspected."
      records: [memory.md#mem-rte-use-case-assessment, memory.md#mem-obj-use-case-run, epistemic.md#epi-obj-workflow-assessment, memory.md#mem-abs-founder-memory-store, runtime.md#rt-rte-founder-turn, memory.md#mem-rte-helper-history, runtime.md#rt-abs-weight-updates, runtime.md#rt-cmp-workspace-models, memory.md#mem-obj-extraction-artifact, memory.md#mem-bap-replayed-extraction, memory.md#mem-obj-analyst-question, memory.md#mem-bap-analyst-history, memory.md#mem-rte-agent-remember, memory.md#mem-clm-remember-later, runtime.md#rt-obj-turn-state, runtime.md#rt-cmp-ontology-agent, runtime.md#rt-rte-heal-audit, runtime.md#rt-obj-heal-finding, memory.md#mem-rte-suggestion-feed, runtime.md#rt-cmp-agent-host, runtime.md#rt-clm-workflow-approval]
      note: "One wired \"yes\" unit supports a system-wide \"yes\"; the two local \"no\" units are bounded absences and do not appear in the system union. Partial because several candidate routes, including heal findings, are not determinable and the CLI session and automation are uninspected; use-case assessment is not established as the only qualifying route."
    trace_source:
      assessment: partial
      units:
        - scope: "Input to the use-case assessment write: the run's request, recorded calls and answer"
          assessment: known
          findings:
            - value: tool-traces
              basis: wired
              records: [memory.md#mem-rte-use-case-assessment, memory.md#mem-obj-use-case-run]
              note: "Calls made with the run's id are recorded and sent to Assess."
            - value: trajectories
              basis: wired
              records: [memory.md#mem-rte-use-case-assessment, memory.md#mem-obj-use-case-run]
              note: "Assess consumes the linked request, call sequence and answer of one run as a multi-step record."
          records: [memory.md#mem-rte-use-case-assessment, memory.md#mem-obj-use-case-run]
          note: "Both source values name content the write consumes."
        - scope: "Inputs to unresolved candidate routes: saved extraction work, Analyst history, agent-written pieces, engine-internal writes, load reviews behind heal findings"
          assessment: not-determinable
          findings: []
          records: [memory.md#mem-obj-extraction-artifact, memory.md#mem-obj-analyst-question, memory.md#mem-rte-agent-remember, runtime.md#rt-obj-turn-state, runtime.md#rt-rte-heal-audit]
          note: "Their trace-learning status is not determinable, so their trace sources cannot be classified."
        - scope: "Inputs to the CLI helper's own session"
          assessment: uninspected
          findings: []
          records: [memory.md#mem-rte-helper-history]
          note: "The CLI's own session storage is outside the inspected code."
        - scope: "Automation steps' inputs"
          assessment: uninspected
          findings: []
          records: [runtime.md#rt-clm-workflow-approval]
          note: "Not inspected."
      records: [memory.md#mem-rte-use-case-assessment, memory.md#mem-obj-use-case-run, memory.md#mem-obj-extraction-artifact, memory.md#mem-obj-analyst-question, memory.md#mem-rte-agent-remember, runtime.md#rt-obj-turn-state, runtime.md#rt-rte-heal-audit, memory.md#mem-rte-helper-history, runtime.md#rt-clm-workflow-approval]
      note: "The one established qualifying route consumes tool traces and trajectories. Partial because unresolved candidate routes' sources stay open; these two values are not shown to exhaust the system's trace sources."
---

# Helix Foundry memory profile

## Comparison rationale

**Scope.** The profile classifies what Foundry's own code retains and later
delivers. The ontology-agent engine is an access gap
([RT-CMP-ontology-agent](runtime.md#rt-cmp-ontology-agent)). Every value whose
consumer or transformation is inside the engine is therefore `claimed`, even
where Foundry's delivery to the engine is wired. Founder's system prompt is
shipped static code, not memory. Shipped sample extractions are excluded as
static shipped data. Their provenance remains open in
[MEM-OBJ-extraction-artifact](memory.md#mem-obj-extraction-artifact).

**Supersessions applied.** The reconciliation supersedes MEM-OBJ-review-label
by [EPI-OBJ-review-label](epistemic.md#epi-obj-review-label),
EPI-OBJ-company-research by
[MEM-OBJ-company-research](memory.md#mem-obj-company-research),
EPI-RTE-company-research by
[MEM-RTE-research-goal](memory.md#mem-rte-research-goal), and
EPI-RTE-workflow-assess by
[MEM-RTE-use-case-assessment](memory.md#mem-rte-use-case-assessment). The
profile cites only the canonical records. No value changes, because each pair
agrees on the findings used here.

**Unresolved conflicts that bound values.** The replay condition for saved
extraction work is disputed between
[RT-RTE-graph-load](runtime.md#rt-rte-graph-load) and
[MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay). This keeps
the replay `knowledge` authority and `invalidate` curation at `claimed`, and
leaves replay's trace-learning status not determinable. The second conflict
concerns what enters the Analyst's frame. The `push`, `identifier` and
`claimed` `knowledge` values for that frame are supported by the Analyst
history alone. The push of the generation goal rests on the memory analyst's
annotation on [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask); the runtime
and workflow members do not state it, so the set does not say with one voice
that the goal crosses into the frame.

**Corrections in this round.**

- *Engine turn state split out.* Behavioral authority previously grouped the
  opaque turn state ([RT-OBJ-turn-state](runtime.md#rt-obj-turn-state)) into a
  `known` unit, although its force was not classified. It is now a separate
  `not-determinable` unit. The answers and other pushed material keep their
  `claimed` findings.
- *Piece senders.* The records name users, send-token holders and agents as
  senders ([MEM-OBJ-event-piece](memory.md#mem-obj-event-piece)). Only agent
  sends through the MCP tool are classed `automatic`. Sends under a generic
  user or token identity form a `not-determinable` unit, because caller
  identity alone does not establish a person's decision.
- *Trace-learning inventory.* Heal findings derived from load reviews
  ([RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit)) now have a
  `not-determinable` unit: the memory member calls the path trace-fed, but
  the reviews are engine extraction records and the Audit is contract-level.
  The CLI helper's own session has an `uninspected` unit. Use-case assessment
  is therefore the only established qualifying route, not the only route.

**Non-obvious mappings.**

- *Object storage as `files`.* Saved artifacts and piece snapshots are
  path-keyed blobs, and Foundry stages them as files. They are not a
  provider-held service object.
- *Decisions as `enforcement` and `validation`.* A release permits, and a
  reject excludes, a held claim's write. The version's types act as the
  criterion that decides whether a decision is still sent.
- *Labels as `validation`.* The Wilson bound over pooled labels is the
  criterion that admits a card to batch release. Labels have no `learning`
  authority, because they never update the engine's gate
  ([EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance)).
- *Dismissals as `enforcement` and `invalidate`.* A retained dismissal
  suppresses delivery of its finding while keeping it.
- *Excluded from curation.* Per-call transcript compaction and the band
  precision aggregate are read-time views, not stored transformations. They
  are excluded from curation. Replace-by-id for pieces is a key collision,
  not dedup.
- *Use-case assessments as trace learning `"yes"`.* The write is automatic,
  fed by recorded agent runs, and retained. Later consumers receive it as
  context, and the type requires no improvement for that. Its sources are
  tool traces and trajectories.
- *Local trace-learning `"no"` values.* Founder's transcript path
  ([MEM-ABS-founder-memory-store](memory.md#mem-abs-founder-memory-store)) and
  model weights ([RT-ABS-weight-updates](runtime.md#rt-abs-weight-updates))
  have local `"no"` values. Both are bounded absences and are suppressed from
  the system union by the `"yes"`.

**Missing facts preventing stronger assessments.** These facts are missing:

- The CLI helper's own session store and content.
- The engine's turn state, its force at the next Turn, artifact encoding,
  selection and curation.
- Whether load reviews count as activity traces for the heal-finding write.
- Who decides piece content when a user identity or send token sends it.
- The suggest prompt and parser, and whether Assess output synthesizes new
  claims.
- Whether a person answers MCP elicitation, and whether hosted sessions carry
  a person.
- The automation worker's retention and read-back.

No execution traces exist, so no value is `observed`.

**Source reads.** None. Every value comes from the accepted records.
