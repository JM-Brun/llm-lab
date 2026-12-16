"""Regression coverage for observed-target scoring route-focus paths."""

from __future__ import annotations

from pathlib import Path

import pytest
from cross_graph_query import query_concept
from project_index import ProjectIndex

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def evidence_index() -> ProjectIndex:
    return ProjectIndex.build(ROOT, include_evidence=True)


@pytest.mark.parametrize(
    ("page_ids", "expected_output"),
    [
        (
            {"fr/vraisemblance", "en/likelihood"},
            "sequence-likelihood",
        ),
        (
            {"fr/cross-entropy", "en/cross-entropy"},
            "token-nll",
        ),
    ],
)
def test_observed_target_scoring_focus_names_probability_extraction(
    evidence_index: ProjectIndex,
    page_ids: set[str],
    expected_output: str,
) -> None:
    result = query_concept(evidence_index, "observed-target")
    paths = [
        path
        for path in result.paths
        if path.kind == "route-focus-computation"
        and any(
            step.entity_type == "computational_node"
            and step.entity_id == "target-probability-value"
            for step in path.steps
        )
    ]

    actual_pages = {
        next(
            step.details["page_id"]
            for step in path.steps
            if step.entity_type == "route_focus" and step.details is not None
        )
        for path in paths
    }
    assert page_ids <= actual_pages

    for path in paths:
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        references = focus.details["references"]
        assert any(
            ref["type"] == "concept"
            and ref["id"] == "observed-target"
            and ref["role"] == "mobilizes"
            for ref in references
        )
        assert any(
            ref["type"] == "node"
            and ref["id"] == "target-probability"
            and ref["role"] == "mobilizes"
            for ref in references
        )
        assert any(
            ref["type"] == "node"
            and ref["id"] == "target-probability-value"
            and ref["role"] == "objects"
            for ref in references
        )
        assert path.links[0].relation == "route-focus-mobilizes"
        assert path.links[1].relation == "route-focus-objects"
        assert path.links[2].relation == "focus-context-page"
        assert any("stage-mediated" in caveat.casefold() for caveat in path.caveats)
