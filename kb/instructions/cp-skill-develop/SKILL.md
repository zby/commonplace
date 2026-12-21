---
name: cp-skill-develop
description: "Develop a draft when the operator delegates what to argue and how to divide it. Publish the best independently reviewed result directly to the working tree (up to three notes), without a separate approval step."
type: types/instruction.md
user-invocable: true
allowed-tools: Read, Grep, Glob, Bash, Write, Edit, Task
argument-hint: "<draft path> [purpose, constraints, sources]"
---

# cp-skill-develop

Put the best supported answer to the operator's question in the live KB so they can read it without comparing drafts.

**Request:** $ARGUMENTS

An operator request to develop a draft delegates the choice of contribution and authorizes working-tree publication after independent review. Do not invoke this skill for a review-only request. A draft can be a workshop file or an established note. Age and review findings never grant this authority. For a direct edit use `cp-skill-edit`; for automated maintenance use `cp-skill-automated-revision`. If the intended contribution is fixed but its support needs reconstruction, use [multistage writing](../cp-skill-write-multistage/SKILL.md) instead. Do not start another workflow automatically.

## Fix the question, not the answer

1. Resolve one Markdown draft and its intended destination in the invoking workspace. Default to rewriting the draft in place, including in a workshop. If the operator specifies a different destination, require a vacant path and preserve the input. Ask before drafting if the destination is ambiguous. Read it, its declared brief and the operator's direction. Resolve the path before proceeding. Identify required scope, exclusions, allowed evidence and decisions reserved to the operator.
2. Read the draft’s collection and applicable type. For a library note, run `commonplace-revise decisions --note PATH`. For every draft inspect incoming references in context (search the KB for the filename and linked anchors). Read and apply [Assess what the reader needs](../assess-purpose.md) to these inputs before choosing an answer. Neither the draft nor citations to it are proof. Keep applicable commitments unless explicitly reopened. If the purpose remains ambiguous, ask before drafting. Do not substitute a different question or ask the operator to choose among answers within the delegation.
3. Confirm that the harness can launch a fresh reviewer. If not, stop before drafting. Keep durable outputs only in a new private run directory under `kb/workflow-state/data/current/develop/` in the invoking workspace. Verify the parent is inside the ignored workflow payload tree and create a unique child with `mktemp -d` or equivalent. Reject escaping paths. Keep the run, including failed attempts; never stage it. Save the draft byte-for-byte as `original.md` before drafting, even if untracked. Record the commission including the purpose assessment, input paths and SHA-256 digests, dependencies, checks and current status in `run.md`. On a stop, record and report the run path, blocker and what would unblock it.

Until publication, write only run files and disposable validation copies. Publication may replace only the commissioned draft at its own path or create new files at the agreed destination. Keep all intermediate drafts in the private run, never beside the destination. Never edit ingests, briefs, indexes or neighbors, relocate or retire files, stage changes or commit. Use workspace paths for project data; resolve instruction links from this skill's real library location.

## Choose and write one result

The session agent owns the editorial decision and authors the whole set. Test the draft against the evidence. Reconsider its thesis, examples, argument, scope within the question, form, title and links. Compare promising approaches internally, including retaining the draft. Prefer the smallest set that answers the question.

- Use project routing to select destinations. Read each destination's `COLLECTION.md` and applicable type in full. Resolve ambiguity before drafting. For substantive claims follow [Orient before writing](../orient-before-writing.md) read-only with workspace, collection, incumbent if applicable, type and tag eligibility, question, scope, exclusions, premises, attributions and kind of change. Repeat for any new contribution, material shift or uncovered destination. Stop on incomplete required searches. Account for contradictions and existing coverage.
- Check new or materially changed named-source dependencies before saving using [Guard named source dependencies](../guard-named-source-dependencies.md). Use only its read-only checks here. If it would require a mutating skill or new source access, stop and identify the separate grounding or ingestion needed. Do not treat missing evidence as refutation. Recheck changed claims after any repair.
- Recommend **no new note** if the evidence defeats the idea, existing work fully covers it, or the original is already best. Write the decisive evidence or coverage, any surviving question and recommended draft disposition in `result.md`. An unresolved evidence gap is a blocker, not a negative result.
- Otherwise write **one to three complete notes in total**. Split only for independently useful reading or linking occasions. Keep every necessary condition where readers encounter the claim. If more treatments emerge, defer adjacent work; stop for scope if three cannot answer the question. Do not recursively develop the parts.

