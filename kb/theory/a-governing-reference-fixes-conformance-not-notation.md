---
description: "Which behavior counts as conforming depends on the reference users adopt, not on the notation. Distinguishes permitted variation, reference defects and inadequate requirements."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, artifact-analysis]
---

# A governing reference fixes conformance, not notation

A team can keep the same English prompt and change which failures it treats as execution errors. If it adopts a frozen model and decoding procedure as the [governing reference](./definitions/governing-reference.md), another implementation that departs from that package is wrong for this operation. If the adopted package itself returns an unwanted summary, execution may have been correct and the chosen behavior inadequate. Adoption changes neither the English notation the author edits nor the prompt's [representational form](./definitions/representational-form.md): the model still interprets the same clauses rather than mechanically enforcing them as rules.

Two questions identify a mechanical standard for an operation: who holds the consumer to it, and which execution rules can be derived from it?

### Who holds the consumer to the reference?

A consumer held to the reference that departs from it is wrong. For C the reference is the standard; for Python it is the language reference together with CPython, so a CPython deviation from the language reference is a bug and a third-party interpreter that departs from both is wrong. Holding consumers to a reference is a convention of the language's users, so a project inherits it with the language; it does not have to adopt CPython for its scripts to count.

A system creates such a language only when it adopts a consumer as the reference: adopting a frozen prompt–model package for one operation makes the system the sole user of the language of prompts as that package reads them, and it holds the only consumer to the package. [Which reference governs decides what counts as a violation, not whether behavior can be formally described](./implementations-do-not-establish-shared-semantics.md).

The reference is external in its governing role; it need not be written in a different language from the artifact. An operation is interpreted relative to its governing rules, and the language's ability to describe or execute those rules does not remove the need to specify their interpretation.

### A formal semantics could be derived from the reference

[An implementation together with a machine model determines a formal account of execution](./implementations-do-not-establish-shared-semantics.md). A standard whose structure is exactly specified in the sense of Tarski's [1944 paper](../sources/tarski-semantic-conception-of-truth.ingest.md)—which expressions count, which terms are undefined, the rules of definition, which expressions are sentences, and under what conditions a sentence is asserted—supplies the material for one. Extending "asserted" to "an action permitted" is this account's adaptation, not Tarski's.

