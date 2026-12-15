# Recommendation grounding pilot

The [retained report](../../../kb/reports/retained/recommendation-grounding-20261215/README.md) records the method, verdicts and limitations. The ten notes are synthetic. Their agent-assigned [labels](./labels.json) are separate from the human-labelled fixtures.

To score a replay, load the JSON object and pass the entry keyed by each review’s `note` path to `score(review, entry, "semantic/grounding-alignment")` in [the fixture scorer](../../../scripts/score_labelled_fixtures.py). Check unmatched findings separately.
