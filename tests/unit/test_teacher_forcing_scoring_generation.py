"""Regression tests for the EXP-04 branch comparison."""

import json
import runpy
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "experiments/teacher-forcing-scoring-generation/run.py"
REPORT = ROOT / "reports/teacher-forcing-scoring-generation.json"


def _run_module() -> dict[str, object]:
    return runpy.run_path(str(SCRIPT))


def test_exp04_distinguishes_prefill_scoring_generation_and_training() -> None:
    report = _run_module()["run_experiment"]()
    measurement = report["measurement"]

    assert measurement["prompt_ids"] == [0, 1]
    assert measurement["teacher_forced_context_ids"] == [1, 2, 3]
    assert measurement["teacher_forced_targets"] == [2, 3, 1]
    assert measurement["generated_ids"] == [2, 3, 2]
    assert measurement["generated_ids"] != measurement["continuation_targets"]

    assert measurement["sequence_log_likelihood_nats"] == pytest.approx(-2.5563147592531505)
    assert measurement["sequence_nll_nats"] == pytest.approx(2.5563147592531505)
    assert measurement["mean_nll_nats"] == pytest.approx(0.8521049197510502)
    assert measurement["training_loss_before_nats"] == pytest.approx(
        measurement["mean_nll_nats"]
    )
    assert measurement["training_loss_after_nats"] < measurement["training_loss_before_nats"]
    assert measurement["gradient_l2_norm"] > 0
    assert measurement["parameter_delta_l2"] > 0
    assert measurement["parameters_unchanged_after_scoring_and_generation"] is True

    gradient = np.asarray(measurement["parameter_gradient"])
    updated = np.asarray(measurement["updated_parameters"])
    assert gradient.shape == (4, 3)
    assert updated.shape == (4, 3)
    np.testing.assert_allclose(
        updated,
        np.asarray(report["initial_logits_by_context"]) - 0.5 * gradient,
        rtol=1e-14,
        atol=1e-14,
    )


def test_prefill_last_distribution_matches_first_teacher_forced_target() -> None:
    measurement = _run_module()["run_experiment"]()["measurement"]
    np.testing.assert_allclose(
        measurement["prefill_last_position_probabilities"],
        measurement["teacher_forced_probabilities"][0],
        rtol=1e-14,
        atol=1e-14,
    )


def test_exp04_cli_reproduces_machine_readable_report() -> None:
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    actual = json.loads(result.stdout)
    recorded = json.loads(REPORT.read_text(encoding="utf-8"))

    assert actual["experiment_id"] == recorded["experiment_id"] == "EXP-04"
    assert actual["model"] == recorded["model"]
    assert actual["limitations"] == recorded["limitations"]
    actual_measurement = actual["measurement"]
    recorded_measurement = recorded["measurement"]
    exact_fields = (
        "prompt_ids",
        "continuation_targets",
        "teacher_forced_context_ids",
        "teacher_forced_targets",
        "generated_ids",
        "generated_names",
        "parameters_unchanged_after_scoring_and_generation",
    )
    for field in exact_fields:
        assert actual_measurement[field] == recorded_measurement[field]

    numeric_fields = (
        "prefill_logits",
        "prefill_last_position_probabilities",
        "teacher_forced_probabilities",
        "target_probabilities",
        "target_log_probabilities_nats",
        "sequence_log_likelihood_nats",
        "sequence_nll_nats",
        "mean_nll_nats",
        "training_loss_before_nats",
        "training_loss_after_nats",
        "gradient_l2_norm",
        "parameter_gradient",
        "learning_rate",
        "parameter_delta_l2",
        "updated_parameters",
    )
    for field in numeric_fields:
        np.testing.assert_allclose(
            actual_measurement[field],
            recorded_measurement[field],
            rtol=1e-12,
            atol=1e-14,
        )


def test_forward_rejects_context_ids_outside_bos_and_vocabulary() -> None:
    module = _run_module()
    weights = np.zeros((4, 3), dtype=np.float64)
    with pytest.raises(ValueError, match="outside the vocabulary"):
        module["forward"](weights, np.array([4], dtype=np.int64))


def test_generation_rejects_non_integer_step_count() -> None:
    module = _run_module()
    weights = np.zeros((4, 3), dtype=np.float64)
    with pytest.raises(ValueError, match="non-negative integer"):
        module["generate_greedy"](weights, np.array([0], dtype=np.int64), 1.5)


def test_parameter_gradient_matches_finite_differences() -> None:
    module = _run_module()
    weights = np.array(
        [
            [1.2, 0.2, -0.4],
            [-0.2, 1.0, 0.1],
            [0.1, -0.3, 1.1],
            [0.1, 1.2, -0.3],
        ],
        dtype=np.float64,
    )
    contexts = np.array([1, 2, 3], dtype=np.int64)
    targets = np.array([1, 2, 0], dtype=np.int64)
    logits = module["forward"](weights, contexts)
    from llm_lab.foundations.losses import cross_entropy_from_logits, cross_entropy_gradient

    logit_gradient = cross_entropy_gradient(logits, targets)
    analytical = np.zeros_like(weights)
    for row, context_id in enumerate(contexts):
        analytical[context_id] += logit_gradient[row]

    epsilon = 1e-6
    numerical = np.zeros_like(weights)
    for row in range(weights.shape[0]):
        for column in range(weights.shape[1]):
            plus = weights.copy()
            minus = weights.copy()
            plus[row, column] += epsilon
            minus[row, column] -= epsilon
            plus_loss = cross_entropy_from_logits(module["forward"](plus, contexts), targets)
            minus_loss = cross_entropy_from_logits(module["forward"](minus, contexts), targets)
            numerical[row, column] = (plus_loss - minus_loss) / (2 * epsilon)

    np.testing.assert_allclose(analytical, numerical, rtol=1e-5, atol=1e-7)
