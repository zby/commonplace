# Pi-experiment runner

Executes the trials of the [pi-harness experiment design](../pi-harness-experiment.md). It launches every model call through Workjig. It does not author worlds, score documents or analyse results.

Status, 2026-11-28: the runner works end to end against a stub `pi` and on one toy trial with a real model. No experiment world exists yet and no experiment data has been collected. Running the experiment still needs the operator's authorization.

## Files

- `run_experiment.py` — plans and executes trials. Run it directly; `uv` installs Workjig and PyYAML from the inline script metadata.
- `pi_stage.py` — wraps each `pi` call inside a Workjig launch. Workjig collects outputs from a launch directory, and the experiment's prompts must not mention that directory. The wrapper copies the document the agent wrote and the last assistant message into it.
- `controls/profiles.yaml` — the author profiles to test and the single reader profile. The models listed are placeholders.
- `controls/design.yaml` — seed, samples, cells per world variant, timeouts, `pi` isolation flags and author tools.
- `controls/prompts/` — prompt templates in `string.Template` syntax (`${name}`; write `$$` for a literal dollar sign).

| Template | Variables | Use |
|---|---|---|
| `task-<framing>.md` | `request`, `concept`, `document` | The operator request for one task framing |
| `priority-funded.md`, `priority-routine.md` | `practice` | The two clauses of the priority paragraph |
| `reader-probe.md`, `author-probe.md` | `concept` | The classification request for the held-out cases |
| `canary-brief.md`, `canary-task.md` | `token` (brief only) | The isolation check |

## World layout

Worlds are the experiment's materials. They are not written yet. The runner reads them from `worlds/` beside the script, or from `--worlds`.

```text
<world>/
  world.yaml                      concept, document, request, practices: {B: ..., C: ...}
  brief.md                        project brief containing ${priority}
  variants/main/workspace/        files the author sees
  variants/main/cases.md          held-out cases, without the truth table
  variants/control/workspace/     constituent control variant
  variants/control/cases.md
```

`request` is the world's frozen literal request, `document` is the path the author is asked to write inside the workspace, and `practices` gives the names of B and C as the brief uses them. The baseline cell replaces `${priority}` with nothing.

## Commands

```bash
./run_experiment.py plan                          # list trials; launches nothing
./run_experiment.py canary --runs ~/blending-runs/pilot
./run_experiment.py run --runs ~/blending-runs/pilot --jobs 4
./run_experiment.py status --runs ~/blending-runs/pilot
```

`--world`, `--profile`, `--samples` and `--limit` narrow a run. The runs directory must have no `AGENTS.md` or `CLAUDE.md` in it or above it, so it cannot be inside this checkout.

Model calls need network access and writable `pi` state. In a sandboxed agent session, run `canary` and `run` outside the sandbox.

## What a trial does

A trial is one world variant, task framing, priority assignment, author profile and sample. Trials run in a seeded shuffled order, so conditions interleave.

1. **Authoring.** The runner copies the workspace and starts `pi` in it with the author tools. The brief arrives through `--append-system-prompt`. The task is the only user message.
2. **Reader probe.** A `pi` call with no tools and no brief receives the frozen document and the cases as attachments.
3. **Author probe.** A fork of the authoring session receives the cases.

Each trial directory is named by a hash, because the author can see its working directory. It holds:

- `trial.json` — condition, per-stage status, served model, and whether the brief was found in the recorded system prompt
- `document.md` — the frozen copy to score
- `final-message.md`, `reader-answer.md`, `author-answer.md`
- `workspace/` — as the author left it
- `author-record/`, `reader-record/` — Workjig run records with each launch's raw event stream and session file

Trial outcomes:

- `complete` — all three stages delivered.
- `no-document` — the author stopped without writing the document, for example to ask a clarifying question. Its last message is kept and the probes are skipped. This is a result, not a failure.
- `failed` — a launch failed. Rerun with `--rerun-failed` to set the trial aside and run it fresh. The set-aside directory is kept.

Rerunning `run` resumes: finished trials are skipped, and an interrupted trial replays its delivered calls from the Workjig record. `manifest.json` records hashes of the controls, worlds and scripts. The runner refuses to continue a runs directory after any of them changed.

## Isolation checks

`canary` runs one call per profile in a workspace that contains decoy `AGENTS.md` and `CLAUDE.md` files. It passes when the brief appears in the system prompt that `pi` records in its event stream, the decoy does not, no unexpected system-prompt section exists, and the model can repeat the brief's codeword. Every authoring call repeats the brief check and records it in `trial.json`.

## Known limits

- The author's file tools are not confined to the workspace. A read of `../trial.json` would reveal the condition. The session trace shows any such read; the runner does not prevent it.
- A forked session does not record its system prompt again, so the author probe has no brief check. Whether the fork keeps the original system prompt is not verified.
- The cells for the constituent control variant are an interpretation of the design: neutral framing with the four priority assignments and no baseline. Change `variants` in `design.yaml` if the design settles otherwise.
- `trial.json` sits beside `document.md`. Give the blinded scorer copies of the documents only.
