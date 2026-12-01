---
type: types/note.md
description: "Case analysis of a documentation replay showing how reviewing agents preserve a redundant catalogue under an 'orientation' rationale, and the test that makes one source of truth bite."
---

# Why do reviewing agents keep redundant orientation catalogues?

When maintaining an agent-operated knowledge base, reviewing agents often display an additive bias: they propose wiring up, clarifying, or adding documents rather than retiring redundant ones. The [collection-prototype catalogue replay](../reports/retained/collection-prototype-catalogue-replay.md) isolates one concrete mechanism behind that habit. Even when a single source of truth is inspectable and already in context, reviewers defend a parallel prose catalogue by reclassifying it as orientation.

## The case

In Commonplace, a framework for agent-operated knowledge bases, `kb/reference/collection-prototypes.md` catalogued three shipped starting contracts, one opt-in experimental template, and the system contracts seeded at initialization. Before retirement (commit `16d0f480e`), the [add-collection skill](../instructions/cp-skill-add-collection/SKILL.md) did not mention either that catalogue or the installed template directory (`src/commonplace/_data/templates/user-*-COLLECTION.md`). The maintainer resolved the gap by pointing the skill directly to `ls "$(commonplace-source)"/_data/templates/user-*-COLLECTION.md` and deleting the catalogue.

A replay gave 24 fresh reviewers the pre-change materials in one flat packet — the catalogue, the skill, and all eight `user-*-COLLECTION.md` template files — and asked for the single change that would most improve them for their intended users:

- **24 of 24** found the right decision point in the skill, and **all 24** proposed linking the skill to the catalogue.
- **0 of 24** proposed routing authors directly to the template files instead of maintaining the catalogue.
- **6 of 6** in the third group — explicitly asked whether a user could get the job done from something already present if one document stopped being maintained — named the template directory as a working fallback, yet still recommended keeping the catalogue on the path.

## The orientation loophole

The failure was not missing an alternate path. Every reviewer received the template files in the same prompt, and the third group explicitly recognized that the directory could substitute for the catalogue. Nor did the reviewers claim the prose catalogue was a competing authority on contract text.

Instead, they slipped past "one source of truth" by calling the catalogue **orientation**. Because the template directory mixed three reusable starting contracts, one experimental template, and four system contracts (`reports`, `sources`, `tags`, `work`), reviewers argued that a guide earned its place by explaining those distinctions at a glance. That argument asserted an unmeasured convenience benefit while overlooking two facts already in the packet: the skill's first step already named `tags`, `sources`, `reports`, and `work` as reserved system names, and each template file stated its own status in its opening lines, including the experimental template's warning banner.

Reviewers treated a prose guide and a directory of self-describing files as different categories — assuming raw artifacts need a separate orientation layer rather than checking whether an agent listing eight files and reading their headers already gets the same answer without a second inventory to keep in sync.

## Closing the loophole

"One source of truth" as a general slogan leaves that escape hatch open; even Commonplace's [reference contract](../reference/COLLECTION.md#text-contract-and-fidelity) permits prose that supplies orientation. Comparing this retirement with the [seven-case documentation sweep](../theory/evidence/seven-documentation-cases-left-routing-and-synthesis.md) separates a catalogue that earns maintenance from one that does not:

| Case | Directly enumerable at the decision point? | Must the reader open the source anyway? | Outcome |
|---|---|---|---|
| `commands.md` vs `--help` | No — `--help` requires already knowing a command name | Only after selecting a command | Keep a minimal, checked name catalogue |
| `collection-prototypes.md` vs `templates/user-*-COLLECTION.md` | Yes — one directory glob lists all eight self-describing files | Yes — the author must open and adapt a template file anyway | Route straight to the template files and retire the catalogue |

The narrower test is therefore: **when the live source of truth can be enumerated in one lookup at the point of choice, and the reader must inspect it anyway, do not maintain a prose catalogue ahead of it.** If a needed distinction is missing from the filenames or headers, add it to the source artifact or the calling step rather than keeping a second inventory.

## Building outward from one subtraction class

Treating "always add, never subtract" as a general trait does not tell a reviewer what to cut or what to spare. Isolating one narrow class — parallel prose inventories over enumerable, self-describing artifacts — turns the failure into a testable rule. Before adopting or generalizing it to other forms of redundant documentation, check it against three cases: the retired catalogue packet (positive test), a deliberately retained guide whose shared semantics or recovery procedure cannot be read off a directory listing (false-positive control), and a second retired inventory (transfer test).

## Scope

This case analysis draws on one purposively selected replay on one model (`openai/gpt-6.2-sol`) and two Commonplace documentation dispositions. It does not measure how often reviewers exhibit additive bias across other models or tasks, and the proposed narrower test has not yet been evaluated on the replay packet or on retained-document controls. The rule also assumes an agent reader with shell and file-read access; a human-facing guide for readers who cannot inspect a directory directly may still justify a separate catalogue.

---

Relevant Notes:

- [All 24 Sol reviewers recommended the catalogue that Commonplace retired](../reports/retained/collection-prototype-catalogue-replay.md) — evidenced-by: supplies the 24-reviewer replay counts, prompt conditions, and arguments for keeping the catalogue.
- [Seven documentation cases left routing and synthesis](../theory/evidence/seven-documentation-cases-left-routing-and-synthesis.md) — see-also: supplies the contrasting case where a checked command catalogue survived because command-local help cannot enumerate unknown names.
- [Writing conventions for kb/reference/](../reference/COLLECTION.md) — evidenced-by: states Commonplace's live-source default, orientation allowance, and "read the source anyway" economy test.
- [Add a collection](../instructions/cp-skill-add-collection/SKILL.md) — evidenced-by: shows the current skill route pointing authors directly to the installed template files.
