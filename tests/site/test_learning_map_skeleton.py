"""Regression tests for the conceptual revision skeleton projection."""

import re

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
    assert "revision-entropy.html" in stage


@pytest.mark.parametrize("language", ["fr", "en"])
def test_conceptual_bridge_projection_uses_valid_list_items(language: str) -> None:
    """Bridge lists must expose list items directly to assistive technology."""
    artifacts = prepare_build(language)
    route_path = SITE / "includes" / f"generated-conceptual-route-{language}.qmd"
    projection = artifacts[route_path]
    bridge = projection.split(
        '<section class="conceptual-route-bridges"', maxsplit=1
    )[1].split("</section>", maxsplit=1)[0]

    assert re.search(r"<ul>\\s*<li>", bridge)
    assert not re.search(r"<ul>\\s*<ul>", bridge)
    assert bridge.count("<li>") == bridge.count("</li>")
