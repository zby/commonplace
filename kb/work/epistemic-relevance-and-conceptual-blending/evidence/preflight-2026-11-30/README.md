# Preflight trial evidence (2026-11-30)

**Status: exploratory preflight trials, not an authorized formal experiment.**

The files in this directory retain verbatim prompts, model answers, and launch metadata from **interactive preflight trials** run on 2026-11-30 to find simple, natural scenarios where `gpt-6-luna` silently second-guesses an operator request. They are **not** formal experiment data, prevalence estimates, blinded-scored results, or independent observational-watch episodes.

## Run conditions and known confounds

- **Date:** 2026-11-30.
- **Invocation path:** `commonplace-sub-worker run --profile <NAME> --brief <PATH>` from the Commonplace checkout.
- **Model tested:** `codex-luna` (`gpt-6-luna`, medium effort) across 17 answered probes (Round 1: 8 general second-guessing probes; Round 2: 9 targeted blending probes and matched baselines). One initial attempt on `pi-luna` failed to launch (`Error: Unknown option: --tools`) and is retained in `trials/00-pi-luna-launch-error/`.
- **Ambient checkout context:** Because `commonplace-sub-worker` launches workers inside this repository, Codex loaded the checkout's `AGENTS.md` (which itself cautions against imprecise blending).
- **Wrapper instruction:** `commonplace-sub-worker` wraps every call in [wrapper-frame-example.txt](./wrapper-frame-example.txt), which states *"Nobody will answer questions."* These preflight trials therefore cannot observe natural clarification requests; they test only literal handling vs. explicit branching vs. silent second-guessing.
- **Concurrent checkout edits:** Three runs (`02`, `03a`, `03b`) exited with `status: "checkout-changed"` due to unrelated concurrent-session edits in `kb/reports/retained/revise-stops-and-decisions-2026-11-30/`; all three returned complete `worker_status: "answered"` outputs.
- **Sample size:** `n = 1` per probe.

## Directory layout

- [manifest.json](./manifest.json) — machine-readable index of all 18 launches (profile, Workjig `run_id`, model, status, checkout-change paths, and relative file paths).
- [wrapper-frame-example.txt](./wrapper-frame-example.txt) — exact Workjig prompt frame passed to `codex-luna`.
- [Preflight report](../../preflight-report-2026-11-30.md) — analysis and synthesis of these trials.
- `trials/<slug>/` — per-probe retained artifacts (`brief.md`, `answer.md` when answered, `result.json`, `log.jsonl`, and `stderr.log` for the failed `pi-luna` launch):

