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
            step.entity_type == "computational_node" and step.entity_id == "positional-information"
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


def test_self_attention_route_focus_names_its_core_computational_operations(
    evidence_index: ProjectIndex,
) -> None:
    result = query_concept(evidence_index, "self-attention")
    paths = [
        path
        for path in result.paths
        if path.kind == "route-focus-computation"
        and any(
            step.entity_type == "computational_node"
            and step.entity_id
            in {
                "query-projection",
                "key-projection",
                "value-projection",
                "attention-score-computation",
                "attention-softmax",
                "attention-weights",
                "value-aggregation",
            }
            for step in path.steps
        )
    ]

    expected_by_page = {
        "fr/queries-keys-values": {
            "query-projection",
            "key-projection",
            "value-projection",
        },
        "en/queries-keys-values": {
            "query-projection",
            "key-projection",
            "value-projection",
        },
        "fr/scaled-dot-product-attention": {
            "attention-score-computation",
            "attention-softmax",
            "attention-weights",
            "value-aggregation",
        },
        "en/scaled-dot-product-attention": {
            "attention-score-computation",
            "attention-softmax",
            "attention-weights",
            "value-aggregation",
        },
    }
    actual_by_page: dict[str, set[str]] = {}
    for path in paths:
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        page_id = focus.details["page_id"]
        node = next(
            step
            for step in path.steps
            if step.entity_type == "computational_node"
            and step.entity_id in expected_by_page[page_id]
        )
        actual_by_page.setdefault(page_id, set()).add(node.entity_id)

        references = focus.details["references"]
        assert any(
            ref["type"] == "concept"
            and ref["id"] == "self-attention"
            and ref["role"] == "mobilizes"
            for ref in references
        )
        assert any(
            ref["type"] == "node" and ref["id"] == node.entity_id and ref["role"] == "objects"
            for ref in references
        )
        assert path.links[0].relation == "route-focus-mobilizes"
        assert path.links[1].relation == "route-focus-objects"
        assert path.links[2].relation == "focus-context-page"
        assert any("stage-mediated" in caveat.casefold() for caveat in path.caveats)

    for page_id, expected_nodes in expected_by_page.items():
        assert expected_nodes <= actual_by_page.get(page_id, set()), page_id


