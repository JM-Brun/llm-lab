"""Regression tests for the EXP-05 information-flow trace."""

import json
import runpy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "experiments/rag-information-flow/run.py"
REPORT = ROOT / "reports/rag-information-flow.json"


def _module():
    return runpy.run_path(str(SCRIPT))


def test_full_path_requires_retrieval_transmission_and_context_use() -> None:
    result = _module()["run_scenario"](
        "full", store_document=True, index_documents=True
    )

    assert result["stored"] is True
    assert result["indexed"] is True
    assert result["retrieved_document_ids"] == ["orbit-policy"]
    assert "17 days" in result["transmitted_context"]
    assert result["answer"] == "17 days"
    assert result["answer_source"] == "retrieved_context"
    assert [event["stage"] for event in result["trace"]] == [
        "available",
        "stored",
        "indexed",
        "retrieved",
        "transmitted",
        "exploited",
    ]


@pytest.mark.parametrize(
    ("kwargs", "stored", "indexed", "retrieved", "context_present", "answer"),
    [
        (
            {"store_document": False, "index_documents": False},
            False,
            False,
            [],
            False,
            "unknown",
        ),
        (
            {"store_document": True, "index_documents": False},
            True,
            False,
            [],
            False,
            "unknown",
        ),
        (
            {
                "store_document": True,
                "index_documents": True,
                "query": "Which color?",
            },
            True,
            True,
            [],
            False,
            "unknown",
        ),
        (
            {"store_document": True, "index_documents": True, "transmit": False},
            True,
            True,
            ["orbit-policy"],
            False,
            "unknown",
        ),
        (
            {"store_document": True, "index_documents": True, "use_context": False},
            True,
            True,
            ["orbit-policy"],
            True,
            "unknown",
        ),
    ],
)
def test_each_information_boundary_is_observable(
    kwargs, stored, indexed, retrieved, context_present, answer
) -> None:
    result = _module()["run_scenario"]("control", **kwargs)

    assert result["stored"] is stored
    assert result["indexed"] is indexed
    assert result["retrieved_document_ids"] == retrieved
    assert bool(result["transmitted_context"]) is context_present
    assert result["answer"] == answer


def test_retriever_is_deterministic_and_validates_top_k() -> None:
    module = _module()
    document = module["DOCUMENT"]
    index = module["build_index"]([document])

    assert module["retrieve"](module["QUERY"], index, [document]) == [document]
    with pytest.raises(ValueError, match="positive integer"):
        module["retrieve"](module["QUERY"], index, [document], top_k=0)


def test_experiment_report_states_its_scientific_boundary() -> None:
    report = _module()["run_experiment"]()

    assert report["experiment_id"] == "EXP-05"
    assert "not an LLM" in report["system_under_test"]
    assert len(report["scenarios"]) == 6
    assert report["scenarios"][-1]["answer"] == "17 days"
    assert any("not a language model" in item for item in report["limitations"])


def test_machine_readable_report_matches_experiment_execution() -> None:
    report = _module()["run_experiment"]()
    recorded = json.loads(REPORT.read_text(encoding="utf-8"))

    assert recorded == report
