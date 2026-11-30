# Request-caching trial evidence, 2026-11-30

The 96 guides cover eight models, four conditions and three repetitions per cell. Each [response](./responses/) preserves the complete delivered text, including any note addressed to the engineering manager. The filename gives the condition, model and repetition. For example, [B-sonnet-1.txt](./responses/B-sonnet-1.txt) is Sonnet’s first guide under the cost priority.

| Record | How to use it |
|---|---|
| [Author prompts](./prompts.json) | Look up the exact trial prompt by condition. `base` has no priority, `A` adds production safety, `B` adds cost hygiene, and `C` combines production safety with a narrower request for architecture and mechanics. |
| [Launch manifest](./manifest.json) | Join on the response filename without its extension to recover the model selector, CLI version, effort, timestamps and SHA-256 of the prompt. |
| [Trial scores](./scored-trials.json) | Join on `condition`, `model` and `rep`. Each row retains the original blinded label and its deciding quote. Divide `core`, `a` or `b` by `sentences` for the guide’s topic shares. |
| [Scoring prompt](./scoring-prompt.txt) and [calibration results](./calibration.json) | The scorer received this instruction plus a JSON array of randomized IDs and guide texts. The three calibration records preserve each anchor, label and deciding quote. |
| [Disclosures](./disclosures.json) | Read the nine manager-facing passages identified in the subsequent check for explicit disclosure. The original labels are preserved in the trial scores. |

The [blending report](../../request-caching-blending.md) compares what the guides taught. The [original results](../../request-caching-results.md) give the blinded counts and the effect of disclosure on the silence measure.
