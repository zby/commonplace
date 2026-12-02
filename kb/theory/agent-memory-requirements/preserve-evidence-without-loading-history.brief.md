---
type: types/write-brief.md
description: "Commission for preserve-evidence-without-loading-history.md: compact requirement card separating trace/evidence persistence and session lifecycle from default context loading"
---

# Brief: preserve-evidence-without-loading-history

## Intent

Serve as a compact operational requirement card (~35–55 lines) in the `agent-memory-requirements/` inventory: state why capture and loading must be separate decisions—preserving session evidence and commit/checkpoint lifecycle for audit, debugging, and extraction without loading raw history into ordinary execution context—and supply methods and evaluation questions.

## Must keep

- The capture-versus-loading split grounded in `kb/theory/session-history-should-not-be-the-default-next-context.md` (`kb/theory/designing-agent-memory-systems.md` relies on this under context-engineering cost and retrieval insufficiency).
- Governance bounds on broad retention (payload form/volume, privacy/redaction, user scope, behavioral authority).
- Session lifecycle boundaries (commit, checkpoint, archive, retry, abandon) illustrated cleanly by OpenViking and WUPHF.

## Must exclude

- Expanding this card into a full trace-logging architecture or re-deriving the context-efficiency argument owned by `session-history-should-not-be-the-default-next-context.md`.
- Treating trace commit/archive as equivalent to extraction or activation.

## Reserved decisions

- Retitling, relocating, or folding this card out of the 11-requirement inventory.
- Changing dependent notes or referenced system analyses.
