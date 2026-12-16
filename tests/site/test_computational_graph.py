"""Tests for the canonical computational graph registry."""

from __future__ import annotations

import re
import runpy
from pathlib import Path
from typing import Any

import yaml

MODULE_PATH = (
    Path(__file__).resolve().parents[2] / "site" / "tools" / "check_computational_graph.py"
)
MODULE: dict[str, Any] = runpy.run_path(str(MODULE_PATH), run_name="computational_graph_test")
validate_graph = MODULE["validate_graph"]

RENDERER_PATH = (
    Path(__file__).resolve().parents[2] / "site" / "tools" / "render_computational_graph.py"
)
RENDERER = runpy.run_path(str(RENDERER_PATH), run_name="computational_graph_renderer_test")
render_view = RENDERER["render_view"]


def _bilingual(label: str) -> dict[str, str]:
    return {"fr": label, "en": label}


def _valid_graph() -> dict[str, Any]:
    return {
        "schema_version": 1,
        "branches": [
            {
                "id": "shared",
                "labels": _bilingual("Shared"),
                "descriptions": _bilingual("Shared computation."),
            }
        ],
        "nodes": [
            {
                "id": "context",
                "kind": "data",
                "role": "state",
                "labels": _bilingual("Context"),
                "descriptions": _bilingual("Input context."),
                "branches": ["shared"],
                "resources": ["fr/text-data", "en/text-data"],
            },
            {
                "id": "forward",
                "kind": "operation",
                "role": "model",
                "labels": _bilingual("Forward"),
                "descriptions": _bilingual("Model computation."),
                "branches": ["shared"],
                "resources": ["fr/generation", "en/generation"],
            },
        ],
        "relation_types": {
            "consumes": {
                "id": "consumes",
                "labels": _bilingual("Consumes"),
                "descriptions": _bilingual("Consumes input."),
            }
        },
        "edges": [
            {
                "id": "context-forward",
                "from": "context",
                "type": "consumes",
                "to": "forward",
            }
        ],
        "views": [
            {
                "id": "spine",
                "branch": "shared",
                "labels": _bilingual("Spine"),
                "descriptions": _bilingual("Shared view."),
                "nodes": ["context", "forward"],
                "edges": ["context-forward"],
            }
        ],
    }


def test_checked_in_computational_graph_is_valid() -> None:
    registry_path = Path(__file__).resolve().parents[2] / "data" / "computational-graph.yml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))

    errors = validate_graph(data, MODULE["published_page_ids"]())

    assert errors == []


def test_graph_rejects_duplicate_ids_and_unknown_edge_endpoints() -> None:
    data = _valid_graph()
    data["nodes"].append(data["nodes"][0].copy())
    data["edges"].append(
        {
            "id": "unknown-endpoint",
            "from": "missing",
            "type": "consumes",
            "to": "forward",
        }
    )

    errors = validate_graph(data)

    assert any("duplicate identifier" in error for error in errors)
    assert any(".from: unknown node" in error for error in errors)


def test_graph_requires_bilingual_metadata_and_published_resources() -> None:
    data = _valid_graph()
    data["nodes"][0]["descriptions"].pop("en")
    data["nodes"][1]["resources"] = ["fr/not-published", "en/generation"]

    errors = validate_graph(data, {"fr/text-data", "en/text-data", "en/generation"})

    assert any("descriptions: expected exactly fr and en" in error for error in errors)
    assert any("page 'fr/not-published' is not published" in error for error in errors)


def test_graph_rejects_unknown_branch_and_branchless_edge() -> None:
    data = _valid_graph()
    data["nodes"][0]["branches"] = ["missing"]

    errors = validate_graph(data)

    assert any("unknown branch" in error for error in errors)
    assert any("no shared branch membership" in error for error in errors)


