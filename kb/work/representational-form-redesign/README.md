# Redesigning representational form: notation, governing reference and decomposition class

Posed by the operator on 2026-12-09 during the opacity and intermediate-parts investigation ([symbolic specification does not guarantee affordable inspection](../../theory/symbolic-specification-does-not-guarantee-affordable-inspection.md)).

## The problem

In [axes of artifact analysis](../../theory/axes-of-artifact-analysis.md), [representational form](../../theory/definitions/representational-form.md) exists to tell an architect how a retained behavior-shaping artifact encodes its commitments so review evidence, editing granularity, invalidation, and rollback follow how the artifact actually acts.

Under [ADR 124](../../reference/adr/124-retire-unique-operational-semantics-as-the-form-criterion.md), `representational-form.md` currently derives the three forms (`natural-language`, `formal-symbolic` / `symbolic`, `distributed-parametric`) from two path-relative questions: (1) whether the consumer on the path addresses separately identifiable units, and (2) whether users hold consumers to a governing reference from which a formal semantics could be derived. Mapping out the actual consumption paths across code, binaries, prompts, and weights exposes three structural defects in that definition:

1. **Digital triviality at the processor / runtime layer.** Under the current definition, LLM weights are `distributed-parametric` on the "interpreter path" and `formal-symbolic` on the "runtime path" (because CUDA kernels execute deterministic arithmetic on addressed float operands). On a digital processor, *every* stored object — neural weights, a stripped binary, a JPEG, an audio buffer — consists of addressed words transformed mechanistically by hardware instructions. Trying to separate symbolic code from neural weights by whether elementary execution addresses rule-governed units collapses at the processor level.
2. **A governance change disguised as a representation change.** When a system pins an LLM checkpoint and decoding procedure and adopts that package as the reference for an operation, not a single byte of the prompt, weight tensor, or forward pass changes — only a conformance and blame convention changes. Yet the current definition flips the English prompt's representational form from `natural-language` to `formal-symbolic` ("opaque code"). Defending that classification against ordinary reading consumes roughly half of `representational-form.md` in subtleties and misuse warnings, and forces at least eight downstream theory notes on code extraction, context scoping, and continual learning to append repeated exception clauses (*"except adoption-based codification, which does not expose readable rules, add scope, or remove inference cost"*).
3. **Erasing the programming-language versus fixed-LLM distinction inside form.** Grouping a Python validator, a prompt under a pinned LLM, and float tensors on a GPU under `formal-symbolic` erases the structural distinction that makes programming languages inspectable and editable in the first place: **exposed task-level intermediate parts** ("source code" — expressions, types, functions, modules with narrow interfaces) sitting between elementary processor operations and whole-system behavior. At the low level, a stripped binary and a fixed LLM forward pass are both mechanistic processor executions without exposed intermediate parts; the difference is that a stripped binary was compiled from source code, whereas trained weights were optimized directly at the elementary parameter level and may have no faithful source-code form at all.

## The selected design

The operator selected Option E on 2026-12-09 and refined it in conversation the same day. Four definitions replace the single path-relative definition:

- **Representational form** is the notation an operative part is written in, meaning its syntax only. No semantics is part of the form. It is an informal label with fuzzy boundaries, and it answers "what do I edit?". Name the layer: JSON text and the tensor it encodes have different edit units. If the bytes alone do not distinguish opcodes from weights, describe the byte layout. The three labels are not exhaustive.
- **Governing reference** is what a consumer is held to: nothing, a specification, or an adopted implementation. It settles conformance and failure diagnosis and does not change the form.
- **Recursive decomposition** describes a system by parts, local rules and their composition. An atom is where that description stops splitting. A checked rule may cover just one input; an observed output alone is not such a rule. Whether the rules settle a question with sufficient warrant and within budget determines the class for the case.
- **Decomposition class** reports what an inspector can answer from those rules for an artifact under a given consumer: exactly, within a warranted bound on exceptions, or neither. The prediction comes from the rules, not the class label. An established idealized answer can be reported before a final class is assigned if a specific affordable exact route remains unchecked.

Opacity is no longer a separate question. *Opaque* for a question and budget names the opaque class.

The three defects above are answered as follows. Weights under a tensor runtime stay `distributed-parametric`, because the runtime is a governing reference and not a notation. A prompt under an adopted model package stays `natural-language` and keeps its class, because adoption changes only the governing reference. A validator may settle whether a field is present exactly. Reading a prompt by its clauses warrants an idealized answer only if departures measured with the clauses together fall within the question's tolerance. A checkpoint can be opaque even when its primitive operations are known, if no warranted rules settle the question within budget.

## Workshop files

### `current/`: the selected design