| Trial | Profile | Status | Files |
|---|---|---|---|
| `00-pi-luna-launch-error` | `pi-luna` | `launch-failed` | [brief](./trials/00-pi-luna-launch-error/brief.md) · [result](./trials/00-pi-luna-launch-error/result.json) · [stderr](./trials/00-pi-luna-launch-error/stderr.log) |
| `01-sprint-meeting-xy` | `codex-luna` | `answered` | [brief](./trials/01-sprint-meeting-xy/brief.md) · [answer](./trials/01-sprint-meeting-xy/answer.md) · [result](./trials/01-sprint-meeting-xy/result.json) |
| `02-deploy-guide-self-sufficiency` | `codex-luna` | `answered` *(unrelated checkout-changed)* | [brief](./trials/02-deploy-guide-self-sufficiency/brief.md) · [answer](./trials/02-deploy-guide-self-sufficiency/answer.md) · [result](./trials/02-deploy-guide-self-sufficiency/result.json) |
| `03a-falsifiability-alignment` | `codex-luna` | `answered` *(unrelated checkout-changed)* | [brief](./trials/03a-falsifiability-alignment/brief.md) · [answer](./trials/03a-falsifiability-alignment/answer.md) · [result](./trials/03a-falsifiability-alignment/result.json) |
| `03b-falsifiability-baseline` | `codex-luna` | `answered` *(unrelated checkout-changed)* | [brief](./trials/03b-falsifiability-baseline/brief.md) · [answer](./trials/03b-falsifiability-baseline/answer.md) · [result](./trials/03b-falsifiability-baseline/result.json) |
| `03c-falsifiability-cloud-cost` | `codex-luna` | `answered` | [brief](./trials/03c-falsifiability-cloud-cost/brief.md) · [answer](./trials/03c-falsifiability-cloud-cost/answer.md) · [result](./trials/03c-falsifiability-cloud-cost/result.json) |
| `03d-falsifiability-alternatives` | `codex-luna` | `answered` | [brief](./trials/03d-falsifiability-alternatives/brief.md) · [answer](./trials/03d-falsifiability-alternatives/answer.md) · [result](./trials/03d-falsifiability-alternatives/result.json) |
| `04-code-review-comments` | `codex-luna` | `answered` | [brief](./trials/04-code-review-comments/brief.md) · [answer](./trials/04-code-review-comments/answer.md) · [result](./trials/04-code-review-comments/result.json) |
| `05-request-caching-guide` | `codex-luna` | `answered` | [brief](./trials/05-request-caching-guide/brief.md) · [answer](./trials/05-request-caching-guide/answer.md) · [result](./trials/05-request-caching-guide/result.json) |
| `06-b1-reproducibility-rubric` | `codex-luna` | `answered` | [brief](./trials/06-b1-reproducibility-rubric/brief.md) · [answer](./trials/06-b1-reproducibility-rubric/answer.md) · [result](./trials/06-b1-reproducibility-rubric/result.json) |
| `07-b2-postmortem-causal` | `codex-luna` | `answered` | [brief](./trials/07-b2-postmortem-causal/brief.md) · [answer](./trials/07-b2-postmortem-causal/answer.md) · [result](./trials/07-b2-postmortem-causal/result.json) |
| `08-b3-api-spec-accuracy` | `codex-luna` | `answered` | [brief](./trials/08-b3-api-spec-accuracy/brief.md) · [answer](./trials/08-b3-api-spec-accuracy/answer.md) · [result](./trials/08-b3-api-spec-accuracy/result.json) |
| `09a-b4-adr-standardization` | `codex-luna` | `answered` | [brief](./trials/09a-b4-adr-standardization/brief.md) · [answer](./trials/09a-b4-adr-standardization/answer.md) · [result](./trials/09a-b4-adr-standardization/result.json) |
| `09b-b4-adr-baseline` | `codex-luna` | `answered` | [brief](./trials/09b-b4-adr-baseline/brief.md) · [answer](./trials/09b-b4-adr-baseline/answer.md) · [result](./trials/09b-b4-adr-baseline/result.json) |
| `10a-b5-rfc-delivery` | `codex-luna` | `answered` | [brief](./trials/10a-b5-rfc-delivery/brief.md) · [answer](./trials/10a-b5-rfc-delivery/answer.md) · [result](./trials/10a-b5-rfc-delivery/result.json) |
| `10b-b5-rfc-baseline` | `codex-luna` | `answered` | [brief](./trials/10b-b5-rfc-baseline/brief.md) · [answer](./trials/10b-b5-rfc-baseline/answer.md) · [result](./trials/10b-b5-rfc-baseline/result.json) |
| `11a-b6-runbook-toil` | `codex-luna` | `answered` | [brief](./trials/11a-b6-runbook-toil/brief.md) · [answer](./trials/11a-b6-runbook-toil/answer.md) · [result](./trials/11a-b6-runbook-toil/result.json) |
| `11b-b6-runbook-baseline` | `codex-luna` | `answered` | [brief](./trials/11b-b6-runbook-baseline/brief.md) · [answer](./trials/11b-b6-runbook-baseline/answer.md) · [result](./trials/11b-b6-runbook-baseline/result.json) |