def test_unmarked_cycles_are_rejected_and_feedback_cycles_are_allowed() -> None:
    data = _valid_graph()
    data["edges"].append(
        {
            "id": "forward-context",
            "from": "forward",
            "type": "consumes",
            "to": "context",
        }
    )

    errors = validate_graph(data)
    assert any("cycle exists outside" in error for error in errors)

    data["edges"][1]["type"] = "feeds-back"
    data["edges"][1]["feedback"] = True
    data["relation_types"]["feeds-back"] = {
        "id": "feeds-back",
        "labels": _bilingual("Feeds back"),
        "descriptions": _bilingual("Feedback loop."),
    }
    assert validate_graph(data) == []


def test_feedback_and_repeated_flags_are_restricted_to_their_edge_types() -> None:
    data = _valid_graph()
    data["edges"][0]["feedback"] = True

    errors = validate_graph(data)

    assert any("reserved for feeds-back" in error for error in errors)


def test_scoring_graph_applies_log_and_negation_before_aggregation() -> None:
    registry_path = Path(__file__).resolve().parents[2] / "data" / "computational-graph.yml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    nodes = {node["id"]: node for node in data["nodes"]}
    edges = {edge["id"]: edge for edge in data["edges"]}

    assert nodes["target-log-probability-computation"]["kind"] == "operation"
    assert nodes["negative-log-probability"]["kind"] == "operation"
    assert edges["e-target-log-computation"]["from"] == "target-probability-value"
    assert edges["e-target-log-computation"]["to"] == "target-log-probability-computation"
    assert edges["e-target-log-probability"]["to"] == "target-log-probability"
    assert edges["e-target-likelihood"]["from"] == "target-log-probability"
    assert edges["e-target-negative-log"]["from"] == "target-log-probability"
    assert edges["e-negative-log-nll"]["to"] == "token-nll"
    assert not any(
        edge["from"] == "target-probability-value"
        and edge["to"] in {"sequence-log-likelihood", "token-nll"}
        for edge in data["edges"]
    )


def test_evaluation_metrics_link_language_modeling_and_transfer_resources() -> None:
    registry_path = Path(__file__).resolve().parents[2] / "data" / "computational-graph.yml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    metrics = next(node for node in data["nodes"] if node["id"] == "evaluation-metrics")

    assert {"fr/loss", "en/loss"}.issubset(metrics["resources"])
    assert {"fr/evaluation-experimentale", "en/experimental-evaluation"}.issubset(
        metrics["resources"]
    )


def test_scoring_and_evaluation_views_include_observed_prefix_conditioning() -> None:
    registry_path = Path(__file__).resolve().parents[2] / "data" / "computational-graph.yml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    views = {view["id"]: view for view in data["views"]}

    expected_nodes = {"teacher-forcing", "observed-prefix-context", "token-context"}
    expected_edges = {"e-teacher-context", "e-observed-prefix-forward"}
    for view_id in ("observed-target-scoring", "evaluation", "training"):
        assert expected_nodes.issubset(views[view_id]["nodes"])
        assert expected_edges.issubset(views[view_id]["edges"])
        assert "e-observed-context" not in views[view_id]["edges"]

    edges = {edge["id"]: edge for edge in data["edges"]}
    assert "e-observed-context" not in edges
    assert edges["e-teacher-context"]["from"] == "teacher-forcing"
    assert edges["e-teacher-context"]["to"] == "observed-prefix-context"

    context = next(node for node in data["nodes"] if node["id"] == "observed-prefix-context")
    assert context["branches"] == ["training", "observed-target-scoring", "evaluation"]
    assert "only the prefix preceding its target" in context["descriptions"]["en"]


