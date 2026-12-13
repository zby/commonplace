---
description: Maintain a tag guide after a local change, substantial growth or a missed route. Compare a blind reconstruction with the existing guide before reorganizing it.
type: types/instruction.md
---

# Maintain curated indexes

Help readers decide whether a topic fits and where to start, even when they do not know the KB's terms. Preserve the inclusion rule writers use to assign the tag. A curated head (`kb/tags/<tag>-README.md`) is a selective guide, not the membership list. A useful revision makes a reader's next choice easier without hiding another important route.

For the head size limits and split rules, see the [tag-readme type spec](../types/tag-readme.md).

## Choose the scope

- **Ordinary maintenance:** for a new or changed member, a stale phrase or a broken route, check the affected entries and their neighbors in step 2. No reconstruction is needed.
- **Substantial maintenance:** when growth, repeated misses or a new distinction calls the organization into question, use steps 1 and 2, including blind reconstruction and membership checks. Work on one head at a time.
- Use steps 3–5 only for a commissioned membership audit, split or hub change. A head edit does not authorize retagging, changing the topic boundary or revising member notes. Always finish with step 6.

## Steps

### 1. Inventory tags and sizes

In the Commonplace checkout, run this from the repository root. It discovers member artifacts by collection and includes heads that currently have no members:

```bash
uv run python - <<'PY'
from pathlib import Path
from commonplace.lib.index_generated import collect_tag_space

space = collect_tag_space(Path.cwd())
for tag in sorted(space.heads.keys() | space.notes_by_tag.keys()):
    print(len({path for path, _, _ in space.notes_by_tag.get(tag, [])}), tag)
PY
```

A tag on an eligible artifact needs a head. If validation reports a missing head, flag it for creation or tag removal unless authorized to resolve it. Indexes that haven't been updated after significant tag growth may need revision.

### 2. Check what readers can find

For ordinary maintenance, read the head and the affected notes. For a substantial review, first obtain an independent candidate, then compare it with the existing head. Read `kb/tags/COLLECTION.md` and `kb/types/tag-readme.md` before editing.

#### Reconstruct without seeing the incumbent (substantial review only)

Use the membership collector from step 1 with the selected tag. Export each member's path, title and description from `space.notes_by_tag[tag]`. Include every collection represented. If useful, add counts of distinct incoming and outgoing links among those members, excluding self-links. Counts suggest places to look; they do not decide inclusion. Keep packets and drafts outside the library. Membership is not a census of source evidence: if that search is in scope, check `kb/sources/` directly during consolidation.

Use a fresh editor with no prior conversation when delegation is authorized. Supply only the inventory, tag name, tag contract, head type, topic menu (`kb/tags/README.md`), size budget and private output location. Withhold the incumbent, known misses, test questions and other drafts. Give this brief:

> Draft one selective tag head from the supplied materials only. Infer the problems readers bring, the mechanisms and distinctions that separate them, and where each reader should start. Choose groupings and context phrases that help readers who use unfamiliar words. State what qualifies and distinguish neighboring topics. Use paths relative to `kb/tags/`. Stay near the supplied size budget and below the type's warning threshold. Separately flag any current members whose title or description gives you a concrete reason to doubt their fit. Give the path and reason, or report none. Not choosing a member for the guide is not a reason. Check bytes and return only the private candidate and flags, or a blocker. Do not search elsewhere, edit the library or delegate.

Reuse an independent draft if its inputs and scope still match. If isolation is unavailable, report that limitation and offer a direct comparison with membership instead. Do not call a rewrite informed by the incumbent blind.

#### Check current assignments (substantial review only)

After the blind pass, read the incumbent's inclusion rule and explicit child declarations. Check two things:

- **Inheritance:** for each declared direct child, subtract the parent's member paths from the child's using the same step 1 inventory. Check the reviewed tag against its own parent too when explicitly declared. Report ambiguous relationships rather than inferring them from links or overlap. Parent-only members are allowed. Do not recurse.
- **Precision:** read each flagged artifact against the actual inclusion rule, including any qualifying child condition. Check inheritance discrepancies the same way: the child assignment itself may be wrong. Separate likely missing or misplaced assignments from justified ones and unresolved cases. A blind editor infers the boundary and can miss whole qualifying areas.

Report paths and reasons. These checks do not authorize retagging. Keep audit findings separate from decisions about what merits a direct route.

#### Consolidate, don't replace by default

Compare the questions each version serves. Check omissions in both directions, including routes through related heads. Read the actual destinations before adopting, changing or dropping their context phrases. Confirm the inclusion boundary against the existing contract rather than inferring a new one from the membership sample. Prefer a more informative phrase over another entry when it gives the reader the same choice. Keep the existing head if no change earns its cost.

For both modes ask:

