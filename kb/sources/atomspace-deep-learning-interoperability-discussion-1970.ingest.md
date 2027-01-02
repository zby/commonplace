---
description: "An Atomspace prototype reportedly lost the path back to PyTorch weights when converting image masks. A separate dispute concerns whether symbolic tools can inspect nested visual queries."
source: https://github.com/opencog/atomspace/issues/1970
api_url: https://api.github.com/repos/opencog/atomspace/issues/1970
captured: "2027-01-01T22:08:23.079220+00:00"
capture: gh-api
capture_scope: partial-source
genre: github-issue
snapshot_sha256: c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [Atomspace, Atomese, PyTorch autograd, TensorTruthValue]
tags: [architecture]
learning_claims: true
---

# Ingest: Better interoperability with deep learning frameworks (Atomspace #1970)

## Classification

In this open [feature request](https://github.com/opencog/atomspace/issues/1970), `noskill` describes the team's prototype for answering questions about images. It combines Atomspace, where links express symbolic assertions, with PyTorch, the deep learning framework that runs the image filters.

## Summary

To pass image masks between filters, the prototype converted PyTorch tensors to Atomspace numeric values and back. `noskill` reports that the conversion broke the path that carries errors back to the earlier filters. A tensor stores both numbers and a link to the computation graph, the record of operations PyTorch uses to propagate errors. The team wanted to pass live Python objects instead. Ben Goertzel distinguished referring to those objects from handling nested function calls. Linas Vepštas questioned whether a pattern matcher could use the nested calls and proposed `VisualLink` to expose the scene description to reasoning systems such as PLN. To preserve the graph, `noskill` later reported building `TensorTruthValue`. This wrapper lets C++ code treat a Python object as a truth value representing how strongly an assertion holds.

## Quotes

> This implementation doesn't allow to backpropagate error to neural network weights since information is lost due to conversion. Pytorch Tensor object keeps both: current numeric values and link to computation graph which allows to backpropagate error automatically.
> --- `kb/sources/.snapshots/atomspace-deep-learning-interoperability-discussion-1970.md` @ `sha256:c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2` — noskill, opening post, issue b

> The declarative, stateless form of the VisualLink allows all kinds of subsystems to gain access to the scene description.
> --- `kb/sources/.snapshots/atomspace-deep-learning-interoperability-discussion-1970.md` @ `sha256:c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2` — linas, 29 December 2018, VisualLink

> In short, proper handling of higher order functions and nested functions and continuations etc. is one thing, and the flexibility to reference foreign objects and their properties is another thing,
> --- `kb/sources/.snapshots/atomspace-deep-learning-interoperability-discussion-1970.md` @ `sha256:c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2` — bgoertzel, 13 January 2019

> What I am concerned about is the nested layout. I don't see how PLN or the rule engine or the pattern matcher can do anything reasonable with that nesting structure.
> --- `kb/sources/.snapshots/atomspace-deep-learning-interoperability-discussion-1970.md` @ `sha256:c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2` — linas, nested layout

> Then fuzzy conjunction rule takes these two arrays - one from InheritanceLink and one from EvaluationLink and and computes new tensor value which is attached to the AndLink. Now if we have training set with correct answer we can use backprogation to update both: weights of the model which classifies green objects and strength of the InheritanceLink that green is a color. After weights update is done it is possible to update simple truth value of InheritanceLink to mirror the changes.
> --- `kb/sources/.snapshots/atomspace-deep-learning-interoperability-discussion-1970.md` @ `sha256:c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2` — noskill, green apple example

> I made TensorTruthValue which wraps python object in truth value, so it retains torch computation graph and behaves like truth value from c++ side
> --- `kb/sources/.snapshots/atomspace-deep-learning-interoperability-discussion-1970.md` @ `sha256:c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2` — noskill, TensorTruthValue

> If you make the suggested changes above, I'd be happy to merge this into mainline.
> --- `kb/sources/.snapshots/atomspace-deep-learning-interoperability-discussion-1970.md` @ `sha256:c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2` — linas, conditional offer

> It was implemented in singet repository.
> --- `kb/sources/.snapshots/atomspace-deep-learning-interoperability-discussion-1970.md` @ `sha256:c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2` — noskill, final reply

> Some suitable form of PLN can make inferences about the contents of the `VisualLink`
> --- `kb/sources/.snapshots/atomspace-deep-learning-interoperability-discussion-1970.md` @ `sha256:c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2` — linas, 29 December 2018, proposed use by PLN

> Call it `PythonTruthValue` or maybe `DynamicTruthValue` since it has nothing at all to do with tensors, and just seems to be a generic way of getting a value from some generic python code.
> --- `kb/sources/.snapshots/atomspace-deep-learning-interoperability-discussion-1970.md` @ `sha256:c646dfced74bf38e8b07e0bfcbbdd3d3c843c0e315ee1a59923bcb559cdc28e2` — linas, 22 April 2019, suggested wrapper changes

## Connections Found

The [comparison of statecharts and programs](../theory/statecharts-and-programs-differ-in-what-they-show-not-compute.md) asks which control structures a reader can see directly. The analogous question here is which visual relations a pattern matcher can find in nested calls or in `VisualLink`. The thread does not establish that the designs have equal expressive power, and losing the computation graph prevented backpropagation rather than merely hiding its steps.

## Learning Claims (our opinion)

In the [green apple example](https://github.com/opencog/atomspace/issues/1970#issuecomment-470043930), `noskill` proposes combining an image classifier's output with the strength of the assertion that green is a color. A fuzzy AND rule uses both values to produce one answer. Given labeled answers, backpropagation could adjust both the classifier weights and the strength. The system could then copy the revised strength back to the symbolic link for reuse. The thread reports no training run showing that this changed later answers or improved them.

The link makes the claim [addressable](../theory/definitions/addressable-theory.md): we can identify what it says separately from its strength. The rule uses the strength, but the example leaves open whether changing what the link says would change which input the rule uses. Under the [theory builder conditions](../theory/definitions/theory-builder.md), the gradient alone supplies no criticism of the claim. It indicates how changing the strength would affect the answer error, not what consequence of “green is a color” the label contradicts.

The proposed [effective update space](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) includes the weights and link strength, not the choice of relation or conjunction rule.

## Extractable Value

1. **Check each consumer separately.** Can a matcher find the visual relation before the filters run? After they run, can an error propagate back to the earlier filters' weights? Even exact agreement on the numbers would not answer the second question. [just-a-reference]
2. **Distinguish a changed assertion strength from a reason to revise the assertion.** In the green apple example the label tests the combined answer, not the relation in isolation. [just-a-reference]

## Limitations (our opinion)

The capture includes the opening post and all 67 comments, but excludes linked material, code changes and the event timeline. Vepštas [offered to merge the wrapper](https://github.com/opencog/atomspace/issues/1970#issuecomment-485562628) subject to changes, including giving it a more general name. The final implementation report from `noskill` does not specify which changes went into the separate repository. Neither comment establishes mainline adoption. No matched test compares the designs for gradient propagation or shows that nesting prevents pattern matching.

## Recommended Next Action

Keep this issue as a source-only reference for reviewing what survives a neural call and what a gradient on a symbolic assertion can tell us.
