---
type: types/type-spec.md
name: type-spec
description: Authoring and validation contract for path-valued Commonplace type specifications
schema: ./type-spec.schema.yaml
---

# Type spec

A type-spec doc is the authoring and validation contract for one Commonplace artifact type. Artifact frontmatter, or a directory’s `ARTIFACT.yaml`, stores this doc's path under a KB root in `type:`, such as `types/note.md` for a global type or `reference/types/adr.md` for a collection-local one ([collections and types](../reference/collections-and-types.md)), and this file serves several consumers differently: an author writing a new instance reads it for what to write, someone unfamiliar with the type reads it for what to expect from an instance before opening one, and the validator and the type-conformance reviewer — specified below — read it to check conformance.

## Required Frontmatter

- `type`: `types/type-spec.md`. The root type spec is self-referential and uses the same value.
- `name`: short human-facing type name.
- `description`: retrieval description for the type contract.
- `schema`: file-relative path (`./<name>.schema.yaml`) to the `.schema.yaml` file that validates artifacts of this type, or `null` when the type has no schema. A library type spec may use only the file-relative form.

A type spec carries no `tags`; the schema rejects the field. Type specs are structural contracts, not knowledge, so they never enter tag membership.

## Validation Contract

Two systems check conformance to a type — split by mechanical vs. judgment, not frontmatter vs. body — and a type-spec author writes for both without mixing them:

- **The deterministic validator** mechanically applies [formal-symbolic](../theory/definitions/representational-form.md) rules to check properties such as frontmatter fields, enums, path patterns, and syntactic body shape (required headings, section counts, date formats) — whatever the named `.schema.yaml` can statically specify (e.g. `review-gate.schema.yaml` requires `## Failure mode`/`## Test` headings). It parses structure; it never judges meaning. **Not everything it reports comes from your schema:** a type also inherits a base contract it does not declare and cannot opt out of (link health, verbatim-quote resolution, title and slug limits), and may register imperative rules a schema cannot express. A schema cannot *dereference* — it cannot follow a link and look inside the artifact it names — so those checks live outside it by necessity. Findings are labelled `[base]`, `[type: <name>]`, or `[schema]`; see the [validation contract](../reference/validation-contract.md).
- **The type-conformance review gate** checks the semantic half: everything about an instance that is not mechanically checkable and that the type adds — a `description`'s required shape, the body's required content, whether the body's claims hold up — judged against this file's body, read as [natural-language](../theory/definitions/representational-form.md) authoring instructions applied by an LLM reviewer ([ADR 038](../reference/adr/038-type-conformance-reviews-use-the-type-spec-as-the-gate.md)). It runs at review time, after the artifact exists, from the finished artifact alone.

Do not restate a schema rule in body text. The validator already enforces it, so the restatement adds no protection — it only spends the reviewer's judgment re-confirming something already guaranteed, instead of on the properties only a reviewer can check.

A directory type declares its members in an optional `layout` frontmatter
field: roles with their files and expected types, the roles each member takes
identity from and may cite, requiredness, and open or closed membership. Its
schema receives `{manifest, members}` rather than one parsed document and
constrains the manifest's instance metadata. Every member also receives
ordinary file validation. See the
[directory validation contract](../reference/validation-contract.md#directory-artifacts).

## Writing Shape

- Write the body as a **content contract**: checkable properties of a conforming instance, in a form the type-conformance gate can apply directly. Prefer "what a conforming instance contains or claims" over "how to produce one" — production process (which sources to gather, what steps to run, which skill to invoke) is invisible to the reviewer (see Validation Contract), so it belongs in a skill or instruction, linked rather than embedded. This split is aspirational: not every type has a companion skill yet, and some content quality is easiest to state as a light process nudge — but the closer the body stays to content, the more of it the review gate can actually enforce.
- A brief, explicitly non-binding example may illustrate how to satisfy a content requirement. State the requirement first; the example must add no obligation, and another method yielding a conforming artifact is equally valid. Keep required production steps and substantial procedures in linked instructions. Review judges the requirement, not whether the author used the example.
- State what the type is for, which consumer relies on it by type (validation, a `requires_type` review gate, a procedure parameter or output, or write-time loading plus conformance review for a sub-collection kind), and what that consumer requires beyond the nearest existing type — the same statement is what tells a reader what to expect from an instance before opening one ([ADR 144](../reference/adr/144-types-carry-portable-value-contracts-for-procedures.md)).
- Document the frontmatter fields (required and optional) as a reference for authors; the schema is the sole source of truth for requiredness. Keeping this table in sync with the schema does not require judging the adequacy of the field rules. Nothing automates the comparison today; that's a validator gap to note, not a reviewer criterion.
- When `schema` is non-null and implies body structure beyond `type`/`name`/`description`, include a `## Template` an authoring agent can copy. Following the template is what actually keeps a new instance schema-aligned in most cases — an author does not need to read the schema directly. For the corner cases the template doesn't cover, the validator's error messages guide the fix; that is where alignment is really enforced, not in the frontmatter table above.
- Add a `## Review` section only if the writing contract above is not enough to guide a reviewer on its own — e.g., the natural-language authoring instructions are narrative (background, comparisons, rationale) rather than a checklist. It restates the same criteria in reviewer-facing form, so it is a hand-sync obligation, not a one-time addition: nothing else catches it drifting from the body above.

## Template

````markdown
---
type: types/type-spec.md
name: {type-name}
description: "{Retrieval description for this type contract}"
schema: {./{type-name}.schema.yaml or null}
---

# {Type name}

{What this type is for, and when to choose it over a neighboring type.}

## Frontmatter

| Field | Required | Use |
|---|---:|---|
| `type` | Yes | `{this type spec's path under its KB root, such as types/{type-name}.md or <collection>/types/{type-name}.md}` |
| `description` | Yes | {retrieval description for instances of this type} |

## Template

```markdown
{a copyable frontmatter + body skeleton matching the schema}
```
````

---

Relevant Notes:

- [ADR 038 — Type-conformance reviews use the type spec as the gate](../reference/adr/038-type-conformance-reviews-use-the-type-spec-as-the-gate.md) — depends-on: the conformance wrapper's fallback (no `## Review` section needed) is what makes this file's body itself the operative test
- [ADR 144 — Types carry portable value contracts for procedures](../reference/adr/144-types-carry-portable-value-contracts-for-procedures.md) — depends-on: sets the consumer-binding admission boundary that Writing Shape requires each type spec to name
- [review architecture](../reference/review-architecture.md) — see-also: the code that renders the conformance wrapper and reads this file as gate text
- [representational form](../theory/definitions/representational-form.md) — rests-on: the validator applies stated rules; the LLM reviewer interprets stated criteria. This distinction describes the two consumption paths, not which questions either check can settle.
- [Checking retained results trades cost against reliance risk](../theory/checking-retained-results-trades-cost-against-reliance-risk.md) — rests-on: weighs the maintenance cost and drift risk of duplicated criteria and frontmatter/schema descriptions; Writing Shape selects when those copies are worth keeping
- [Document types state value invariants for procedure parameters](../theory/document-types-state-value-invariants-for-procedure-parameters.md) — rests-on: why a type contract must assert checkable invariants that producers establish and consumers rely on — applied here to the contract for type contracts themselves
