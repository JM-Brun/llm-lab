"""Regression tests for the conceptual revision skeleton projection."""

import pytest
from build_learning_map import SITE, prepare_build


@pytest.mark.parametrize("language", ["fr", "en"])
def test_entropy_stage_exposes_the_surprisal_to_entropy_chain(language: str) -> None:
    """The stage skeleton should show the canonical information-theory chain."""
    artifacts = prepare_build(language)
    route_path = SITE / "includes" / f"generated-conceptual-route-{language}.qmd"
    projection = artifacts[route_path]
    stage = projection.split('data-stage-id="prediction"', maxsplit=1)[1].split(
        "</details>", maxsplit=1
    )[0]

    distribution = (
        "Distribution conditionnelle du prochain token"
        if language == "fr"
        else "Next-token conditional distribution"
    )
    surprisal = "Surprise informationnelle" if language == "fr" else "Surprisal"
    entropy = "Entropie" if language == "fr" else "Entropy"
    relation = "contribue à" if language == "fr" else "contributes to"
    rationale = "espérance du surprisal" if language == "fr" else "expectation of surprisal"

    assert distribution in stage
    assert surprisal in stage
    assert entropy in stage
    assert relation in stage
    assert rationale in stage
    assert f"revision-entropy.html" in stage
