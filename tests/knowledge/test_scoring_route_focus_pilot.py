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


def test_observed_target_scoring_focus_names_probability_extraction(
    evidence_index: ProjectIndex,
) -> None:
    result = query_concept(evidence_index, "observed-target")
    paths = [path for path in result.paths if path.kind == "route-focus-computation"]
    target_value_paths = [
        path
        for path in paths
        if any(
            step.entity_type == "computational_node"
            and step.entity_id == "target-probability-value"
            for step in path.steps
        )
    ]

    expected_node_by_page = {
        "fr/cross-entropy": "token-nll",
        "en/cross-entropy": "token-nll",
    }
    likelihood_pages = {"fr/vraisemblance", "en/likelihood"}
    paths_by_page: dict[str, list[object]] = {}
    target_paths_by_page: dict[str, list[object]] = {}
    for path in paths:
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        page_id = focus.details["page_id"]
        paths_by_page.setdefault(page_id, []).append(path)
        if path in target_value_paths:
            target_paths_by_page.setdefault(page_id, []).append(path)

        if path not in target_value_paths:
            continue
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
        if focus.details["page_id"] in {"fr/vraisemblance", "en/likelihood"}:
            assert any(
                ref["type"] == "concept"
                and ref["id"] == "sequence-likelihood"
                and ref["role"] == "objects"
                for ref in references
            )
        assert path.links[0].relation == "route-focus-mobilizes"
        assert path.links[1].relation == "route-focus-objects"
        assert path.links[2].relation == "focus-context-page"
        assert any("stage-mediated" in caveat.casefold() for caveat in path.caveats)

    for page_id in likelihood_pages | set(expected_node_by_page):
        page_paths = paths_by_page.get(page_id, [])
        target_paths = target_paths_by_page.get(page_id, [])
        assert page_paths, page_id
        assert target_paths, page_id
        if page_id in expected_node_by_page:
            expected_id = expected_node_by_page[page_id]
            assert any(
                any(
                    step.entity_type == "computational_node"
                    and step.entity_id == expected_id
                    for step in path.steps
                )
                for path in page_paths
            ), page_id