Save the first attempt in `01/` with `result.md` and any proposed notes under their intended workspace-relative paths there. Use the resolved destination for the main result, including after a split. Keep companions within the commissioned scope. Choose distinct, vacant paths for all new files. Record expected absence before drafting. If a valid result requires a relocation or a change outside these boundaries, stop and identify that dependency. Resolve links from final locations, including between proposals. Apply project writing rules and tag boundaries. Do not carry `user-verified` or stale `connected` marks into changed text. Do not silently drop a brief or assign it to a new note.

In `result.md` give the reading order, candidate paths and intended destinations, the answer to the original question, and why fewer notes would not suffice for a split. Account for material commitments, omissions, uncertainty and deferred work. Identify affected citations, briefs, lineage updates and the proposed fate of the original separately from the text. Keep this account short; put detailed evidence and internal alternatives in the run, not the reading assignment.

## Check the exact recommendation

1. Check all proposed files together at their intended paths in a disposable copy of the workspace outside the live tree. Copy relevant project configuration, contracts, KB files and link targets, excluding workflow payloads, private snapshots and Git state. Never write through symlinks or hard links to the original. Overlay the proposed bytes only in the copy. From its root run `commonplace-validate` on the proposed paths. When the workspace itself supplies the Commonplace library, copy its library collections too and run `COMMONPLACE_LIBRARY_ROOT="$PWD/kb" commonplace-validate PATH ...` there to avoid duplicate type definitions. In consuming projects keep the installed library. Check links, including anchors and dependencies on any proposed retirement. Record warnings. Stop on broken proposed links, validation errors or inability to validate at the intended paths. For no new note, check the decisive evidence and references instead.
2. Record SHA-256 digests of `result.md` and every proposed note. Launch a fresh independent reviewer through the harness, including for no new note. Give it the original request, the commission including the purpose assessment, draft, applicable brief and decisions, dependency passages, authorized evidence and checks, destination contracts, exact result paths and digests. Supply any required project rules not delivered to that worker. Exclude prior reviews, discarded alternatives and session discussion. Require read-only work, no delegation, and a response in context only:

   > Verify the digests. Judge this recommendation against the original question and evidence. Check each note independently and the set as a whole. Look for an easier substituted question, unsupported claims, lost qualifications, broken dependencies, unnecessary splits and duplication. For no new note, challenge the stated reason. Return the checked paths and hashes, `accept` or `block`, and any findings with location, basis and needed correction. Report missing inputs rather than guessing.

3. Save the response in the attempt directory as `review.md`. Recheck hashes and input freshness. Stop on unavailable independent review, malformed response, drift or mismatched hashes. Resolve editorial findings yourself. Allow one repaired attempt in `02/`, repeating affected evidence checks, validation and fresh independent review of the entire result. Never overwrite the first attempt. Stop on a second block, a missing operator decision, or any further required change. Only unchanged accepted bytes count as reviewed.

## Publish the reviewed result

After `accept`, publish the entire reviewed set without asking the operator to compare or approve it. For an accepted no-new-note result, leave the draft intact and report why. A blocked or incomplete review never authorizes publication.

1. Recheck the accepted hashes, original bytes, brief, evidence and destinations before any write. Require ordinary files or absent new paths under the intended collections; reject symlink traversal, collisions and drift. Do not rebase or publish a subset. Record the planned writes in `run.md`.
2. Install the exact reviewed bytes. Create companions first, then the main note. Use exclusive creation for new paths. For replacement, prepare a temporary file beside the draft, preserve its permissions, compare the live draft to `original.md` again immediately before atomic replacement, and stop on any mismatch. Record each completed write. Do not use `commonplace-revise publish` for this run.
3. Compare every live file with its accepted digest and run `commonplace-validate` on the live paths together. On any failure or interruption, inspect the whole set against the write record. Undo only confirmed writes whose bytes still match this run: restore the original atomically and remove only this run's new files. Never overwrite concurrent edits. Report any uncertain or remaining changes and stop. Record the final state and checks in `run.md`.

Lead with links to the **live notes** in reading order. Mention consequential limitations and that the changes are uncommitted. Keep `result.md` as an optional change report, separate from the notes. Link it instead of presenting a diff, alternatives or an approval request.
