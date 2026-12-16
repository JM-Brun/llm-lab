"""Regression tests for the EXP-06 knowledge-update state trace."""

import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "experiments/knowledge-update-surfaces/run.py"


def _module():
    return runpy.run_path(str(SCRIPT))


def test_icl_is_request_scoped() -> None:
    result = _module()["run_experiment"]()
    scenario = next(x for x in result["scenarios"] if x["method"] == "in_context_learning")
    assert scenario["before_reset"]["active_context_facts"]["ORBIT-retention"]["value"] == "23 days"
    assert scenario["after_reset"]["active_context_facts"] == {}
    assert scenario["after_reset"]["base_parameter_facts"]["ORBIT-retention"]["value"] == "17 days"
    assert scenario["after_reset"]["events"][-1]["operation"] == "request_context_reset"


def test_rag_updates_external_store_without_changing_parameters() -> None:
    result = _module()["run_experiment"]()
    scenario = next(
        x for x in result["scenarios"] if x["method"] == "retrieval_augmented_generation"
    )
    assert (
        scenario["after_source_update"]["external_records"]["ORBIT-retention"]["value"]
        == "23 days"
    )
    assert (
        scenario["after_source_update"]["base_parameter_facts"]["ORBIT-retention"]["value"]
        == "17 days"
    )
    assert scenario["after_source_withdrawal"]["external_records"] == {}


def test_adapter_can_be_detached_without_changing_base_checkpoint() -> None:
    result = _module()["run_experiment"]()
    scenario = next(
        x for x in result["scenarios"] if x["method"] == "sft_with_parameter_efficient_adapter"
    )
    assert scenario["with_adapter"]["adapter_facts"]["ORBIT-retention"]["value"] == "23 days"
    assert scenario["after_adapter_detachment"]["adapter_facts"] == {}
    assert (
        scenario["after_adapter_detachment"]["base_parameter_facts"]["ORBIT-retention"]["value"]
        == "17 days"
    )


def test_parameter_edit_can_be_rolled_back_by_checkpoint_restore() -> None:
    result = _module()["run_experiment"]()
    scenario = next(x for x in result["scenarios"] if x["method"] == "targeted_model_edit")
    assert scenario["after_edit"]["base_parameter_facts"]["ORBIT-retention"]["value"] == "23 days"
    assert (
        scenario["after_checkpoint_restore"]["base_parameter_facts"]["ORBIT-retention"]["value"]
        == "17 days"
    )


def test_corpus_updates_do_not_claim_specific_fact_acquisition() -> None:
    result = _module()["run_experiment"]()
    for method in ("continued_pretraining", "continual_learning"):
        scenario = next(x for x in result["scenarios"] if x["method"] == method)
        assert scenario["fact_level_claim"]


def test_experiment_declares_its_scientific_boundary() -> None:
    result = _module()["run_experiment"]()
    assert result["experiment_id"] == "EXP-06"
    assert "not an LLM" in result["system_under_test"]
    assert len(result["scenarios"]) == 6
    assert any(
        "Generalization" in item or "generalization" in item for item in result["not_simulated"]
    )


def test_machine_readable_report_is_deterministic_json() -> None:
    report = _module()["run_experiment"]()
    encoded = json.dumps(report, indent=2, sort_keys=True)
    assert json.loads(encoded) == report
    assert json.dumps(report, sort_keys=True) == json.dumps(
        _module()["run_experiment"](), sort_keys=True
    )
