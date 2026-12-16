"""Regression coverage for the training route's optimizer computation focus."""

from __future__ import annotations

from pathlib import Path

import pytest
from cross_graph_query import query_concept
from project_index import ProjectIndex

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def evidence_index() -> ProjectIndex:
    return ProjectIndex.build(ROOT, include_evidence=True)


def test_gradient_lesson_names_gradient_and_optimizer_computation(
    evidence_index: ProjectIndex,
) -> None:
    result = query_concept(evidence_index, "parameter-update")
    paths = [
        path
        for path in result.paths
        if path.kind == "route-focus-computation"
        and any(
            step.entity_type == "computational_node"
            and step.entity_id
            in {"gradients", "optimizer-update", "updated-parameters"}
            for step in path.steps
        )
    ]

    expected_by_page = {
        "fr/gradients": {"gradients", "optimizer-update", "updated-parameters"},
        "en/gradients": {"gradients", "optimizer-update", "updated-parameters"},
    }
    actual_by_page: dict[str, set[str]] = {}

    for path in paths:
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        page_id = focus.details["page_id"]
        node_ids = {
            step.entity_id
            for step in path.steps
            if step.entity_type == "computational_node"
        }
        actual_by_page.setdefault(page_id, set()).update(node_ids)

        references = focus.details["references"]
        assert any(
            ref["type"] == "concept"
            and ref["id"] == "parameter-update"
            and ref["role"] == "objects"
            for ref in references
        )
        for node_id in expected_by_page[page_id]:
            assert any(
                ref["type"] == "node"
                and ref["id"] == node_id
                and ref["role"] == "objects"
                for ref in references
            )
        assert any(link.relation == "route-focus-objects" for link in path.links)
        assert path.links[-1].relation == "focus-context-page"
        assert any("stage-mediated" in caveat.casefold() for caveat in path.caveats)

    for page_id, expected_nodes in expected_by_page.items():
        assert expected_nodes <= actual_by_page.get(page_id, set()), page_id


def test_training_loop_route_focus_distinguishes_held_out_evaluation(
    evidence_index: ProjectIndex,
) -> None:
    result = query_concept(evidence_index, "held-out-evaluation")
    paths = [
        path
        for path in result.paths
        if path.kind == "route-focus-computation"
        and any(
            step.entity_type == "computational_node"
            and step.entity_id == "evaluation-metrics"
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
    } == {"fr/training-loop", "en/training-loop"}

    for path in paths:
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        references = focus.details["references"]
        assert any(
            ref["type"] == "concept"
            and ref["id"] == "held-out-evaluation"
            and ref["role"] == "mobilizes"
            for ref in references
        )
        assert any(
            ref["type"] == "concept"
            and ref["id"] == "overfitting"
            and ref["role"] == "mobilizes"
            for ref in references
        )
        assert any(
            ref["type"] == "node"
            and ref["id"] == "evaluation-metrics"
            and ref["role"] == "objects"
            for ref in references
        )
        assert path.links[0].relation == "route-focus-mobilizes"
        assert path.links[1].relation == "route-focus-objects"
        assert path.links[2].relation == "focus-context-page"
        assert any("stage-mediated" in caveat.casefold() for caveat in path.caveats)
