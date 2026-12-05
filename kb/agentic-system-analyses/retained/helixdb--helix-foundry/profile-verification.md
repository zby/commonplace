---
type: agentic-system-analyses/types/agentic-system-verification.md
description: "Profile verification of the Helix Foundry memory profile at fa7bf4d4f5ff513aa4288d131555930bf87447dc, judged against the accepted runtime, memory, epistemic, workflow and reconciliation members"
run-id: AAS-2026-12-05-helix-foundry-91ed8e9c4ea7-01
reviewed-boundary: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
---

# Helix Foundry profile verification

## Verification

**What was checked.** I checked all ten axes of `memory-comparison`: their
units, findings, bases and assessments, plus the scope statement and the
Comparison rationale. Each was judged against the accepted runtime, memory,
epistemic and workflow members, with supersessions resolved through the
reconciliation. No refusal was supplied. The profile's answers and the
previous verification were treated as arguments, and every axis was judged
afresh. No source file was read. Every judgment below rests on the accepted
records.

**The previous blocker.** The earlier verification found that the
`behavioral_authority` unit for material pushed into engine calls was assessed
`known` although it included the opaque engine turn state, whose force was not
classified. The profile answered `corrected`. The answer holds. The unit's
scope now names Analyst history and goal, saved extraction work, and given and
code-defaulted answers. Its `claimed` `knowledge` and `instruction` findings
cite records that state a consumer effect for each of those parts
([MEM-BAP-analyst-history](memory.md#mem-bap-analyst-history),
[MEM-BAP-replayed-extraction](memory.md#mem-bap-replayed-extraction),
[RT-RTE-overdue-defaults](runtime.md#rt-rte-overdue-defaults)). The turn state
([RT-OBJ-turn-state](runtime.md#rt-obj-turn-state)) is now its own
`not-determinable` unit, with no findings. That matches the record, which
describes an opaque payload that Foundry neither reads nor transforms and
gives no consumer effect for it.

**The previous limits.** Two of the four earlier limits are now repaired in the
profile itself:

- *Piece senders.* The `write_agency` axis now splits agent sends through
  `helix_foundry_send_pieces`, classed `known` `automatic` from
  [MEM-RTE-agent-remember](memory.md#mem-rte-agent-remember), from sends under
  a generic user or send-token identity. The latter are `not-determinable`.
  This follows the type's rule that generic caller identity leaves control
  unresolved.
- *Trace-learning inventory.* Heal findings
  ([RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit)) now have a
  `not-determinable` `trace_learning` unit, and the CLI helper's own session
  has an `uninspected` unit. Both appear in `trace_source`. The axis note
  states that use-case assessment is the only established route, not the only
  route. That is faithfully scoped uncertainty, so it is neither a blocker nor
  a limit.

The two reconciliation conflicts are still unresolved in the records and are
carried below.

**Supersessions.** The profile cites only canonical records for the four
supersessions: labels, the company research object, the company research
route and the use-case assessment route. It cites
[EPI-OBJ-workflow-assessment](epistemic.md#epi-obj-workflow-assessment), which
is a contained part, not a superseded record. Its statement that no value
changes holds, because each pair agrees on the fields the profile uses.

**Scope.** The scope matches the memory member's included surfaces and
exclusions. Graph loads are included as what every consumer reads, which
matches the memory member's Core ideas. Shipped sample extractions and the
Founder system prompt are excluded as static shipped material. Stored document
reads are excluded as acquisition recorded for lineage. The automation worker
is kept as an included, uninspected part. The CLI helper's own session is kept
as included and `uninspected` rather than excluded. That is conservative and
does not imply coverage.

**Axis dispositions.**

- `storage_substrate`: supported. `rdbms`, `graph` and `files` match the
  storage fields of the cited objects. Classing path-keyed object-storage
  blobs that are staged into job directories as `files` is defensible from
  [MEM-OBJ-extraction-artifact](memory.md#mem-obj-extraction-artifact). The
  axis is `partial` because the helper session is `uninspected`.
- `representational_form`: supported. Mixed objects are split by consumption
  path, and the engine-read descriptions in a version are `claimed`. The turn
  state and the artifacts are `not-determinable`. A minor gap is not material:
  the symbolic question records inside
  [RT-OBJ-turn-state](runtime.md#rt-obj-turn-state) are not named in a
  symbolic unit, but `symbolic` is supported by other parts and the axis is
  `partial`.
- `lineage`: supported. Each of the four values cites records with matching
  lineage. The rationale says every value whose transformation is inside the
  engine is `claimed`. That overstates the profile's own practice:
  `other-compiled` for engine products is `wired`, because Foundry's receipt
  and storage of engine output is implementation. The `wired` finding is the
  correct one, and the sentence changes no value.
- `behavioral_authority`: supported. `routing` (the current-version pointer)
  and `validation` (version types filtering carried decisions) each match a
  wired consumer and effect. `enforcement` has two wired sources: rejects
  excluded from the carry, and dismissals suppressing delivery. Engine
  application of decisions is `claimed`. `ranking` comes from finding support
  ordering setup suggestions. `knowledge` and `claimed` `instruction` also
  match. Labels as `validation` fit the type: the Wilson bound decides whether
  a card is admissible to a batch
  ([EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval)). No
  `learning` authority is asserted, which is consistent with
  [EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance).
  The helper session sits inside a `known` `knowledge` unit even though its
  content is uninspected. I accept this, because the records fix its consumer
  and channel: the CLI model receives it as conversation context.
- `write_agency`: supported, with one local omission (a limit below). Manual
  site admissions are supported, including the batch confirm after unticking.
  Automatic code-rule adoption covers first-draft autoload, overdue defaults
  and automation steps; under the type, starting a workflow or approving a
  spec is not per-content approval. Worker writes, agent piece sends and the
  `partial` MCP unit are also supported. "Given generation answers" in the
  manual unit cite no record. The memory annotation on
  [RT-RTE-ontology-generation](runtime.md#rt-rte-ontology-generation) supports
  them, and `manual` is supported by other parts, so this is not material.
- `curation_operations`: supported. Promotion of versions and held claims is
  `promote`. Revision into a new version is `evolve`. Stale omission,
  dismissals and finished-as-failed suggestion rows are `invalidate`. The
  200-message cap and dropping the turn state are `decay`. Engine-side
  operations are `claimed`. Synthesis is `not-determinable`. Read-time views
  and replace-by-id are correctly excluded. Withdrawal is the weakest
  `invalidate` witness, but the value holds through the other parts.
- `read_back_direction`: supported. Code-selected push into model and engine
  calls, and push to people on pages, are kept apart from requested pulls. The
  Analyst tool loop is `claimed` pull.
- `read_back_signal`: supported. Each push unit names a trigger, a selector
  input and the selected part. Identifier matches are kept apart from recency
  and budget (`coarse`). The alias word-match in
  [MEM-RTE-decision-carry](memory.md#mem-rte-decision-carry) supports
  `inferred-lexical`. Engine-side selection is `not-determinable`, because
  [MEM-ABS-vector-retrieval](memory.md#mem-abs-vector-retrieval) bounds only
  Foundry and the contract.
- `trace_learning`: supported. The `"yes"` rests on
  [MEM-RTE-use-case-assessment](memory.md#mem-rte-use-case-assessment): an
  automatic, trace-fed, retained write that external agents later receive as
  context through MCP. The type requires no improvement for that. Both local
  `"no"` units are `known` and covered by bounded absences
  ([MEM-ABS-founder-memory-store](memory.md#mem-abs-founder-memory-store),
  [RT-ABS-weight-updates](runtime.md#rt-abs-weight-updates)), and they are
  suppressed from the system union. Several units are `not-determinable`:
  replay, Analyst history, pieces, heal findings and engine writes. That is
  faithful, because no record bounds or establishes a qualifying write for
  them. I considered Founder's dashboard auto-run
  ([RT-RTE-dashboard-autorun](runtime.md#rt-rte-dashboard-autorun)). It is
  current-turn task output, not a write fed by retained traces, and dashboards
  are outside the memory scope. So it does not undercut the Founder `"no"`.
- `trace_source`: supported. The one classified route consumes `tool-traces`
  and `trajectories`, namely a run's recorded calls linked with its request
  and answer. Unresolved candidate routes are `not-determinable` or
  `uninspected`.

**Outcome.** No blocker remains. Three findings are carried as limits: the two
unresolved reconciliation conflicts, and one local `write_agency` omission.

## Blockers

none

## Limits

- Unresolved replay conflict. [RT-RTE-graph-load](runtime.md#rt-rte-graph-load)
  states without condition that saved artifacts replay on resend with no model
  call. [MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay) finds,
  at the `doctrine/design` layer, that replay applies only to refreshes,
  resends owed for a settled name and sample loads. It also finds that replay
  fails when the engine, its prompts, its models or the document text change.
  The handed records do not settle which is right. Readers should withhold
  whether every resend avoids model spend. They should also not treat two
  `claimed` findings as settled facts: replay `knowledge` under
  `behavioral_authority`
  ([MEM-BAP-replayed-extraction](memory.md#mem-bap-replayed-extraction)) and
  replay-failure `invalidate` under `curation_operations`. The replay
  trace-learning unit stays `not-determinable`. All three axes are `partial`.
- Unresolved Analyst-frame conflict.
  [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn) and the workflow trace
  say the Analyst "sees only its own question and history". The memory
  annotation on [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask) finds that
  the version's ontology, mappings, draft, competency questions and a catalog
  are also sent, plus the generation goal for non-grantees. The profile
  includes the goal in its engine-push units for `behavioral_authority`,
  `read_back_direction` and `read_back_signal`. The values in those units
  (`push`, `identifier`, `claimed` `knowledge`) are supported by the Analyst
  history alone. Readers should withhold the set's single-voice claim that the
  generation goal crosses into the Analyst frame.
- Person-supplied messages are not classified under `write_agency`. The
  automatic unit "Worker and model writes of derived products" lists Founder
  transcripts. The memory member's authoring table names "the person and
  Founder's model" as authors of
  [RT-OBJ-founder-transcript](runtime.md#rt-obj-founder-transcript). The
  person's stored messages, and the question text of
  [MEM-OBJ-analyst-question](memory.md#mem-obj-analyst-question), are content
  a person supplies. Under the type, that is `manual` admission. No unit
  classifies those parts. The axis is `partial`, `manual` is already
  supported, and the `automatic` finding holds for the model-written blocks,
  so no emitted value is wrong. Readers should withhold the conclusion that
  all retained conversation content is admitted automatically.