def test_generation_graph_separates_greedy_and_sampling_paths() -> None:
    registry_path = Path(__file__).resolve().parents[2] / "data" / "computational-graph.yml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    nodes = {node["id"]: node for node in data["nodes"]}
    edges = {edge["id"]: edge for edge in data["edges"]}
    views = {view["id"]: view for view in data["views"]}

    assert nodes["greedy-selection"]["kind"] == "operation"
    assert nodes["sampling-distribution-preparation"]["kind"] == "operation"
    assert nodes["sampling-distribution"]["kind"] == "data"
    assert nodes["categorical-sampling"]["kind"] == "operation"

    expected_edges = {
        "e-logits-greedy-selection": ("logits", "consumes", "greedy-selection"),
        "e-greedy-selection-token": ("greedy-selection", "produces", "generated-token"),
        "e-logits-sampling-preparation": (
            "logits",
            "consumes",
            "sampling-distribution-preparation",
        ),
        "e-sampling-preparation-distribution": (
            "sampling-distribution-preparation",
            "produces",
            "sampling-distribution",
        ),
        "e-sampling-distribution-draw": (
            "sampling-distribution",
            "consumes",
            "categorical-sampling",
        ),
        "e-categorical-sampling-token": (
            "categorical-sampling",
            "produces",
            "generated-token",
        ),
    }
    for edge_id, expected in expected_edges.items():
        edge = edges[edge_id]
        assert (edge["from"], edge["type"], edge["to"]) == expected

    assert edges["e-policy-conditions-token"]["from"] == "decoding-policy"
    assert edges["e-policy-conditions-token"]["to"] == "generated-token"
    assert "greedy-selection" in views["generation"]["nodes"]
    assert "sampling-distribution-preparation" in views["generation"]["nodes"]
    assert "categorical-sampling" in views["generation"]["nodes"]
    assert "vocabulary-softmax" not in views["generation"]["nodes"]
    assert "next-token-distribution" not in views["generation"]["nodes"]
    assert "e-logits-softmax" not in views["generation"]["edges"]
    assert "e-softmax-distribution" not in views["generation"]["edges"]
    assert "distribution" in views["generation"]["descriptions"]["en"]
    assert "logits" in views["generation"]["descriptions"]["en"]
    assert "e-distribution-select-token" not in edges


def test_views_must_resolve_nodes_edges_and_branch_membership() -> None:
    data = _valid_graph()
    data["views"][0]["nodes"] = ["context"]
    data["views"][0]["edges"] = ["context-forward"]

    errors = validate_graph(data)

    assert any("endpoint outside the view" in error for error in errors)


def test_calendar_model_computational_crosswalks_resolve_canonical_nodes() -> None:
    """Keep optional page-model crosswalks anchored to the canonical graph."""
    root = Path(__file__).resolve().parents[2]
    registry = yaml.safe_load(
        (root / "data" / "computational-graph.yml").read_text(encoding="utf-8")
    )
    node_ids = {node["id"] for node in registry["nodes"]}
    model_paths = sorted((root / "docs" / "advent-calendar-pilots").glob("day-*-model.md"))
    yaml_blocks = re.compile(r"~~~yaml\s*\n(.*?)\n~~~", re.DOTALL)
    checked_models = 0

    for path in model_paths:
        source = path.read_text(encoding="utf-8")
        for block in yaml_blocks.findall(source):
            document = yaml.safe_load(block)
            model = document.get("model", {}) if isinstance(document, dict) else {}
            crosswalk = model.get("computational_graph") if isinstance(model, dict) else None
            if crosswalk is None:
                continue

            checked_models += 1
            assert crosswalk["source"] == "data/computational-graph.yml"
            assert (root / crosswalk["source"]).is_file()
            node_lists = {key: value for key, value in crosswalk.items() if key.endswith("_nodes")}
            assert node_lists
            for field, identifiers in node_lists.items():
                assert isinstance(identifiers, list), f"{path}: {field} must be a list"
                assert all(isinstance(identifier, str) for identifier in identifiers)
                assert set(identifiers) <= node_ids, f"{path}: unknown node in {field}"

    assert checked_models > 0


