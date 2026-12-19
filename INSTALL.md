# Installing Commonplace into a project

Use this guide to run your own knowledge base with Commonplace. To read the research or ask an agent to consult it, use the [rendered KB](https://zby.github.io/commonplace/) or the [consultation guide](https://zby.github.io/commonplace/consult.html). No installation is needed for that.

The installed package supplies the commands and the library: theory, reference docs, instructions, global types, review gates, and skills. Projects read the library in place rather than copying it. The package does not include this repository’s external-system reviews or source corpus.

## 1. Prerequisites

### Required

- **uv** — installs Commonplace and selects or provisions a compatible Python 3.11+ interpreter
- **git**
- **ripgrep** (`rg`) — agent runtimes use it for fast KB search
- **curl** — downloads PDFs for `cp-skill-snapshot-web`
- **Poppler** — supplies `pdfinfo` and `pdftotext` for PDF snapshots (the
  package is commonly named `poppler-utils` on Debian/Ubuntu and `poppler` on
  Homebrew; WinGet identifies it as `oschwartz10612.Poppler`)
- **On Windows: Python 3.14 from python.org** — the uv tool is built over this interpreter, because it is signed by the Python Software Foundation and the uv-managed builds are not. With Smart App Control on, Windows can refuse parts of an unsigned interpreter while letting it start, and then commands fail later in confusing ways ([ADR 064](./kb/reference/adr/064-install-commonplace-commands-as-a-user-level-uv-tool.md), Windows amendment). Install it once per machine from an elevated prompt with `winget install --id Python.Python.3.14 -e --source winget --scope machine`. It does not need to be on `PATH`. `--source winget` avoids the Microsoft Store source, which fails behind HTTPS-inspecting antivirus. 3.14 rather than a newer release, because a newer release may not yet have wheels for every dependency. Without administrator rights, see the no-administrator fallback in [Windows: Smart App Control blocks the commands](#windows-smart-app-control-blocks-the-commands).
- **An agent runtime** — Codex, Claude Code, or another LLM/IDE that can load a project control-plane file (`AGENTS.md`/`CLAUDE.md`) and read files outside the project, where the installed library lives. A runtime that discovers skills in a project directory gets the `cp-skill-*` skills natively; any other runtime uses the skill index that `commonplace-init` writes.

Git is required, not interchangeable with another version-control system. A Commonplace KB is kept in a Git repository, and its history is the KB's provenance: the record of what changed, when and why, which Commonplace increasingly builds on. The `commonplace-*` commands do not yet read Git history, so their correctness does not depend on it today.

### Optional

In the Windows examples below, `$systemPython` is discovered from the Python
launcher and verified in the prerequisite check. If the launcher is unavailable,
set it to your installed python.org interpreter and run the same signature check.

- **Trafilatura 2.2+** — lets `cp-skill-snapshot-web` save ordinary web pages as clean Markdown; no `commonplace-*` command uses it. Without it, the skill reports the missing tool and asks the user to paste the page text. Install its CLI with `uv tool install "trafilatura>=2.2"`. On Windows, build it over the signed python.org interpreter, as Commonplace is in step 2, because over a uv-managed interpreter Smart App Control refused one of its stdlib extensions and its first launch hung:

  ```powershell
  uv tool install --python $systemPython "trafilatura>=2.2"
  ```

  If it is already installed over another interpreter, add `--reinstall`. This gives Trafilatura its own tool environment whose `python.exe` is the signed launcher. Its `trafilatura.exe` in `uv tool dir --bin` is still an unsigned uv launcher that Smart App Control may block; the shim snippet below covers only the `commonplace-*` commands. Check it with `trafilatura --version`, on its own line on Windows. Over the signed interpreter, that check passed once on one machine with Smart App Control on (2026-10-28). Avast already had the launcher on its exception list there, so this is not yet evidence of acceptance in ordinary use.

### Check prerequisites

If any required tool is missing, install it before continuing.

Linux/macOS:

```bash
uv --version
git --version
rg --version
curl --version
pdfinfo -v
pdftotext -v
```

Windows PowerShell, one line at a time rather than pasted as a block: on Windows a first launch can hang under Smart App Control or antivirus, and a hang means the tool is blocked, not missing:

```powershell
uv --version
git --version
rg --version
curl.exe --version
pdfinfo -v
pdftotext -v
$systemPython = py -3.14 -c "import sys; print(sys._base_executable)"
if ($LASTEXITCODE -ne 0) { throw 'Install Python 3.14 from python.org before continuing.' }
Get-AuthenticodeSignature $systemPython | Format-List Path, Status, SignerCertificate
```

On Windows, `Status` must be `Valid` and the signer the Python Software Foundation. Use `curl.exe`, because Windows PowerShell 5.1 aliases `curl` to `Invoke-WebRequest`.

## 2. Install Commonplace as a user-level tool

Install Commonplace as a user-level uv tool. uv creates an isolated environment for the package and places every declared `commonplace-*` executable in its tool executable directory:

```text
uv tool install --python ">=3.11" llm-commonplace
uv tool update-shell
```

On Windows, pass the python.org interpreter from step 1 instead of a version range, then write the command shims described in [Windows: Smart App Control blocks the commands](#windows-smart-app-control-blocks-the-commands):

```powershell
uv tool install --python $systemPython llm-commonplace
uv tool update-shell
```

Use the same `--python` value in every later Windows install, `--editable` or `--reinstall` command below. In a new shell, repeat the prerequisite discovery and signature check to set `$systemPython`; no installation directory is assumed.

If `llm-commonplace` is already installed, `uv tool install` reports that and changes nothing, with exit status 0. To replace an existing installation, for example one built over another interpreter, add `--reinstall` to the install command above. On Windows, rerun the shim snippet afterwards. If `uv tool list` reports the existing tool as malformed, `--reinstall` fails; see [Troubleshooting command discovery](#troubleshooting-command-discovery).

The second command durably adds uv's tool executable directory to the user environment; it is not reissued on every shell restart. Close the installer shell and fully restart every shell, IDE, desktop agent, or service process that must use the commands. A process that was already running keeps its old environment.

This establishes one active Commonplace command version per OS user. All projects for that user resolve the same tool. Project dependencies remain independent and do not share Commonplace's isolated tool environment.

Dedicated Commonplace analysis worktrees are an explicit exception: follow
[isolated run setup](./kb/agentic-system-analyses/instructions/analyse-agentic-system/SKILL.md#isolated-run-setup)
to launch the harness with a worktree-local command environment. Do not switch
the user-level editable installation while another analysis is running.

For Commonplace development, install an editable checkout instead, from that checkout's root:

```text
uv tool install --python ">=3.11" --editable .
uv tool update-shell
```

On Windows, use the signed system interpreter explicitly:

```powershell
uv tool install --python $systemPython --editable .
uv tool update-shell
```

Then run the [Windows shim snippet](#windows-smart-app-control-blocks-the-commands), restart the consuming shell or agent, and check the commands below. Installation and shim generation are both required for Windows; installing the package alone leaves unsigned command launchers on `PATH`.

An editable install reads the library from the checkout's `kb/`, so ordinary Python, scaffold-source, and library edits are visible without reinstalling. After changing dependencies, entry points, build metadata, or which files the package includes, force a metadata refresh without changing command ownership:

```text
uv tool install --reinstall --python ">=3.11" --editable .
```

On Windows, refresh with the same signed interpreter:

```powershell
uv tool install --reinstall --python $systemPython --editable .
```

Rerun the [Windows shim snippet](#windows-smart-app-control-blocks-the-commands) after every refresh. A pull that adds an entry under `[project.scripts]` needs both steps: the metadata refresh registers the command, and the snippet creates its shim. For example, an older install can expose `commonplace-review` while the newly added `commonplace-revise` is missing. Ordinary source edits need neither step.

Switching the user-level tool to an editable checkout changes the commands, and the library, seen by every project for that user. It also moves the library root, so rerun `commonplace-init` in each project right after the switch (see [Updating](#updating)).

The base tool installation includes the dependencies used by X/Twitter
snapshotting; no installation extra is required.

### Check the commands run

Run these checks in a newly started process, not the installer process:

```bash
uv tool dir --bin
command -v commonplace-validate
commonplace-init --help
```

```powershell
uv tool dir --bin
(Get-Command commonplace-validate).Source
commonplace-init --help
```

The resolved command should be inside the directory printed by `uv tool dir --bin`. On Windows, with the shims from step 2, it resolves to `.local\commonplace-shims` instead; that is expected. Repeat the check inside each IDE or agent runtime you intend to support; an integrated terminal result does not prove that a separately launched desktop agent inherited the same environment.

On Windows, also verify the interpreter behind the commands:

```powershell
$commonplacePython = Join-Path (uv tool dir) 'llm-commonplace\Scripts\python.exe'
& $commonplacePython -c "import sys; print(sys.executable); print(sys._base_executable); print(sys.version)"
Get-AuthenticodeSignature $commonplacePython | Format-List Path, Status, SignerCertificate
(Get-Command commonplace-revise).Source
commonplace-revise --help
```

The base executable should match `$systemPython`, the signature should be `Valid` from the Python Software Foundation, and the command should resolve to `commonplace-shims\commonplace-revise.cmd`. The tool environment keeps its own signed launcher and dependencies; its base interpreter must be the selected system Python. A path under uv's managed Python directory means the install used a different interpreter. Absolute paths belong in these generated, user-local shims, not in committed scripts.

### Windows development tests

The project test environment is separate from the user-level command environment. Installing the commands with system Python does not choose the interpreter for `uv run`. Create the project's normal `.venv` from the system interpreter verified in step 1, then install the development dependencies:

```powershell
uv venv --python $systemPython .venv
uv sync --python $systemPython
```

On Windows, `.venv\Scripts\python.exe` is a signed launcher based on that interpreter, rather than a literal symlink. Verify both its signature and base interpreter:

```powershell
& .venv\Scripts\python.exe -c "import sys; print(sys._base_executable)"
Get-AuthenticodeSignature .venv\Scripts\python.exe | Format-List Path, Status, SignerCertificate
```

The base executable must match `$systemPython`. Run pytest as a module through this environment. For the local baseline:

```powershell
uv run python -m pytest tests/commonplace/general
```

This uses the signed Python in `.venv` and avoids the unsigned `pytest.exe` launcher. No test wrapper is needed. Without `-m`, pytest keeps its default exclusion of slow tests. Windows still excludes the Linux-only analysis tests; see [test selection](tests/README.md) for coverage.

uv uses the normal `.venv`, or `UV_PROJECT_ENVIRONMENT` when explicitly set. If an existing `.venv` uses a blocked interpreter, uv may fail while inspecting it before it can replace it. Preserve that environment by moving it to an unused backup path before the setup commands above; do not overwrite a backup or discard dependencies you still need. Recreate the environment once from system Python, then keep using `.venv`.

The test environment has its own dependencies and does not repair the old one. For other project Python invocations, pass `--python $systemPython` explicitly to uv and invoke tools as Python modules where supported.

### Analysis source checkouts

Analysis worktrees share the main checkout’s `related-systems/` directory.
Run the following command in the Commonplace repository to use another disk.

```bash
git config --local commonplace.relatedSystemsDir /mnt/bigdisk/related-systems
```

Runs reuse a clean checkout of the requested commit. When the primary
`<owner>--<repo>/` checkout holds a different commit, the analysis uses
`.revisions/<owner>--<repo>/<commit>/` in the same directory. Both survive
analysis worktree cleanup. Finish active runs before moving the directory because
their records contain absolute paths. Changing the setting selects the location
for new acquisitions. Move existing clones separately to reuse them there.

## 3. Set up the project with commonplace-init

The KB is kept under Git (step 1), and Git history is the record of how the KB changed. `commonplace-init` does not create the repository; do it first. From the project root:

```bash
git rev-parse --show-toplevel 2>/dev/null || git init
```

```powershell
git rev-parse --show-toplevel 2>$null; if ($LASTEXITCODE -ne 0) { git init }
```

If it prints a path, the project is already inside that repository and no new one is created; a nested second repository would split the history. Otherwise it creates one in the current directory. Then run the commands below from the project root. `commonplace-init` creates `kb/` inside it.

Run `commonplace-init` from the project root by bare name:

```bash
commonplace-init --name my-project
```

```powershell
commonplace-init --name my-project
```

The `--name` flag sets the project name used in templates; if omitted it defaults to the directory name.

The Commonplace library — framework notes, reference, instructions, review gates, global types, and skills — stays in the installed package. `commonplace-init` does not copy it into the project. It writes the project's own KB and a few machine-specific files that point into the library.

On a new project it creates the project's own files once:

- **User KB directories and collection heads** — `kb/notes/`, `kb/reference/`, `kb/instructions/`, `kb/tags/`, `kb/sources/`, `kb/tasks/`, `kb/work/`, `kb/reports/`, `kb/workflow-state/`, `kb/log.md`. Each collection receives a starter contract and landing. Citable reports go under `kb/reports/retained/`. The main repository ignores `kb/workflow-state/data/`; workflows read and write `current/` inside it. Init does not move an existing state checkout.
- **`AGENTS.md.template` and `CLAUDE.md.template`** — control-plane templates with the project name filled in (step 4).

On every run it also writes its pointers into the library for this machine:

- **Skill stubs** — a stub `SKILL.md` for each `cp-skill-*` skill, and for the router skill `cp-skill-library`, in `.claude/skills/` (Claude Code) and `.agents/skills/` (Codex and others). A stub carries the real skill's name and description and tells the agent to read the real `SKILL.md` in the installed library and follow it. The `cp-skill-` prefix avoids collisions with your project's own skills and with the `commonplace-*` CLI commands.
- **`.commonplace/library.md`** — the library root on this machine, the library's entry points, and an index of its skills with each `SKILL.md` path. Agents in a runtime without a skills mechanism use this index in place of the stubs.
- **A read rule for Claude Code** — a `Read(//<library root>/**)` allow rule in `.claude/settings.local.json`. The generated Windows drive-letter form did not grant access in matched default-permission tests; Windows library reads may still prompt. The fix is deferred until a Windows user reports those prompts. See the [delivery acceptance record](./kb/reports/retained/framework-delivery-acceptance-2026-11-03.md). Codex needs no rule.
- **`.gitignore` entries** — for the stubs, `.commonplace/`, and `.claude/settings.local.json`. These outputs name paths on this machine, so they are never committed.

Rerunning `commonplace-init` is safe. It never overwrites the project's own files: it reports which of them already match the current scaffold and which were left untouched because they differ. It rewrites only its own outputs — the stubs, `.commonplace/library.md`, and the read rule — and removes stubs for skills the package no longer has. It leaves alone any skill directory it did not write, and reports it. It does not create or inspect `.envrc`.

Known limitation: after the control-plane templates have been renamed or merged in step 4, rerunning init recreates `AGENTS.md.template` and `CLAUDE.md.template`. It does not replace the active control-plane files. After an upgrade, use the recreated templates to bring the active files up to date (see [Upgrading a project created with 0.3.3 or earlier](#upgrading-a-project-created-with-033-or-earlier)); otherwise remove them.

Init leaves existing KB content and review state unchanged. Converting data from an older layout is a separate maintenance task; upgrading the tool and rerunning init do not perform that conversion.

### Check the setup, validation, and search

Commonplace works with curated indexes and `rg`; no semantic-search daemon is required.

```bash
commonplace-init --check
commonplace-validate landings
rg "your search terms" kb/ --glob "*.md"
```

`commonplace-init --check` writes nothing. It reports each stub, `.commonplace/library.md`, and the read rule as `ok`, `missing`, `stale`, `extra` (a stub for a skill the package no longer has), or `foreign` (a skill directory with a `cp-skill-*` name that init did not write), and exits non-zero if any entry is not `ok`. A fresh scaffold should pass `commonplace-validate landings`: every collection directly under `kb/` has a `README.md`, with no sibling `index.md` collision. A fresh project has no user notes yet, so `commonplace-validate kb/notes` may report that no notes matched — run it after the first user note exists.

To search the library as well as the project, add the library root that `.commonplace/library.md` names to the `rg` paths.

## 4. Set up the control-plane files

The control-plane file tells the agent what the KB is for, where to find things, and which skills are available. Codex- and Claude-style runtimes load it automatically from the project root; internal runtimes may need an explicit project-instructions setting, plugin config, or prompt import.

**New project** — rename both templates:

```bash
mv AGENTS.md.template AGENTS.md
mv CLAUDE.md.template CLAUDE.md
```

`AGENTS.md` carries the project's instructions and tells agents to read `.commonplace/library.md` for the Commonplace library. `CLAUDE.md` imports `AGENTS.md` and `.commonplace/library.md`, so Claude Code has the library paths in context from the start of a session. Neither file names a path on this machine, so both are committed.

**Existing project that already has an `AGENTS.md` or `CLAUDE.md`** — append the template to the file that holds the project's instructions:

```bash
cat AGENTS.md.template >> AGENTS.md
```

Then make sure `CLAUDE.md`, if Claude Code will work on the project, imports both files. It needs these two lines; drop `@AGENTS.md` if the template went into `CLAUDE.md` itself:

```text
@AGENTS.md
@.commonplace/library.md
```

For a new or an existing project, then fill in the per-project parts of `AGENTS.md` (or the merged file) before the first commit below, so the KB's first recorded state already states what the KB is for. If the user has not yet said what the KB is for, ask before committing. The template's HTML comments mark every spot; the load-bearing ones are:

- **`KB Goals and Scope`** — Purpose, Scope (the out-of-scope list is what prevents scope creep), and Quality bar. Without these the agent has no basis for inclusion decisions.
- **`The Commonplace library`** — keep it as shipped. It tells agents to read `.commonplace/library.md`, and to stop and ask for `commonplace-init` when that file is missing instead of looking for the library elsewhere.
- **Command invocation (in `### Commands`)** — keep the unconditional bare-name rule. Commonplace commands come from the user-level uv tool, not the project's dependency environment.
- **Navigation entry points** — add tag heads (`kb/tags/<tag>-README.md`) to the list as they emerge; the template comment explains when a tag needs one.
- **Version-control conventions** — keep the framework expectation that the KB is kept in Git, and add any project-specific commit, branch, or review rules. The template deliberately assigns no portable Commonplace semantics to those objects.

A runtime that loads neither `AGENTS.md` nor `CLAUDE.md` needs the same pointer in whatever it does load: "read `.commonplace/library.md` in the current project; if it is missing, stop and ask for `commonplace-init`". The pointer names no machine path and no particular project, so it can be set once per user.

Commit the setup as the KB's first recorded state: the `kb/` scaffold, `AGENTS.md`, `CLAUDE.md` and the `.gitignore` that init wrote. The machine-specific outputs (stubs, `.commonplace/`, `.claude/settings.local.json`) are ignored and stay out of the commit. For example, `git add kb AGENTS.md CLAUDE.md .gitignore` and then `git commit -m "Set up Commonplace KB"`. Git does not record empty directories, so the commit leaves out the still-empty ones, such as `kb/tasks/` and the collections' `types/` directories. A fresh clone needs `commonplace-init` anyway for its machine-specific files, and that run recreates them.

## 5. Check the skills for every agent that will work on the project

**For most agent setups, nothing needs to be installed here.** `commonplace-init` already wrote the skill stubs into `.claude/skills/` (Claude Code) and `.agents/skills/` (Codex and others). Confirm they are current:

```bash
commonplace-init --check
```

A stub is a small `SKILL.md`, the same on every platform; no link support is needed. When the agent invokes a skill, the stub sends it to the real `SKILL.md` in the installed library, and the agent follows that file in place, resolving its relative links from the real location. Each skill use therefore costs one extra read.

An agent whose runtime reads neither of those two skill directories, or has no skills mechanism at all, uses the skill index in `.commonplace/library.md`: when a task matches a skill's description there, the agent reads that `SKILL.md` and follows it. It loses what only a native skill gets from the harness — a forked context, model choice, tool limits, and invocation by name.

### pi: add a sub-agent for the delegating skills

`cp-skill-ingest`, `cp-skill-develop` and the multistage procedure reached from `cp-skill-write`
hand work to a fresh sub-agent that the harness provides. Claude Code and Codex
have one built in; stock pi does not, so in pi those procedures stop and report
that no sub-agent is available. Everything else works without this step.

To add one, copy the extension and its worker definition from a Commonplace
checkout into your user-level pi directory once; it then serves every project:

```bash
git clone https://github.com/zby/commonplace /tmp/commonplace-checkout
mkdir -p ~/.pi/agent/extensions ~/.pi/agent/agents
cp -R /tmp/commonplace-checkout/.pi/extensions/subagent ~/.pi/agent/extensions/subagent
cp /tmp/commonplace-checkout/.pi/agents/commonplace-worker.md ~/.pi/agent/agents/
```

Restart pi (or `/reload`). The `subagent` tool should appear and
`commonplace-worker` should be listed as an agent. The extension's notes are in
the checkout's `.pi/README.md`. An unchanged user-level copy passed a fresh-worker
installed-file read on Linux with pi 1.3.0 and OpenAI Astra. This does not certify
Windows/macOS workers or complete delegating-skill workloads; see the
[delivery acceptance record](./kb/reports/retained/framework-delivery-acceptance-2026-11-03.md).

The Commonplace source checkout does not run `commonplace-init`. It is where the library is authored, and its committed `.claude/skills/` and `.agents/skills/` symlinks cover all its skills.

On a Windows checkout without symlink support, Git may materialize these
relative symlinks as plain files. If a `cp-skill-*` skill is undiscoverable,
read and follow its canonical `kb/instructions/<skill>/SKILL.md` directly.
Do not run `commonplace-init` to repair the source checkout.

During source-checkout work, start with `uv run pytest tests/commonplace/general`.
Add affected suites and run relevant slow tests according to
[test selection](./tests/README.md). Run lint with `uv run ruff check .`.
Run the complete suite immediately before an actual push, or when explicitly
requested; a local commit does not require it. CI also runs it on pushes and
pull requests. There is no repository-managed pre-push test hook.
If a sandboxed Windows session cannot write
`.pytest_cache`, add `-p no:cacheprovider` to the selected test command; a cache-only warning
is not a test failure. The editable tool installation commands above work
in PowerShell too; after restarting the consuming process, use
`Get-Command commonplace-validate` to check discovery.

## 6. Start the runtime

Fully restart the agent runtime after `uv tool update-shell`, then confirm inside the agent that `commonplace-validate --help` resolves. Shell activation is not part of the contract. If the command works in a new terminal but not in the agent, diagnose how that runtime receives the user environment rather than reinstalling the package repeatedly.

From inside the running runtime, confirm the skills resolve by their `cp-skill-*` names:

```text
cp-skill-write
cp-skill-connect
cp-skill-health-check
cp-skill-library
```

If they don't, run `commonplace-init --check`, and `cp-skill-health-check` once it is visible.

## Pre-approve Commonplace commands in Claude Code (optional)

`commonplace-init` writes the library read rule; its current Windows form may still leave Claude library reads prompting, as noted above. Agents also run `commonplace-*` commands in ordinary work. If you use Claude Code, skip the per-command permission prompt by adding prefix-wildcard allow rules to `.claude/settings.local.json` (user-local, gitignored). Add one `Bash(<name>:*)` entry per `[project.scripts]` entry in `pyproject.toml`:

```json
{
  "permissions": {
    "allow": [
      "Bash(commonplace-validate:*)",
      "Bash(commonplace-relocate-note:*)"
    ]
  }
}
```

Init keeps your entries when it updates its read rule in the same file. Prefer `.claude/settings.local.json` over `.claude/settings.json` so the approvals stay local and aren't committed for other contributors.

## Troubleshooting command discovery

Use `uv tool list` to confirm installation and `uv tool dir --bin` to identify the expected executable directory. On Linux/macOS, `command -v` or `which -a` shows what wins on `PATH`; on PowerShell use `Get-Command -All`.

- **Tool missing:** install it with the step 2 command.
- **`uv tool list` warns of a malformed `llm-commonplace`, or the install fails with `Invalid environment … missing Python executable`:** files of the tool environment are gone, for example deleted by antivirus. `--reinstall` does not repair this. Run `uv tool uninstall llm-commonplace`, then the step 2 install command; on Windows, rerun the shim snippet afterwards.
- **Executable exists in uv's tool directory but bare name is missing:** run `uv tool update-shell`, then fully restart the consuming process. In CI, append the configured tool bin directory to `$GITHUB_PATH` instead of editing a profile.
- **Bare name resolves elsewhere:** an older project venv or another install is shadowing the uv tool. Remove or reorder that `PATH` entry. Do not make `uv tool install --force` the default repair; uv's conflict is evidence that command ownership needs to be resolved.
- **Only one IDE or agent fails:** that launch class did not inherit the updated user environment. Fix its supported environment configuration or exclude it from the support claim.
- **A newly added command is missing, or an import fails after an editable metadata change:** rerun the editable install with `--reinstall` so uv refreshes the existing tool environment. On Windows, use the signed system interpreter and rerun the shim snippet; see step 2.
- **A command warns that the project's Commonplace files are out of date:** a stub, `.commonplace/library.md`, or the read rule no longer matches the installed library. Rerun `commonplace-init` in the project.
- **A command reports that the Commonplace library is not available:** the installation has no library under its shared data. Reinstall the tool with the step 2 command.
- **Windows refuses to start a command, or a command hangs:** see [Windows: Smart App Control blocks the commands](#windows-smart-app-control-blocks-the-commands).
- **On Windows, uv fails with `UnknownIssuer`, or the tool is missing outside the Claude desktop app:** see [Windows: uv behind antivirus or inside the Claude desktop app](#windows-uv-behind-antivirus-or-inside-the-claude-desktop-app).

`cp-skill-health-check` performs the same classification, runs `commonplace-init --check`, and flags a library copy left by an older release.

### Windows: Smart App Control blocks the commands

On Windows 11 with Smart App Control on, a `commonplace-*` command can fail to start:

- PowerShell: `Program 'commonplace-source.exe' failed to run: An Application Control policy has blocked this file`
- Git Bash: `Permission denied`
- Occasionally a launch hangs and cannot be killed, even by a timeout; only a restart clears it.

The verdict varies: a command blocked in one session can run in the next. To confirm the cause, look for Code Integrity events 3077 that name the executable. A `VerifiedAndReputablePolicyState` of 1 means Smart App Control is on:

```powershell
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-CodeIntegrity/Operational'; Id=3077} -MaxEvents 20 |
  Where-Object Message -match 'commonplace-' | Select-Object TimeCreated, Message
(Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\CI\Policy').VerifiedAndReputablePolicyState
```

The executables in `uv tool dir --bin` are launchers that uv generates during install. They are unsigned and unique to each install, so Smart App Control has no reputation for them. When the tool is built over the python.org interpreter (step 2), the tool environment's own `python.exe` is a copy of python.org's signed launcher, and Smart App Control lets it run. Every Windows install therefore starts the commands through that interpreter, using shims placed ahead of uv's directory on `PATH`. Each shim is a `.cmd` file for PowerShell and cmd, plus an extensionless `sh` script for Git Bash. Run this once in PowerShell:

```powershell
& {
  $tool = Join-Path (uv tool dir) 'llm-commonplace'
  $py = Join-Path $tool 'Scripts\python.exe'
  if (-not (Test-Path $py)) { throw "No llm-commonplace tool environment at $tool. Check UV_TOOL_DIR in this shell." }
  if ((Get-AuthenticodeSignature $py).Status -ne 'Valid') { throw "The tool's Python launcher has no valid signature. Reinstall with the signed python.org interpreter before writing shims." }
  $pyPosix = '/' + $py.Substring(0,1).ToLower() + $py.Substring(2).Replace('\','/')
  $shims = Join-Path $HOME '.local\commonplace-shims'
  New-Item -ItemType Directory -Force $shims | Out-Null
  $ep = Get-Content (Get-ChildItem "$tool\Lib\site-packages\llm_commonplace-*.dist-info\entry_points.txt").FullName
  foreach ($line in $ep) {
    if ($line -match '^(commonplace-\S+) = ([\w.]+):(\w+)$') {
      $name, $mod, $fn = $Matches[1], $Matches[2], $Matches[3]
      $code = "import sys; sys.argv[0] = '$name'; from $mod import $fn; sys.exit($fn())"
      [IO.File]::WriteAllText("$shims\$name.cmd", "@`"$py`" -c `"$code`" %*`r`n")
      [IO.File]::WriteAllText("$shims\$name", "#!/bin/sh`nexec `"$pyPosix`" -c `"$code`" `"`$@`"`n")
    }
  }
  $userPath = [Environment]::GetEnvironmentVariable('Path', 'User')
  if (($userPath -split ';') -notcontains $shims) {
    [Environment]::SetEnvironmentVariable('Path', "$shims;$userPath", 'User')
  }
  "Wrote $((Get-ChildItem "$shims\*.cmd").Count) shims to $shims"
}
```

Paste the snippet into a PowerShell session rather than saving it as a `.ps1` file: Smart App Control can restrict unsigned scripts. If `uv tool dir` does not lead to the installed tool, the snippet stops before it changes anything. That happens, for example, when the shell has not inherited `UV_TOOL_DIR`. Then fully restart every shell, IDE, and desktop agent, as in step 2. In a new process, `(Get-Command commonplace-validate).Source` (PowerShell) or `command -v commonplace-validate` (Git Bash) should now resolve to `.local\commonplace-shims`, not to `uv tool dir --bin`. The shims shadow uv's launchers on purpose, so the shadowing advice above does not apply to them. `commonplace-init` and `cp-skill-health-check` recognize a shim this snippet wrote for the installed tool environment and do not report it. They still report any other file that shadows a command, including a shim left over from another tool directory: rerun the snippet to replace it. Releases up to 0.3.2 do not recognize the shims and report every command as shadowed; with those releases, keep the shims and ignore that report.

- **After an upgrade or reinstall:** rerun the snippet. The shims name modules, not versions, but a release can add or rename commands, and a reinstall into another tool directory moves `python.exe`. Rerunning the snippet is safe.
- **Argument limits:** the `.cmd` shims pass arguments through cmd.exe, so arguments containing `%`, `^`, or `"` may be altered in PowerShell and cmd. Git Bash's shims pass arguments unchanged.
- **Undo:** remove `.local\commonplace-shims` from the user `Path` and delete the directory.
- **`DLL load failed while importing <module>: An Application Control policy has blocked this file`:** the tool was built over a uv-managed interpreter, and Smart App Control refused one of its stdlib extensions (`_decimal`, `_asyncio` and `pyexpat` have been seen). The command may start and then fail, or silently fall back to slower code. Check with `& (Join-Path (uv tool dir) 'llm-commonplace\Scripts\python.exe') -c "import sys; print(sys._base_executable)"`; it should print the python.org path. If it does not, reinstall with the step 2 Windows command plus `--reinstall`, then rerun the snippet.
- **No administrator rights:** use a signed per-user python.org installation if your organization permits it, or ask an administrator to install the prerequisite. Discover and verify that interpreter in step 1. A uv-managed interpreter is not a substitute for the signed Python requirement when Smart App Control blocks it.
- **Antivirus blocks the tool environment's path:** if the install fails with `Access denied` while copying `venvlauncher.exe` to `…\llm-commonplace\Scripts\python.exe`, antivirus is blocking that exact path, typically after an earlier detection there. Install into another tool directory: set the user variable `UV_TOOL_DIR` to a new folder, restart the shell, rerun the step 2 Windows command, then rerun the snippet. The snippet finds the tool through `uv tool dir`.
- **Third-party antivirus:** products such as Avast can sandbox the launchers or delete files from the tool environment. If every command fails with `uv trampoline failed to canonicalize script path`, check the antivirus's quarantine or detection history, then repair the environment by rerunning the step 2 install command with `--reinstall`, using the same `--python` you installed with.
- **Do not turn Smart App Control off just for this.** Windows cannot turn it back on without a reinstall.
- **Do not test the install by launching every executable in a loop.** When launches stall, the loop can hang the machine. Check one command at a time.

### Windows: uv behind antivirus or inside the Claude desktop app

Each fix below is a user environment variable. Set it in PowerShell, then fully restart every shell, IDE and desktop agent, as in step 2. A process that was already running keeps its old environment. In the Claude desktop app, quit it completely, not just its window.

- **`uv tool install` fails with an `UnknownIssuer` certificate error:** antivirus that inspects HTTPS, such as Avast, replaces the server certificates with its own, and uv does not trust it by default. Tell uv to use the Windows certificate store, where the antivirus installs its root certificate:

  ```powershell
  [Environment]::SetEnvironmentVariable('UV_SYSTEM_CERTS', '1', 'User')
  ```

  `winget`'s Microsoft Store source fails the same way; step 1's `--source winget` avoids it.
- **A tool installed from the Claude desktop app is missing in other shells, or its Python link is broken:** the desktop app is a packaged Windows app, and Windows redirects its writes under `%APPDATA%` to a private copy. uv's default tool and Python directories are under `%APPDATA%`, so an install made from the app lands where other processes cannot see it. Move both directories out of `%APPDATA%` before installing, then rerun the step 2 Windows command and the shim snippet:

  ```powershell
  [Environment]::SetEnvironmentVariable('UV_TOOL_DIR', "$HOME\.local\share\uv\tools", 'User')
  [Environment]::SetEnvironmentVariable('UV_PYTHON_INSTALL_DIR', "$HOME\.local\share\uv\python", 'User')
  ```

  The snippet finds the tool through `uv tool dir`, so it follows `UV_TOOL_DIR`.
- **In a Commonplace checkout, `uv run` fails with `Trivial strip failed`:** the same redirection puts uv's cache under a long `…\Packages\AnthropicPBC.Claude_…\LocalCache\Local\uv\cache` path, and the package's file paths then exceed Windows' 260-character path limit, which applies unless long paths are enabled. Use a short cache path:

  ```powershell
  [Environment]::SetEnvironmentVariable('UV_CACHE_DIR', "$HOME\.cache\uv", 'User')
  ```

These settings change only where uv keeps its files and which certificates it trusts. They are harmless outside the desktop app and without antivirus, so on such a machine setting all of them before step 2 is simplest.

### Migrating an older project-local installation

Install and verify the user-level tool first. Then inspect any project `.envrc` that adds `.venv/bin` or `.venv\Scripts` to `PATH`. The exact two-line `.envrc` generated by older Commonplace releases can be removed after the fresh-process checks pass. An edited `.envrc` must be reviewed manually. Remove a project `.venv` only if you have confirmed it was used solely for Commonplace; it may still own the project's unrelated dependencies.

## Resulting layout

```text
my-project/
  .agents/
    skills/
      cp-skill-write/SKILL.md          stub, uncommitted
      cp-skill-connect/SKILL.md
      ...
      cp-skill-library/SKILL.md
  .claude/
    settings.local.json                read rule for the library, uncommitted
    skills/
      cp-skill-write/SKILL.md          stub, uncommitted
      ...
  .commonplace/
    library.md                         library root, entry points, skill index; uncommitted
  kb/
    notes/
    reference/
    instructions/
    sources/
    tasks/
    work/
    reports/
    log.md
  AGENTS.md
  CLAUDE.md
```

The project contains its own collections and their collection-local types, the two control-plane files, and init's uncommitted outputs. It contains no library files, no global types, and no skill bodies. Each person who clones the project runs `commonplace-init` once in their clone, because the uncommitted outputs name paths on their machine.

## Updating

**Theory library layout.** The Commonplace library's former `notes/` collection
is now `theory/`; the note type is unchanged. Project scaffolds still create
`kb/notes/`, and existing projects keep their collection names. Before upgrading
library references or command recipes from the old layout, follow
[Upgrade the Theory library layout](./kb/instructions/upgrade-the-theory-library-layout.md).
Init refreshes pointers; it does not rename project collections or repair
project-authored library references.

Upgrade the published user-level tool:

```bash
uv tool upgrade llm-commonplace
```

If uv answers "Nothing to upgrade" while a newer release exists, the installation carries a constraint from its original install: an exact version such as `llm-commonplace==0.3.3`, or an `exclude-newer` date. `uv tool upgrade` keeps both. Install the latest release over it:

```bash
uv tool install llm-commonplace@latest
```

The library changes in place: a new file read at the same library root sees the updated content. Nothing needs to be copied. A running agent may still rely on earlier reads, and its harness may retain old skill metadata; an upgrade does not replace that session context automatically. If the upgrade added, removed, or renamed a skill or changed a skill's description, `commonplace-*` commands warn in each project until you rerun init there:

```bash
commonplace-init
```

After init updates skill metadata, reload or restart the harness so it refreshes its loaded skill catalog. In pi 1.3.0, init alone left the advertised description unchanged; the actual TUI `/reload` refreshed it. Ask an ongoing session to reread the current instructions rather than rely on earlier results. These observations come from [synthetic Linux upgrade checks](./kb/reports/retained/framework-delivery-acceptance-2026-11-03.md), not certification of every real-release or cross-runtime upgrade.

For an editable source install, pull the checkout. Ordinary code and library changes are immediately visible; rerun `uv tool install --reinstall --python ">=3.11" --editable .` when installation metadata or dependencies changed.

To switch between an editable checkout and the published package, make the ownership change explicit:

```bash
uv tool uninstall llm-commonplace
uv tool install --python ">=3.11" llm-commonplace       # published
# or, from the checkout:
uv tool install --python ">=3.11" --editable .          # editable
```

The switch moves the library root, so rerun `commonplace-init` in every project immediately afterwards. Until then the stubs and `.commonplace/library.md` may still point at the old root, and an agent can read the old library without any warning; the warning appears only when a `commonplace-*` command or `commonplace-init --check` runs.

### Upgrading a project created with 0.3.3 or earlier

Releases after 0.3.3 replace the review and freshness commands, change the skill set and move workflow run data. Upgrade the tool and rerun `commonplace-init` as above, then finish the project by hand. Init repairs only its own outputs.

**What init does.** It creates stubs for the new skills `cp-skill-edit`, `cp-skill-review` and `cp-skill-automated-revision`, refreshes the stubs whose skills changed, and removes the stubs for `cp-skill-validate`, `cp-skill-revise-autoreason` and `cp-skill-write-multistage`. It creates `kb/workflow-state/` and updates `.gitignore`. Afterwards `commonplace-init --check` exits zero. Until init is rerun, the check exits non-zero and every `commonplace-*` command prints a warning that lists the stale, missing and extra stubs.

**What you do afterwards:**

1. **Merge the new control-plane templates.** Init does not change the active `AGENTS.md` or `CLAUDE.md`, and no command warns that they are out of date. Init recreates `AGENTS.md.template` and `CLAUDE.md.template`; compare each with its active file and carry the changes over, keeping the project's own goals, collections and tags. An `AGENTS.md` from 0.3.3 still points to `<library>/reference/navigation.md` and `<library>/instructions/FIX-SYSTEM.md`, which no longer exist, and names `cp-skill-validate`. It lacks the routing to `cp-skill-edit` and `cp-skill-automated-revision` and the rule that workflow run data belongs in `kb/workflow-state/data/current/`. Remove the templates when the merge is done.
2. **Update references to the library's former `notes/` collection** by following [Upgrade the Theory library layout](./kb/instructions/upgrade-the-theory-library-layout.md).
3. **Replace removed commands in project scripts and instructions.** The `commonplace-ack-*`, `commonplace-freshness-*`, `commonplace-create-review-jobs`, `commonplace-finalize-review-job`, `commonplace-review-job-list`, `commonplace-review-target-selector`, `commonplace-resolve-criteria`, `commonplace-warn-selector`, `commonplace-store-healthcheck` and `commonplace-guard-full-pass-report` commands are gone. Review now runs through `commonplace-review` and automated revision through `commonplace-revise`; see `<library>/reference/commands.md`.
4. **Decide what to do with the old state directories.** Init leaves `kb/reports/state/` and `kb/reports/cache/` in place and does not move their contents. The current commands keep run data under `kb/workflow-state/data/current/` and do not read the old directories. Review results are not migrated; delete the old directories once nothing in the project cites them.
5. **Compare preserved collection contracts.** Init reports the project files that differ from the current scaffold, such as `kb/sources/COLLECTION.md` and `kb/tags/COLLECTION.md`, and leaves them alone. Compare them with a fresh scaffold if the project should follow the current contracts.
6. **Restart every running agent session.** In the check below, a Claude Code session that was resumed after the upgrade listed only the skills whose stubs had changed or been added and no longer listed the unchanged ones. A fresh session listed all of them.

These steps come from one check on Linux with Claude Code on 2026-12-11: a project initialized with the published 0.3.3, then upgraded to a wheel built from the development head. The project had no review results, so the check did not exercise existing review state. That check used `uv tool install --force` with the wheel. On 2026-12-12 the tool and init steps were repeated with the published 0.4.0 and `uv tool upgrade llm-commonplace`, with the same results; the agent-session steps were not repeated.

### Maintainer acceptance triggers

The delivery workshop closed with bounded acceptance, not universal platform
certification. These triggers retain the untested cases and deferred defect;
run them in disposable projects, never by repairing a user's installation as
part of a diagnostic probe. Preserve failures and record the runtime, model,
permissions, installation version and whether the session was fresh or ongoing.
The [acceptance record](./kb/reports/retained/framework-delivery-acceptance-2026-11-03.md)
contains the tested limits and Git provenance for the original protocols.

| Owner | Trigger | Check or action |
|---|---|---|
| Release maintainer | Next published Commonplace release transition | Repeat real-release upgrade acceptance: library-only and skill changes, pointer checks/repair, ongoing-session rereads and harness refresh/restart. Synthetic V1–V4 checks do not substitute for this. |
| Runtime integration maintainer | A user reports upgrade trouble, or a relevant runtime changes resource loading | Repeat applicable live-session upgrade checks in that runtime. Do not infer its reload behavior from pi. |
| Init/library maintainer | A Windows user reports Claude library-read prompts | Revisit the deferred drive-letter rule defect. Test `//<lowercase drive>/<path>` generation and native Read access in a disposable project under default permissions, with a matched no-rule control. Do not generalize the tested C-drive result to UNC paths. |
| Installation maintainer with a macOS operator | A macOS host becomes available | Published-package install and installed-project delivery checks, including normal-policy external-library reads. |
| Runtime integration maintainer with the affected operator | An actual other-harness or enterprise-policy environment becomes available | Standing instructions, external reads, native/index routes and worker availability under normal policy; inability to run a case is a result. |
| Skill/index maintainer | A real workload needs a large index, unnamed-task triggering or additional skill metadata | Test discovery and triggering at that scale; small named synthetic checks are insufficient. |
| pi extension maintainer | Extension installation/launch behavior changes, or another platform needs worker acceptance | Repeat the unchanged user-level-copy check from a fresh installed-project session; require harness delegation and a fresh worker file read. |
| Dependency maintainer | Workjig locking behavior changes | Repeat strict recovery and in-lock evidence-read checks on Linux and Windows. Recover the 0.3.1 fixture with `git show 6bb76a807:kb/work/framework-delivery/workjig-031-recovery-fixture.py`; adapt its version guard explicitly for a new dependency version, never relax the read assertion to claim acceptance. |

The operator approved the real-release and other-runtime upgrade deferrals on
2026-11-03. Procedure portability remains separate from installation acceptance;
long-term antivirus behavior likewise requires field-use observations, not a
single successful install.
