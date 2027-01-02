---
type: types/type-spec.md
name: agentic-system-synthesis
description: "The synthesizer's public account of one analysis run: retrieval description, bounded synthesis and limitations, retained as a set member"
schema: ./agentic-system-synthesis.schema.yaml
---

# Agentic system synthesis

The public account of one analysis run, written after the records have
passed independent verification. It is the set's `synthesis.md` member,
linked from the [overview](./agentic-system-analysis-overview.md). The
overview uses its retrieval description but does not copy its body. The
[record contract](../instructions/agentic-analysis-records.md) governs the
records it cites and what its findings may claim from evidence.

## Frontmatter

| Field | Required | Use |
|---|---:|---|
| `type` | Yes | `agentic-system-analyses/types/agentic-system-synthesis.md` |
| `description` | Yes | One sentence on the system's mechanism and limits, 50 to 250 characters; also the overview's retrieval description |
| `run-id` | Yes | The run's ID |
| `reviewed-boundary` | Yes | The run's immutable revision or capture identity |

## Bounded synthesis

`## Bounded synthesis` gives the evidence basis and boundary, architectural
characterization and claimed work, runtime map, only the discriminating
mechanisms this target needs, the representative workflow or its evidence gap,
scenario-relative assessment, and concrete
evidence or system changes that would alter the assessment. Where accepted members state an `update architecture:` or `loop
classification:` verdict for a class of changes, the synthesis carries that
verdict unchanged (including its governed decision, reasons and limits under
the record contract's controlled values), cites the route records the verdict
cites, and names the boundary if two verdicts differ only by boundary. Where a
memory- or workflow-declared change-admission route has no epistemic verdict
connected by reconciliation, state the recorded facts and carry a Limitations
row without composing a verdict. State
[self-improvement](../../theory/definitions/self-improving-system.md),
reflection, computational autonomy, `theory-builder conditions 1–4` and
`improved capacity` (preserving specific attribution to theory criticism where
claimed) only where an accepted member finding asserts, denies or qualifies
that property under its contract trigger, each at its own evidence status;
these are independent properties, not a grade or a ladder. One bounded sentence
citing the searched scope, or one shared Limitations row, suffices for
properties no member assessed (retaining any independently material finding
under its own trigger). It is organized around the system's operational
progression, not as concatenated analyst reports, and cites member records
rather than restating them. It gives no product ranking, generic adoption
advice, system-wide epistemic grade, Commonplace delta, or transfer
recommendation. For update-architecture, improved-capacity and
self-improvement findings it leads with the strongest supported contribution,
including partial results, then states the unresolved question, at the level
of the comparison actually performed. Its coverage, absence and uncertainty statements follow the record
contract's coverage and evidence-interpretation rules. The synthesis does not
strengthen supporting records. It preserves conditions whose omission changes
whether a mechanism operates, what it guarantees, or what the evidence
establishes.

The Bounded synthesis must read without the members' context. State its
evidence basis and boundary, and link the member records that support it so
a reader can inspect the underlying account. Every record citation resolves
in the members its layout role cites. Relative links resolve from `synthesis.md`
in the set directory.

## Limitations

`## Limitations` contains one row per limitation:

`limitation | affected SRC IDs and record citations | inspected boundary | conclusion prevented | evidence that would resolve it`

Every `Unresolved conflict:` in the reconciliation appears here, and so does
a record fault found during synthesis verification, with its prevented
conclusion. Every limit the report and profile verifications declare, and
on a correction every limit the synthesis verification declared, is carried
here with its record citations and analytical consequence; homogeneous
unestablished properties may share one row. `none` means the
whole set was checked and no limitation remains. A blocker also recorded in
a verification still has its analytical consequence stated here.

## Template

```markdown
---
type: agentic-system-analyses/types/agentic-system-synthesis.md
description: "{one sentence on the system's mechanism and limits}"
run-id: AAS-YYYY-MM-DD-system-slug-token-nn
reviewed-boundary: "{immutable revision or capture identity}"
---

# {System} synthesis

## Bounded synthesis

## Limitations
```