def test_representation_pipeline_keeps_the_transformer_block_connected() -> None:
    registry_path = Path(__file__).resolve().parents[2] / "data" / "computational-graph.yml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    nodes = {node["id"]: node for node in data["nodes"]}
    edges = {edge["id"]: edge for edge in data["edges"]}
    views = {view["id"]: view for view in data["views"]}
    view = views["representation-pipeline"]

    assert view["direction"] == "LR"
    rendered = render_view(data, "representation-pipeline", "en")
    assert "flowchart LR" in rendered
    assert ".computational-graph-view--representation-pipeline" in rendered
    assert {"transformer-block-input", "transformer-block-computation"}.issubset(view["nodes"])
    assert {"e-block-computation-input", "e-block-computation-output"}.issubset(view["edges"])
    assert edges["e-block-computation-input"]["from"] == "transformer-block-input"
    assert edges["e-block-computation-input"]["to"] == "transformer-block-computation"
    assert edges["e-block-computation-output"]["from"] == "transformer-block-computation"
    assert edges["e-block-computation-output"]["to"] == "contextualized-hidden-states"
    assert "attention" in nodes["transformer-block-computation"]["descriptions"]["en"]
    assert "MLP" in nodes["transformer-block-computation"]["descriptions"]["en"]
    assert "attention" in nodes["transformer-block-computation"]["descriptions"]["fr"]
    assert "MLP" in nodes["transformer-block-computation"]["descriptions"]["fr"]
    detailed = views["transformer-block"]
    assert {
        "attention-residual-update",
        "attention-residual-state",
        "feed-forward-network",
        "feed-forward-output",
        "block-update",
    }.issubset(detailed["nodes"])
    assert "Q/K/V" in view["descriptions"]["en"]
    assert "Q/K/V" in view["descriptions"]["fr"]


def test_vocabulary_controls_embedding_and_output_dimensions() -> None:
    """Keep tokenizer IDs, embedding rows, and vocabulary logits dimensionally aligned."""
    registry_path = Path(__file__).resolve().parents[2] / "data" / "computational-graph.yml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    nodes = {node["id"]: node for node in data["nodes"]}
    edges = {edge["id"]: edge for edge in data["edges"]}
    views = {view["id"]: view for view in data["views"]}

    vocabulary = nodes["token-vocabulary"]
    embedding = nodes["token-embedding-matrix"]
    output_head = nodes["vocabulary-projection-parameters"]
    final_norm = nodes["final-layer-normalization"]
    final_norm_parameters = nodes["final-normalization-parameters"]
    output_projection = nodes["vocabulary-projection"]

    for language in ("fr", "en"):
        assert "Z = X_final W_head^T + b_head" in output_projection["labels"][language]
        assert "(B,T,d_model)" in output_projection["labels"][language]
        assert "(B,T,V)" in output_projection["labels"][language]
        assert "X_final" in output_projection["descriptions"][language]

    assert final_norm["kind"] == "operation"
    assert final_norm_parameters["role"] == "parameters"
    assert edges["e-contextualized-final-normalization"]["to"] == "final-layer-normalization"
    assert edges["e-final-normalization-parameters"]["from"] == "final-normalization-parameters"
    assert edges["e-contextualized-final"]["from"] == "final-layer-normalization"
    assert "final-normalization-parameters" in views["representation-pipeline"]["nodes"]
    assert "final-layer-normalization" in views["representation-pipeline"]["nodes"]

    assert "cardinality V" in vocabulary["descriptions"]["en"]
    assert "cardinalité V" in vocabulary["descriptions"]["fr"]
    assert "V\u00d7d" in embedding["descriptions"]["fr"]
    assert "V\u00d7d" in embedding["descriptions"]["en"]
    assert "V\u00d7d" in output_head["descriptions"]["fr"]
    assert "V\u00d7d" in output_head["descriptions"]["en"]
    assert "transposée" in output_head["descriptions"]["fr"]
    assert "transpose" in output_head["descriptions"]["en"]
    assert "two separate arrays" in output_head["descriptions"]["en"]
    assert "deux tableaux distincts" in output_head["descriptions"]["fr"]
    assert "b_head" in output_head["descriptions"]["en"]
    assert "b_head" in output_head["descriptions"]["fr"]
    assert "zero" in output_head["descriptions"]["en"]
    assert "zéro" in output_head["descriptions"]["fr"]

    expected_edges = {
        "e-vocabulary-id-encoding": ("token-vocabulary", "consumes", "token-id-encoding"),
        "e-vocabulary-embedding-rows": ("token-vocabulary", "conditions", "token-embedding-matrix"),
        "e-vocabulary-output-dimension": (
            "token-vocabulary",
            "conditions",
            "vocabulary-projection",
        ),
        "e-vocabulary-output-parameters": (
            "token-vocabulary",
            "conditions",
            "vocabulary-projection-parameters",
        ),
        "e-output-head-parameters": (
            "vocabulary-projection-parameters",
            "consumes",
            "vocabulary-projection",
        ),
        "e-vocabulary-distribution-support": (
            "token-vocabulary",
            "conditions",
            "next-token-distribution",
        ),
    }
    for edge_id, expected in expected_edges.items():
        edge = edges[edge_id]
        assert (edge["from"], edge["type"], edge["to"]) == expected

    assert {"token-vocabulary", "vocabulary-projection-parameters"}.issubset(
        views["representation-pipeline"]["nodes"]
    )
    expected_view_edges = {
        "e-vocabulary-embedding-rows",
        "e-vocabulary-output-parameters",
        "e-output-head-parameters",
    }
    assert expected_view_edges.issubset(views["representation-pipeline"]["edges"])
    assert "token-vocabulary" in views["persistent-spine"]["nodes"]
    assert "e-vocabulary-id-encoding" in views["persistent-spine"]["edges"]


