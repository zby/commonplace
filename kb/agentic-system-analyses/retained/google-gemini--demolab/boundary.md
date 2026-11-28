---
type: agentic-system-analyses/types/agentic-system-boundary.md
description: "Gemini DemoLab's shipped agent skills and plugin manifests at commit 6a5e364114af46a31afd64f833a41e3d83271da6."
run-id: AAS-2026-11-28-demolab-36e18f16e5b5-01
result-disposition: complete
target-class: extension or tool mechanism
boundary-kind: complete artifact, partial loop
reviewed-boundary: "6a5e364114af46a31afd64f833a41e3d83271da6"
analysis-cutoff: "2026-11-28"
evidence-tier: doc-grounded
source:
  kind: git
  identity: https://github.com/google-gemini/demolab
  revision: "6a5e364114af46a31afd64f833a41e3d83271da6"
  path: /home/zby/llm/commonplace/related-systems/google-gemini--demolab
  sha256: null
---

# Gemini DemoLab boundary

## Boundary and evidence

DemoLab is an **extension or tool mechanism**: a library of instructions that coding agents can load for research or frontend design. The boundary is **complete artifact, partial loop**: it includes both shipped skills and their discovery and installation declarations. It does not include the agents that interpret those instructions, make model calls or run tools. The evidence is **doc-grounded** at commit `6a5e364114af46a31afd64f833a41e3d83271da6`, with an applicability cutoff of 2026-11-28 (SRC-1: `README.md`, `CONTRIBUTING.md`, `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`).

> Instructions for the agent to follow when this skill is activated.
> --- `CONTRIBUTING.md`

The documented entry points are individual skill installers and full-plugin installs. The Codex and Claude Code marketplace declarations point to the repository root; the Codex plugin manifest explicitly points to `./skills`. The README names Antigravity and Cursor as additional plugin consumers and Vercel skills CLI and Context7 CLI as skill installers. These declarations show the intended path to the skill files, not how any host resolves, selects or injects them (SRC-1: `README.md`, `.agents/plugins/marketplace.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, `CONTRIBUTING.md`).

The research skill directs a lead agent to delegate searches, consume returned evidence and write a report or answer in chat. The design skill directs a coding agent to build a site, optionally generate imagery, and inspect the rendered result when browser or screenshot tools are available. In both cases the host supplies the model, tool access, and any filesystem or session state. Host and provider implementations and live search or browsing services are outside the boundary; the source therefore cannot establish actual activation behavior, tool availability, enforced budgets, artifact retention, or cross-host equivalence (SRC-1: `skills/deep-research/SKILL.md`, `skills/gemini-frontend-design/SKILL.md`).

> If subagent tools are unavailable, execute the search tracks directly.
> --- `skills/deep-research/SKILL.md`

> Where imagery earns its place and an image-generation tool
> (such as `generate_image`) is available, generate custom visuals saved
> inside the project with project-relative paths, using **one unique
> visual per item**.
> --- `skills/gemini-frontend-design/SKILL.md`

| Tracked root entry (SRC-1) | Coverage and limit |
|---|---|
| `.agents/` | Included: inspected `.agents/plugins/marketplace.json`, the root-relative plugin registration for the documented Codex install. |
| `.claude-plugin/` | Included: inspected `.claude-plugin/marketplace.json` and `.claude-plugin/plugin.json`, the Claude Code marketplace registration and plugin metadata. |
| `.codex-plugin/` | Included: inspected `.codex-plugin/plugin.json`, which declares the skill directory. |
| `.cursor-plugin/` | Included: inspected `.cursor-plugin/plugin.json`, the Cursor plugin metadata. |
| `.github/` | Deliberate exclusion from the functional boundary: `.github/CODEOWNERS` identifies default owners, not skill behavior. The analysis does not assess repository ownership or review enforcement. |
| `.gitignore` | Deliberate exclusion: local file ignore rules. The analysis does not characterize untracked development files. |
| `CONTRIBUTING.md` | Included for the declared discovery and maintenance path: add a skill directory with `SKILL.md` name and description metadata. |
| `LICENSE` | Deliberate exclusion: legal terms are not part of the skill loop; the text was not inspected and the analysis does not assess licensing obligations. |
| `README.md` | Included: intended use, installation routes and reported evaluations. No evaluator, data or run trace is shipped in the pinned tree; the reported preferences do not establish a reproducible effect. |
| `plugin.json` | Included: inspected root plugin identity and version metadata. |
| `skills/` | Included: inspected `skills/deep-research/SKILL.md` and `skills/gemini-frontend-design/SKILL.md`, the full shipped instruction bodies. No companion scripts, local evaluator or host caller are tracked. |

## Source register

| Source ID | Kind | Identity/location | Revision or capture | Evidence layer | Inspected scope | Citation anchors | Access gaps and conclusion prevented |
|---|---|---|---|---|---|---|---|
| SRC-1 | git | `https://github.com/google-gemini/demolab` | 6a5e364114af46a31afd64f833a41e3d83271da6 | doctrine/design; reported operation | Access root: `/home/zby/llm/commonplace/related-systems/google-gemini--demolab`. Inspected the full tracked tree listing. Doctrine/design: read `README.md`, `CONTRIBUTING.md`, `plugin.json`, `.agents/plugins/marketplace.json`, `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `skills/deep-research/SKILL.md` and `skills/gemini-frontend-design/SKILL.md`; checked `.github/CODEOWNERS` and `.gitignore` for relevance. Reported operation: README Performance section. | Doctrine/design: [installation and skill index](https://github.com/google-gemini/demolab/blob/6a5e364114af46a31afd64f833a41e3d83271da6/README.md), [Codex manifest](https://github.com/google-gemini/demolab/blob/6a5e364114af46a31afd64f833a41e3d83271da6/.codex-plugin/plugin.json), [research skill](https://github.com/google-gemini/demolab/blob/6a5e364114af46a31afd64f833a41e3d83271da6/skills/deep-research/SKILL.md), [design skill](https://github.com/google-gemini/demolab/blob/6a5e364114af46a31afd64f833a41e3d83271da6/skills/gemini-frontend-design/SKILL.md). Reported operation: [README, Performance section](https://github.com/google-gemini/demolab/blob/6a5e364114af46a31afd64f833a41e3d83271da6/README.md). | Doctrine/design: host execution is not in this source, so declarations and prompts cannot establish runtime behavior. Reported operation: no underlying evaluation materials or traces in the pinned tree, so neither the reported preferences nor the contribution of individual instructions can be independently assessed. |