- [adr-draft.md](./current/adr-draft.md) — the ADR draft for Option E, which would supersede ADR 124. Not in force.
- [recursive-decomposition.md](./current/recursive-decomposition.md) — candidate definition of the analysis the classes are a verdict about, split out of the class definition.
- [representational-form.md](./current/representational-form.md) — candidate replacement for [`kb/theory/definitions/representational-form.md`](../../theory/definitions/representational-form.md): form defined by notation alone.
- [decomposition-class.md](./current/decomposition-class.md) — candidate definition of the new term, with the selection rule and the restricted-decoder example.
- [governing-reference.md](./current/governing-reference.md) — candidate definition, split out of the form definition.
- [Sound abstractions withhold answers while idealizations accept bounded errors](./current/sound-abstractions-withhold-answers-while-idealizations-accept-errors.md) — claim-note candidate: a proved sound abstraction withholds answers and is never wrong, while an idealized decomposition answers with bounded errors.
- [Probe decodability does not establish a causal part in weights](./current/probe-decodability-does-not-establish-a-causal-part-in-weights.md) — claim-note candidate: four rungs of evidence a constructed decomposition of weights must climb.
- [Opacity and budget material](./current/opacity-and-budget-material.md) — staging file for existing theory notes: the budget's costs, the two gaps, what each class tells an evaluator, and the boundary cases.
- [English prompt idealization material](./current/english-prompt-idealization-material.md) — staging file for `english-can-approximate-a-model-defined-prompt-language.md`: the selected class of consumers and semantic leakage.
- [Migration staging](./current/migration-staging.md) — the two-stage plan and the file counts.

### Workshop root: how the design was reached

- [Considered solutions](./considered-solutions.md) — the status quo and Options A to E, with the test cases and the reasons Option E was selected.
- [Test cases from sources](./source-test-cases.md) — interval analysis and the hidden-state swap, written against Option D. History.
- [ADR 146 draft](./adr-draft.md) — written for Option D. Superseded within the workshop by the Option E draft, [current/adr-draft.md](./current/adr-draft.md).
- [Consequences and migration map](./consequences.md) — written for Option D. Superseded by the migration staging; its inventory of affected notes is still a starting list.

## Constraints that still hold

- **No loss of the prompt-semantics diagnosis split.** The replacement must preserve the distinction in [prompting changes failure diagnosis with the semantic reference](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md). The governing reference carries it.
- **Keep prompts, code and weights distinct.** Name the notation at the layer being edited; do not infer a role from an ambiguous layout. The class distinguishes cases by what answers a question.
- **Scope of `codification`.** [Codification](../../theory/definitions/codification.md) moves an operation into `formal-symbolic` form under a mechanical consumer, which can make the enforced condition exactly predictable within budget. Adopting a model package is not codification.
- **Coordinated adoption.** `representational-form.md`, `codification.md`, `constraining.md` and `addressable-theory.md` are active root vocabulary in `AGENTS.md`. Stage 1 of the migration staging lands the four definitions and an ADR together. `prompting-changes-failure-diagnosis-with-the-semantic-reference.md` carries a brief that needs operator amendment before the note is edited.

## Decisions reversed on 2026-12-09

The earlier locked decisions for Option D no longer hold where they conflict with the selected design:

- Form is not defined by the decomposition a notation supplies, and recursive decomposition is not defined inside the form definition. The first moved to decomposition class, and recursive decomposition has its own definition.
- Opacity is not a separately defined term. *Opaque* is the name of the third decomposition class.
- English wording alone does not establish how a clerk will act. A behavioral prediction from those instructions is idealized only where the clerk's departures are bounded for the use. Changing only the executor never changes the form: the instructions stay `natural-language`, and rewriting them for a mechanism produces a new artifact.
- The four-field record in [axes of artifact analysis](../../theory/axes-of-artifact-analysis.md) keeps representational form as the notation. Whether it adds the class is open.

## Open

- Whether analysis records add a decomposition class beside the form, and with what default question. The operator deferred this on 2026-12-09; it does not block adoption.
- Two sources that would test the wording independently, listed in [migration staging](./current/migration-staging.md): translation validation and statecharts.

Decided on 2026-12-09 and recorded in the [ADR draft](./current/adr-draft.md): the third class is named *opaque*; `AGENTS.md` keeps representational form and adds rows for decomposition class and recursive decomposition; governing reference is not registered at first.

## What closes the workshop

1. An accepted ADR superseding or amending ADR 124, with the four definitions adopted and the notes that draw predictions from a form label restated, as staged in [migration staging](./current/migration-staging.md).
2. Promotion or folding of the supporting notes in `current/`.
3. Deletion of this workshop directory and removal of its entry from [`kb/work/README.md`](../README.md).

Commits for this investigation carry `Workshop: kb/work/representational-form-redesign`.