- **Can a writer decide placement from the opening?** It must state what an artifact must substantively address to qualify and distinguish confusing neighboring tags. Mention or background use is insufficient. Check a clear member and a nearby non-member against the wording; when both tags fit, allow both. Curated background links do not themselves assert membership.
- **Do the groupings still make sense?** Sections should reflect natural clusters. If a section has grown to 15+ entries, it may need sub-grouping or splitting into its own index.
- **Can a writer still tell which tags go together?** Compare explicit parent and child declarations before and after the edit, including any rule to keep both tags. Preserve the direction and membership rule unless a change is commissioned. Keeping a link but calling its parent a broader topic loses the instruction to assign it. Check the other head for conflicting or one-sided declarations and report gaps rather than inferring hierarchy from a related link.
- **Are the context phrases still accurate?** A note's role in the topic may have shifted since the phrase was written.
- **What would a reader miss?** For each important distinction, can a reader recognize a route from the words on this page? For each proposed entry, name the choice it adds. An unlisted member with a clear route may need no direct link.
- **Are there entries that no longer belong?** A curated entry whose note has drifted away from the topic should be removed (the note stays reachable through the build-time listing and the membership collector).

### 3. Search for missing members (commissioned recall audit only)

Which eligible artifacts substantively meet the inclusion rule but lack this tag? State the collections, artifact classes and search bounds. Check their contracts. Search outside the step 1 member set, including artifacts with other tags **and** those with none. The membership collector alone cannot supply that population.

Use the topic's mechanisms, neighboring terminology and child conditions to guide discovery. Choose a search suited to the scope. Read promising artifacts against the actual rules before recommending an assignment. A mention, link or shared term is not enough. Report candidates and reasons, distinguishing new finds from inheritance discrepancies. Say what you screened, what you read and what remains unchecked. Finding nothing is valid; a bounded search does not establish complete recall.

#### Example: find eligible notes with no tags

Choose the artifact class before treating an absent tag as a gap. This example covers `types/note.md` in `kb/theory/`, including subdirectories. It checks parsed frontmatter, so an absent field and an empty list both qualify. Other types are not implicitly candidates. Before extending the search, read the tag and destination contracts; instructions and ADRs, for example, are intentionally untagged in Commonplace.

```bash
uv run python - <<'PY'
from pathlib import Path
from commonplace.lib import frontmatter
from commonplace.lib.index_generated import collect_tag_catalog
from commonplace.lib.project_paths import list_collection_validation_paths

root = Path.cwd()
catalog = collect_tag_catalog(root)
for path in list_collection_validation_paths(root / 'kb/theory'):
    if path.suffix != '.md' or not catalog.is_member_candidate(path):
        continue
    doc = frontmatter.parse(path.read_text(encoding='utf-8'))
    if doc.ok and doc.data.get('type') == 'types/note.md' and doc.data.get('tags', []) == []:
        print(path.relative_to(root))
PY
```

Treat the output as a reading list, not a tagging backlog. If assignment is separately authorized, assign a tag only if the note meets its head’s inclusion condition and the assignment would help a reader find it. Clarify an ambiguous condition before assigning.

### 4. Split or promote

When a tag grows large and internal clusters emerge:

1. Look at the curated groupings — these often reveal natural sub-tags.
2. Create `kb/tags/<tag>-README.md` with a `description` and `type: types/tag-readme.md` (template in the type spec); the filename names the tag.
3. Add the new tag to relevant notes' `tags:` field — keeping the parent tag on every note (never a partial migration; see the split discipline in the [tag-readme type spec](../types/tag-readme.md)).
4. Write the curated body for the new README; the complete listing appears on the published site automatically.

**Split criteria:**
- Would the resulting indexes each have 5+ notes?
- Do the clusters represent genuinely distinct topics, or just editorial convenience?

### 5. Update the tags hub

Add a new head to `kb/tags/README.md`, the hub readers use to browse by tag. It is an ordinary collection landing, so nothing checks that it lists every head.

### 6. Validate the tag collection

Validate each changed head and run `commonplace-validate kb/tags`. Check structure, weight and links. Report routes gained, lost or left uncertain, including any change to a declared relationship, not just the entry count.

For a substantial reorganization, check representative reader questions against both versions. Include questions served by the incumbent and, when available, a prior miss. Freeze the expected benefit before testing. Where authorized, use fresh readers with one anonymous guide each, the same questions and the same reading allowance. Record the first choice, useful alternatives and any extra reads. Distinguish a guide never opened from one that failed to direct the reader. If only a desk check was possible, say so.

## Principles

- The curated index is editorial, not exhaustive — it's a "best of" selection with context, not a complete listing.
- Completeness is handled elsewhere — the build-time site listing for humans, the membership collector for agents. Don't chase complete coverage in the curated body unless a note is genuinely important for the topic's story.
- Groupings serve readers, not taxonomy — optimize for "does this help someone understand the topic?" not "is this logically clean?"
