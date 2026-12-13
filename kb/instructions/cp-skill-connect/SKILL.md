---
name: cp-skill-connect
description: Discover candidate links and topic tags for a single artifact. Writes a connect-report under kb/workflow-state/data/current/connect/<collection>/ without mutating library artifacts or indexes. Use with an artifact path or artifact name.
type: types/instruction.md
user-invocable: true
allowed-tools: Read, Grep, Glob, Bash
argument-hint: "<artifact> [--main-profile NAME] [--profile NAME]"
---

# Run connection discovery

Save a validated report of candidate links and topic tags for one artifact without editing the artifact or applying any links.

Resolve `$ARGUMENTS` to a single Markdown path. Ask for the target if missing or ambiguous. Run `commonplace-connect <path>` once from the project root. The command launches a headless worker. Request escalated execution up front if the sandbox blocks network access or harness state.

- Preserve an explicit `--profile NAME` as the exact worker override.
- Otherwise pass the original operation's `--main-profile NAME` when supplied. For a known session model, use its matching profile in the [worker roster](../worker-profiles.yaml) for the same harness. Respect an existing `COMMONPLACE_MAIN_PROFILE` when no flag was supplied. Codex can detect the current turn automatically.
- If the main profile is unknown, report the missing choice. Never guess a model from a different harness or silently perform discovery yourself.

The command selects the simple worker and supplies its [discovery instructions](./discovery.md). On zero exit and JSON status `published`, return `Report saved: <full path>` using `report`. Mention a model mismatch if reported. Otherwise give the problem and available run path. Never substitute an old report for a failed run.