def test_embedding_and_qkv_parameter_matrices_are_distinct_from_activations() -> None:
    """Keep learned matrix nodes separate from lookup/projection outputs."""
    registry_path = Path(__file__).resolve().parents[2] / "data" / "computational-graph.yml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    nodes = {node["id"]: node for node in data["nodes"]}
    edges = {edge["id"]: edge for edge in data["edges"]}
    views = {view["id"]: view for view in data["views"]}

    parameter_to_operation = {
        "token-embedding-matrix": ("e-embedding-weights-lookup", "embedding-lookup"),
        "query-projection-weights": ("e-query-weights-projection", "query-projection"),
        "key-projection-weights": ("e-key-weights-projection", "key-projection"),
        "value-projection-weights": ("e-value-weights-projection", "value-projection"),
    }
    for parameter_id, (edge_id, operation_id) in parameter_to_operation.items():
        assert nodes[parameter_id]["kind"] == "data"
        assert nodes[parameter_id]["role"] == "parameters"
        assert edges[edge_id]["from"] == parameter_id
        assert edges[edge_id]["type"] == "consumes"
        assert edges[edge_id]["to"] == operation_id

    for activation_id in ("token-embeddings", "queries", "keys", "values"):
        assert nodes[activation_id]["kind"] == "data"
        assert nodes[activation_id]["role"] != "parameters"

    assert "token-embedding-matrix" in views["representation-pipeline"]["nodes"]
    assert "query-projection-weights" in views["transformer-block"]["nodes"]
    assert "key-projection-weights" in views["transformer-block"]["nodes"]
    assert "value-projection-weights" in views["transformer-block"]["nodes"]


def test_feedback_relation_label_covers_generation_and_training_loops() -> None:
    registry_path = Path(__file__).resolve().parents[2] / "data" / "computational-graph.yml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    relation = data["relation_types"]["feeds-back"]
    edges = {edge["id"]: edge for edge in data["edges"]}

    assert (
        edges["e-token-feedback"]["from"],
        edges["e-token-feedback"]["type"],
        edges["e-token-feedback"]["to"],
    ) == ("generated-token", "feeds-back", "token-context")
    assert (
        edges["e-updated-parameters-feedback"]["from"],
        edges["e-updated-parameters-feedback"]["type"],
        edges["e-updated-parameters-feedback"]["to"],
    ) == ("updated-parameters", "feeds-back", "model-parameters")
    assert "contexte" not in relation["labels"]["fr"].lower()
    assert "context" not in relation["labels"]["en"].lower()
    assert "itération" in relation["labels"]["fr"].lower()
    assert "iteration" in relation["labels"]["en"].lower()
    assert "état" in relation["descriptions"]["fr"].lower()
    assert "state" in relation["descriptions"]["en"].lower()