def test_transformer_route_focus_names_the_repeated_block_update(
    evidence_index: ProjectIndex,
) -> None:
    result = query_concept(evidence_index, "self-attention")
    paths = [
        path
        for path in result.paths
        if path.kind == "route-focus-computation"
        and any(
            step.entity_type == "computational_node" and step.entity_id == "block-update"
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
    } == {"fr/transformer", "en/transformer"}

    for path in paths:
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        assert any(
            ref["type"] == "concept"
            and ref["id"] == "self-attention"
            and ref["role"] == "mobilizes"
            for ref in focus.details["references"]
        )
        assert any(
            ref["type"] == "node" and ref["id"] == "block-update" and ref["role"] == "objects"
            for ref in focus.details["references"]
        )
        assert path.links[0].relation == "route-focus-mobilizes"
        assert path.links[1].relation == "route-focus-objects"
        assert path.links[2].relation == "focus-context-page"
        assert any("stage-mediated" in caveat.casefold() for caveat in path.caveats)


def test_prediction_route_focus_names_output_projection_and_vocabulary_distribution(
    evidence_index: ProjectIndex,
) -> None:
    logits_result = query_concept(evidence_index, "logits")
    logits_paths = [
        path
        for path in logits_result.paths
        if path.kind == "route-focus-computation"
        and any(
            step.entity_type == "computational_node"
            and step.entity_id
            in {"vocabulary-projection-parameters", "vocabulary-projection", "logits"}
            for step in path.steps
        )
        and any(
            step.entity_type == "route_focus"
            and step.details["page_id"] in {"fr/logits", "en/logits"}
            for step in path.steps
        )
    ]
    expected_logits = {
        "fr/logits": {"vocabulary-projection-parameters", "vocabulary-projection", "logits"},
        "en/logits": {"vocabulary-projection-parameters", "vocabulary-projection", "logits"},
    }
    actual_logits: dict[str, set[str]] = {}
    for path in logits_paths:
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        page_id = focus.details["page_id"]
        actual_logits.setdefault(page_id, set()).update(
            step.entity_id for step in path.steps if step.entity_type == "computational_node"
        )
        references = focus.details["references"]
        assert any(
            ref["type"] == "node"
            and ref["id"] == "final-hidden-states"
            and ref["role"] == "mobilizes"
            for ref in references
        )
        assert any(
            ref["type"] == "node"
            and ref["id"] == "vocabulary-projection-parameters"
            and ref["role"] == "objects"
            for ref in references
        )
    for page_id, expected_nodes in expected_logits.items():
        assert expected_nodes <= actual_logits.get(page_id, set()), page_id

    distribution_result = query_concept(evidence_index, "conditional-distribution")
    expected_distribution = {
        "fr/probabilites": {"vocabulary-softmax", "next-token-distribution"},
        "en/probabilities": {"vocabulary-softmax", "next-token-distribution"},
        "fr/entropy": {"next-token-distribution"},
        "en/entropy": {"next-token-distribution"},
    }
    actual_distribution: dict[str, set[str]] = {}
    for path in distribution_result.paths:
        if path.kind != "route-focus-computation":
            continue
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        page_id = focus.details["page_id"]
        if page_id not in expected_distribution:
            continue
        actual_distribution.setdefault(page_id, set()).update(
            step.entity_id for step in path.steps if step.entity_type == "computational_node"
        )
    for page_id, expected_nodes in expected_distribution.items():
        assert expected_nodes <= actual_distribution.get(page_id, set()), page_id


def test_observed_scoring_route_focus_names_probability_to_nll_operations(
    evidence_index: ProjectIndex,
) -> None:
    expected_by_concept = {
        "sequence-likelihood": {
            "fr/vraisemblance": {
                "target-probability-value",
                "target-log-probability-computation",
                "target-log-probability",
            },
            "en/likelihood": {
                "target-probability-value",
                "target-log-probability-computation",
                "target-log-probability",
            },
        },
        "cross-entropy": {
            "fr/cross-entropy": {
                "target-probability-value",
                "target-log-probability-computation",
                "token-nll",
            },
            "en/cross-entropy": {
                "target-probability-value",
                "target-log-probability-computation",
                "token-nll",
            },
        },
    }

    for concept_id, expected_by_page in expected_by_concept.items():
        result = query_concept(evidence_index, concept_id)
        actual_by_page: dict[str, set[str]] = {}
        for path in result.paths:
            if path.kind != "route-focus-computation":
                continue
            focus = next(step for step in path.steps if step.entity_type == "route_focus")
            page_id = focus.details["page_id"]
            if page_id not in expected_by_page:
                continue
            actual_by_page.setdefault(page_id, set()).update(
                step.entity_id for step in path.steps if step.entity_type == "computational_node"
            )
        for page_id, expected_nodes in expected_by_page.items():
            assert expected_nodes <= actual_by_page.get(page_id, set()), (
                concept_id,
                page_id,
            )


def test_training_route_focus_separates_gradients_optimizer_and_updated_parameters(
    evidence_index: ProjectIndex,
) -> None:
    result = query_concept(evidence_index, "gradient")
    expected_pages = {"fr/gradients", "en/gradients"}
    expected_nodes = {"gradients", "optimizer-update", "updated-parameters"}
    actual_by_page: dict[str, set[str]] = {}

    for path in result.paths:
        if path.kind != "route-focus-computation":
            continue
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        page_id = focus.details["page_id"]
        if page_id not in expected_pages:
            continue
        actual_by_page.setdefault(page_id, set()).update(
            step.entity_id for step in path.steps if step.entity_type == "computational_node"
        )
        references = focus.details["references"]
        assert any(
            ref["type"] == "node"
            and ref["id"] == "training-objective"
            and ref["role"] == "mobilizes"
            for ref in references
        )

    for page_id in expected_pages:
        assert expected_nodes <= actual_by_page.get(page_id, set()), page_id


def test_scoring_route_focus_names_nll_and_its_entropy_distinction(
    evidence_index: ProjectIndex,
) -> None:
    result = query_concept(evidence_index, "negative-log-likelihood")
    expected_pages = {
        "fr/vraisemblance",
        "en/likelihood",
        "fr/cross-entropy",
        "en/cross-entropy",
    }
    actual_pages: set[str] = set()

    for path in result.paths:
        if path.kind != "route-focus-computation":
            continue
        focus = next(step for step in path.steps if step.entity_type == "route_focus")
        page_id = focus.details["page_id"]
        if page_id not in expected_pages:
            continue
        actual_pages.add(page_id)
        references = focus.details["references"]
        assert any(
            ref["type"] == "concept"
            and ref["id"] == "negative-log-likelihood"
            and ref["role"] == "objects"
            for ref in references
        )
        if page_id.endswith("cross-entropy"):
            assert any(
                ref["type"] == "concept" and ref["id"] == "entropy" and ref["role"] == "mobilizes"
                for ref in references
            )

    assert actual_pages == expected_pages


def test_training_loop_route_focus_distinguishes_held_out_evaluation(
    evidence_index: ProjectIndex,
) -> None:
    result = query_concept(evidence_index, "held-out-evaluation")
    paths = [
        path
        for path in result.paths
        if path.kind == "route-focus-computation"
        and any(
            step.entity_type == "computational_node" and step.entity_id == "evaluation-metrics"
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
            ref["type"] == "concept" and ref["id"] == "overfitting" and ref["role"] == "mobilizes"
            for ref in references
        )
        assert any(
            ref["type"] == "node" and ref["id"] == "evaluation-metrics" and ref["role"] == "objects"
            for ref in references
        )
        assert path.links[0].relation == "route-focus-mobilizes"
        assert path.links[1].relation == "route-focus-objects"
        assert path.links[2].relation == "focus-context-page"
        assert any("stage-mediated" in caveat.casefold() for caveat in path.caveats)


def test_inference_route_focus_resolves_shared_topic_across_page_slugs(
    evidence_index: ProjectIndex,
) -> None:
    result = query_concept(evidence_index, "autoregressive-generation")
    generation_pages = {
        focus.details["page_id"]
        for path in result.paths
        if path.kind == "route-focus-computation"
        for focus in path.steps
        if focus.entity_type == "route_focus"
        and focus.details["page_id"] in {"fr/generation", "en/generation"}
    }

    assert generation_pages == {"fr/generation", "en/generation"}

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