The clerk explains why derivation is possible. In [Copeland's account of the Church–Turing thesis](../sources/church-turing-thesis-sep.ingest.md), Turing's machines idealize human numerical computation, and an effective method consists of exact instructions carried out without insight. The account here uses that mechanical-procedure intuition: a human following a formal procedure is the clerk. The clerk is the explanation, not the definition.

The condition asks that each step of applying the reference be mechanically checkable. It does not ask that every consequence of the reference be decidable, which is stronger and often false.

Designating a judge does not supply a rule, so a reference that settles by unformalized judgment about what was intended, a contract's arbitrator or a workflow's human judge of "sufficient evidence", can settle a dispute without specifying mechanically how to decide it. The exclusion is the unformalized judgment, not the human. A protocol that takes a human decision as an input is the required external selection treated below: it formalizes the step without formalizing the judgment.

Users may accept a written formal semantics, as with Standard ML or WebAssembly, or rely on a standard or implementation from which one can be derived. A third possibility is that a formalization describes one consumer but nobody holds other consumers to it. These cases distinguish standards of execution, not kinds of notation.

## A formalization of a consumer is not the semantics of the language

A frozen language model is as formalizable as a compiler under the supplied machine assumptions. The formalization describes the consumer. It is the semantics of a language only when that language's users hold consumers to it. C's users hold every compiler to the standard, so a formalization derived from the standard is a formalization of C. A formalization derived from GCC describes GCC. Which of GCC's behaviors are C's is settled against the standard, and telling the bugs apart already requires it.

English's users hold no reader to the frozen model, so a reader that departs from it is not thereby wrong. A descriptive formalization of English answers to linguistic practice; formalizing the model does not make that model authoritative over the practice.

Change by use does not block a formal account of English in principle. A fixed update rule fed with new evidence is a fixed formal specification that tracks a changing practice, and a model with context can handle repair and redefinition within a conversation. Formalizing a model does not by itself make its behavior authoritative for English. Adopting the model for an operation establishes that authority within the adopting system, not for English's users generally.

A designated language reference changes through revision under its authority, and consumers between revisions are held to the reference in force. The asymmetry is in which side answers to which. A community that came to hold its readers to a model would have made a scoped language governed by that model; it would not have made the model the semantics of English.

A system that adopts the package for an operation creates a language of one user, prompts as this package reads them, and the package's formalization is that language's semantics. The prompt stays English text; the package does not become the standard for English. The two claims are about different languages.

Adopting the package does not, by that act alone, establish it as an adequate semantics of English: a descriptive account of English answers to the practice, and the adoption answers to the system. Tarski's remark that formalized languages of interest are fragments of natural languages provided with complete vocabularies and precise syntactical rules, or languages adequately translatable into natural languages ([Truth and Proof](../sources/tarski-truth-and-proof.ingest.md)), provides an analogy for the scoped language adoption creates. The application to adoption is this account's, not Tarski's. It is not a proof that English could not be described, and this account makes no such claim.

Merely requiring a procedure for formalizing a consumer fails as the criterion: every sufficiently specified implemented consumer has one. What picks out the language's governing semantics among consumer formalizations is who is held to which.

## Adoption changes the standard; codification changes the rule

Adopting a package fixes which behavior counts as conforming. Version pinning or observing repeatable results does not, by itself, establish adoption. Specify decoding too: the reference may prescribe a distribution rather than one output.

[Codification](./definitions/codification.md) instead rewrites an interpreted decision for mechanical execution. A validator can reject records missing a required field. The validator codifies that presence check, not the human judgment that the field's contents are adequate.

## What the reference leaves open

Four cases must be distinguished:

- **Permitted variation.** The rules settle the allowed alternatives. "Return either A or B" completely specifies the permitted behavior; different permitted outputs are not disagreement about what is permitted, as [the distinction between agreement and conformance](./implementations-do-not-establish-shared-semantics.md) explains.
- **Required external selection.** An input or an implementation parameter supplies the choice, and the reference says so.
- **An excluded guarantee.** The reference states in advance that it requires nothing for a case. This declared absence of any requirement completely specifies that no behavior is guaranteed. It is not a failure of the reference.
- **A defect in the reference.** The rules fail to settle what they were supposed to settle: an accidental ambiguity in a standard, or a case nobody foresaw. This is an undeclared absence, discovered on use, and it is the only one of the four that is a failure of the reference.

The [C11 committee draft N1570, §§3.4.1–3.4.4](../sources/wg14-n1570-behavior-definitions.ingest.md), supplies examples of the first three cases. Its unspecified behavior permits alternatives without further requirements on which is chosen in an instance. Implementation-defined behavior adds the requirement that each implementation document how the choice is made. Undefined behavior carries no requirements from that standard. The fourth case, a defect in the reference, is this account's distinction, not a fourth behavior category defined in those sections; §3.4.2 defines locale-specific behavior.

Whether a particular program reaches an open case can be undecidable, so these are claims about what the reference says, not about what a consumer can decide before running.

## What an inspector can establish

Adoption identifies the standard, not an affordable way to derive its consequences. The verdict on [decomposition-based answerability](./definitions/decomposition-based-answerability.md) depends on what an inspector can derive from the parts for a specified consumer, question, tolerance, evidence and budget. Adoption alone adds no evidence about the package's behavior.

Scale can put the derivation for a particular codebase question beyond budget. For a question about a prompt edit, a missing intermediate rule can do the same: the package's numerical operations need not state how it acts on the clause. Neither obstacle alone warrants an opaque verdict if another decomposition can answer within budget. Deliberate obfuscation can also obstruct inspection. The [opacity note](./symbolic-specification-does-not-guarantee-affordable-inspection.md) develops these mechanisms, their evidence, and the gap between the path on which a reference is readable and the path on which a question is asked.

Three questions stay apart:

1. Whether execution conformed to the reference.
2. What behavior the reference specifies, including variation and failure outputs.
3. Whether that behavior satisfies the requirement.

Opacity removes an affordable inspection route for the question at hand; evaluation then relies more on observations or explicitly retained uncertainty; a newly available certificate can change the verdict. None is a guaranteed substitute for understanding. For an adopted package, repair can mean editing the prompt or swapping the reference rather than locating and revising an instruction-level rule within it.

The adoption declares what the package specifies: the decoding procedure, the output distribution as permitted variation, and any error, refusal or clarification output the package produces. Execution either conforms to it or does not. A frozen package settles every input, so what is found on use is whether the specified behavior satisfies the requirement. An adopted package that always returns a wrong summary for one input executes exactly and fails the summarization requirement. That is an inadequacy, not a newly discovered gap in the reference.

With a governing reference, what counts as nonconformance is fixed, and the operation is testable against a reference. It is repeatable where the decoding procedure is deterministic and varies within the declared distribution where it is not. Readability determines the cost of finding out what the reference specifies and whether that behavior satisfies the requirement; adoption alone supplies no affordable route to those answers.

Reading a prompt can identify the clause to revise without showing what other outputs that revision will change.

## Unresolved choices are handled differently on each side

The claim here is an execution-contract claim. Execution follows declared transitions, and changes to the governing rules happen through a separately authorized process. A consumer following a mechanically specified procedure handles an unresolved choice only through a step the rules declare: an error, a declared default, an Ambiguous result, or a question to the user about the *input*. An interactive parser that offers two parses is asking which reading of the input sentence was intended. It is not asking its author what the grammar means. What codification removes is the channel for asking what the artifact itself means through a step the rules did not declare. Interactions the rules provide for remain, and they are declared in advance.

A consumer of natural language can ask the author what the artifact means, and in ordinary use does. When it cannot, because the author is unavailable or the run is noninteractive, it must either leave the readings open or choose, and the choice is its own. This is one application of the advice to [fix what the executor cannot determine](./fix-what-the-executor-cant-determine-not-what-it-will.md): a consequential choice that neither inherited rules nor authorized execution evidence can settle must be fixed before handoff. It is also one reason [progressive constraining commits only after patterns stabilize](./progressive-constraining-commits-only-after-patterns-stabilize.md): the move removes the channel for asking what the rule means, so the rule must already be right. The availability of an undeclared channel is a feature of this interpretation regime, not a standalone test of form.

## Boundary cases

| Case | What governs execution? | What can the inspector establish? |
|---|---|---|
| English prompt under an adopted package | The package, including decoding | A sampled response is evidence for that run, not a rule for a revised prompt. |
| English prompt with an enforced output enum | The decoder grammar governs allowed outputs, not the English requirement | Given the enforced grammar, an excluded value remains impossible after edits that leave the grammar in force. |
| Workflow waiting for human approval | The transition rule requires an approval input | From the rule the reviewer can exclude advancing without approval, not predict the human decision. |
| Tensor multiplication | The operation specification governs the arithmetic | Entries and wiring can supply exact numerical rules. Deriving an instruction-level effect from them is a separate cost question. |
| Stripped executable | The instruction set governs each operation | Exact elementary rules need not give an affordable answer about the whole program. |

## Scope

The account distinguishes the standard of execution from its adequacy to the requirement and from the evidence that a particular execution conformed. Natural-language interpretation can still violate an unambiguous instruction, as [the two prompting accounts](./prompting-changes-failure-diagnosis-with-the-semantic-reference.md) illustrate.

Semantic closure and universality are not premises of this classification. Whether they distinguish English from formalized languages remains outside the account. Tarski's [1944 discussion](../sources/tarski-semantic-conception-of-truth.ingest.md) says the consistency question has no exact meaning for everyday language and offers only a guess about an exactly specified language resembling it. His truth-predicate restrictions do not establish a prohibition on executing instructions. This account makes no impossibility claim about a formal description of English.

---

Relevant Notes:

- [Representational form](./definitions/representational-form.md) — defined-in: what the prompt expresses and how the model uses it, independently of adoption
- [Codification](./definitions/codification.md) — defined-in: the move into symbolic form by rewriting a decision for mechanical execution
- [Implementations do not establish shared semantics](./implementations-do-not-establish-shared-semantics.md) — grounds: formalizing a consumer supplies a model of execution, not authority or conformance to a language
- [Symbolic specification does not guarantee affordable inspection](./symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: separates governance from affordable inspection and develops the three opacity mechanisms and probing bounds
- [Prompting changes failure diagnosis with the semantic reference](./prompting-changes-failure-diagnosis-with-the-semantic-reference.md) — grounds: multiple reasonable readings differ from execution variation or instruction violation
- [An author should fix what the executor can't determine, not what it will](./fix-what-the-executor-cant-determine-not-what-it-will.md) — grounds: choices unavailable to authorized execution must be settled before handoff
- [Progressive constraining commits only after patterns stabilize](./progressive-constraining-commits-only-after-patterns-stabilize.md) — extends: observation precedes committing a reading to a reference
