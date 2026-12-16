"""Regression coverage for explicit pedagogical cross-graph references."""

from __future__ import annotations

from pathlib import Path

import pytest
from cross_graph_query import query_concept
from project_index import ProjectIndex

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def evidence_index() -> ProjectIndex:
    return ProjectIndex.build(ROOT, include_evidence=True)


def test_positional_encoding_route_focus_names_its_computational_object(
    evidence_index: ProjectIndex,
) -> None:
    result = query_concept(evidence_index, "positional-encoding")
    paths = [
        path
        for path in result.paths
        if path.kind == "route-focus-computation"
        and any(
            step.entity_type == "computational_node"
            and step.entity_id == "positional-information"
            for step in path.steps
        )
    ]

    assert paths
    assert {
        next(
            step.details["page_id"]
            for step in path.steps
            if step.entity_type == "route_focus" and step.details is not None
        )
        for path in paths
    } == {"fr/positional-encoding", "en/positional-encoding"}

    for path in paths:
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        references = focus.details["references"]
        assert any(
            ref["type"] == "concept"
            and ref["id"] == "positional-encoding"
            and ref["role"] == "objects"
            for ref in references
        )
        assert any(
            ref["type"] == "node"
            and ref["id"] == "positional-information"
            and ref["role"] == "objects"
            for ref in references
        )
        assert path.links[0].relation == "route-focus-objects"
        assert path.links[1].relation == "route-focus-objects"
        assert path.links[2].relation == "focus-context-page"
        assert any("stage-mediated" in caveat.casefold() for caveat in path.caveats)
