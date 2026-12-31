# Twenty-one repairs before someone questioned the assignment

[Examples](./README.md) · [Optional for outline §4](../outline.md#4-who-directs-the-next-investigation)

**Role.** Show the difference between answering an objection to a claim and asking why the argument needs that claim. Keep the fresh readers in the story: otherwise it sounds as though only people can question a premise.

## Draft passage

> Model reviewers helped us make 21 local repairs to two drafts about how agents might discover new concepts. One draft promised that a search used no gradient descent. But what if one of the programs being tested used gradient descent? We could qualify the promise.
>
> Then the human directing the review asked what the first draft was supposed to establish. Did the argument need that promise at all?
>
> We’d been trying to answer several questions at once. What could a search find in principle? Did limits on what a model could suggest also limit the search as a whole? Would the model’s suggestions make the search cheaper? Separating those questions changed what we had to defend.
>
> Could agents step back like that? The human operator commissioned a pilot. Two agents in fresh sessions of the same model were asked to reconsider both original drafts. Both questioned whether the second draft argued against a conclusion its source actually drew. Neither explained how trying to make the two arguments together was getting in the way.
>
> The agents didn’t choose which drafts to revisit. Would an agent have interrupted the repairs on its own?

## Evidence and limits

The [case study](../../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md) links the [automated revisions and operator-approved corrections](https://github.com/zby/commonplace/commit/8ad70cff812bfe05a49932b5c8cdf3aa851e6668). The operator approved patches before reframing the first note. The authors separated the questions; whether model guidance reduces the cost remained open.

The [pilot protocol](https://github.com/zby/commonplace/commit/d1c425bd3d626c8fa3afb3abe0f406483922a4ec) records that the operator commissioned the pilot and the pair was selected with hindsight. The readers did not see the operator’s question, review history or revisions. The stricter criterion about interference between the drafts was set before dispatch. A single scorer knew the rewrite when judging both responses. Two readings establish neither a rate nor that a human was indispensable.

If the article already uses [the robot review](./silent-question-shift.md#how-much-weight-can-the-robot-carry), shorten the technical setup rather than cutting the invitation or the mixed result. For a human policy decision without a fresh-reader comparison, see [the publication example](./scoped-findings.md).
