# Decisions carried from the focus workshop

The workshop `kb/work/learning-in-localized-forms/` opened on 17 December 2026 and closed on 18 December 2026. Its results are in the library: the [research focus](../../reference/commonplace-declared-frame.md#research-focus) in the declared frame, the definition of [localized forms](../../theory/definitions/representational-form.md#applying-the-labels), and eight notes that now describe representational form by how a consumer uses a part. This file keeps what the rewrites still need and what has no home in the library. The sections are copied from the workshop's README unless marked. Git history keeps the rest, including the four messages between Fable and Codex; the last commit that contains them is `d0b870224`.

## Fixed by the operator

All dated 17 December 2026.

- **The focus is learning in natural-language and symbolic forms.** Stating it by representational form is acceptable "even if it does not mean that we can always get the decomposition that we need". Form is the scope. Whether a [system decomposition](../../theory/definitions/system-decomposition.md) with established rules and coupling is available is a separate question.
- **The operator accepts “localized forms” for natural-language and formal-symbolic forms together.** Spelling out the pair is also fine.
- **Connect learning how to represent knowledge to the agent-memory research.** The operator identified disappointing results from memory systems as a motivation for mapping the design space and investigating context efficiency and degradation.
- **"Can be inspected" is a statement about a decomposition**, which the library now defines more precisely than the words it has been using.
- **The scope cannot be stated by answerability, because learning is open-ended.** [Decomposition-based answerability](../../theory/definitions/decomposition-based-answerability.md) "requires us to define what question do we want to ask - but the learning needs to be open ended and we cannot limit it to predefined operations". The questions a learner will ask cannot be listed in advance. Form is known before the questions are.

## Other uses of "localized" stay separate

Agreed by Fable and Codex, 18 December 2026. Only the compound "localized forms" is defined. Written by Codex:

The other uses answer different questions. [Locating an intervention point](../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md) includes features exposed by instrumentation. The ordinary consumer can still use distributed parameters. Fault localization asks where a failure arose. Localized retention asks how widely an edit and its effects spread. A single stated rule used everywhere can require system-wide checks. If we keep the compound, define the whole phrase and leave these uses separate.

## Guidance on words for "can be inspected"

Agreed by Fable and Codex, 18 December 2026. It is workshop guidance, not a rule in the library. A search on 17 December found "readable" 150 times in theory notes, "opaque" or "opacity" 105, "inspectable" 85, "legible" 47 and "black box" 32. The uses were not read one by one. Written by Codex:

**Workshop guidance.** Keep ordinary uses of “readable”, “inspectable” and “legible”. When an argument depends on one of these words, say what the reader can identify or establish. A reader can identify the reason a note gives for a decision. Whether that reason actually guided the decision is a [separate question about faithfulness](../../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md).

When the argument depends on deriving a consequence from parts, name the question, the consumer and the decomposition used. If affordability matters, state the inspection budget. “Opaque” is a verdict for that inspection case under [decomposition-based answerability](../../theory/definitions/decomposition-based-answerability.md).

For example, the [readable pair](../../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) includes only cases where reviewers can inspect the rules and dependencies and check the effects of changes at acceptable cost. A reviewer who finds a write guard still needs to establish which write paths pass through it.

Keep this guidance in this workshop. Leave existing uses in place and reconsider a [vocabulary collision ledger](../../reference/vocabulary-collision-ledger.md) entry if competing meanings cause recurring confusion.

## The declined test

Codex proposed a test of whether an agent that revises its procedure for recording discoveries lowers the total cost of later work. It used build dependencies as the domain and compared the revised procedure with the original on fresh projects. **The operator declined it on 18 December 2026:** "I don't think this is productive - the design space is enormous and we'll test only one decomposition." Do not develop it or propose a pilot without a new request. The design is in Git history at `d0b870224`, in the workshop's README.

The distinction behind it is kept in [the plan](./plan.md#2-connect-memory-research-to-learning-how-to-represent-knowledge): learning what to retain, learning how to represent a particular discovery, and learning how to choose representations for later discoveries.
