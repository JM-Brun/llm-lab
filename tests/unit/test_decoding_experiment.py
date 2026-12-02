"""Check the conclusions of the reproducible decoding experiment."""

import json
import subprocess
import sys
from pathlib import Path

import numpy as np


def _run_experiment() -> dict[str, object]:
    root = Path(__file__).resolve().parents[2]
    result = subprocess.run(
        [sys.executable, str(root / "experiments/decoding-distribution/run.py")],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def test_decoding_experiment_compares_distribution_and_selection() -> None:
    data = _run_experiment()
    greedy, baseline, cold, hot, top_k, top_p = data["results"]

    assert greedy["strategy"] == "greedy"
    assert greedy["selected_index"] == 0
    assert greedy["sample_counts"] is None
    assert baseline["strategy"] == "sample"
    assert cold["entropy_nats"] < baseline["entropy_nats"] < hot["entropy_nats"]

    assert 0 < top_k["retained_mass_before_renormalization"] < 1
    assert np.count_nonzero(top_k["probabilities"]) == 2
    assert 0 < top_p["retained_mass_before_renormalization"] < 1
    assert np.count_nonzero(top_p["probabilities"]) == 3
    assert np.count_nonzero(top_p["probabilities"]) != np.count_nonzero(top_k["probabilities"])

    for row in data["results"]:
        assert np.isclose(sum(row["probabilities"]), 1.0)
    for row in (baseline, cold, hot, top_k, top_p):
        assert sum(row["sample_counts"]) == row["sample_count"] == 10_000
        for probability, count in zip(
            row["probabilities"], row["sample_counts"], strict=True
        ):
            if probability == 0:
                assert count == 0
        np.testing.assert_allclose(
            row["sample_frequencies"],
            np.asarray(row["sample_counts"]) / row["sample_count"],
        )
        np.testing.assert_allclose(
            row["sample_frequencies"],
            row["probabilities"],
            atol=0.02,
        )


def test_decoding_experiment_reproduces_the_recorded_report() -> None:
    actual = _run_experiment()
    root = Path(__file__).resolve().parents[2]
    recorded = json.loads((root / "reports/decoding-distribution.json").read_text())
    assert actual["synthetic_logits"] == recorded["synthetic_logits"]
    assert len(actual["results"]) == len(recorded["results"])
    for observed, expected in zip(actual["results"], recorded["results"], strict=True):
        assert observed["strategy"] == expected["strategy"]
        assert observed["temperature"] == expected["temperature"]
        assert observed["top_k"] == expected["top_k"]
        assert observed["top_p"] == expected["top_p"]
        assert observed["selected_index"] == expected["selected_index"]
        assert observed["sample_count"] == expected["sample_count"]
        assert observed["seed"] == expected["seed"]
        np.testing.assert_allclose(observed["probabilities"], expected["probabilities"], rtol=1e-12)
        np.testing.assert_allclose(observed["entropy_nats"], expected["entropy_nats"], rtol=1e-12)
        np.testing.assert_allclose(
            observed["retained_mass_before_renormalization"],
            expected["retained_mass_before_renormalization"],
            rtol=1e-12,
        )
        assert observed["sample_counts"] == expected["sample_counts"]
