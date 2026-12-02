"""Compare decoding policies for one fixed synthetic logit vector."""

import json
import platform
import random
from bisect import bisect_right
from collections.abc import Sequence
from dataclasses import asdict, dataclass

import numpy as np
from numpy.typing import NDArray

from llm_lab.foundations.attention import softmax_with_temperature
from llm_lab.foundations.decoding_filters import top_k_filter, top_p_filter

FloatArray = NDArray[np.float64]


@dataclass(frozen=True, slots=True)
class DecodingMeasurement:
    """Results for one explicit decoding configuration."""

    strategy: str
    temperature: float
    top_k: int | None
    top_p: float | None
    probabilities: list[float]
    entropy_nats: float
    retained_mass_before_renormalization: float
    selected_index: int | None
    sample_count: int | None
    seed: int | None
    sample_counts: list[int] | None
    sample_frequencies: list[float] | None


@dataclass(frozen=True, slots=True)
class DecodingScenario:
    """A single, explicit decoding configuration."""

    temperature: float
    top_k: int | None = None
    top_p: float | None = None
    strategy: str = "sample"
    sample_count: int = 10_000
    seed: int = 42

    def evaluate(self, logits: FloatArray) -> DecodingMeasurement:
        """Compute a policy distribution and, where requested, sample from it."""
        if self.top_k is not None and self.top_p is not None:
            raise ValueError("top_k and top_p are mutually exclusive")
        if self.strategy not in {"greedy", "sample"}:
            raise ValueError("strategy must be 'greedy' or 'sample'")

        base = softmax_with_temperature(logits, self.temperature)
        if self.top_k is not None:
            probabilities = top_k_filter(base, self.top_k)
        elif self.top_p is not None:
            probabilities = top_p_filter(base, self.top_p)
        else:
            probabilities = base

        retained_mass = float(base[probabilities > 0].sum())
        positive = probabilities[probabilities > 0]
        entropy = float(-(positive * np.log(positive)).sum())

        if self.strategy == "greedy":
            selected_index = int(np.argmax(probabilities))
            sample_count = None
            seed = None
            sample_counts = None
            sample_frequencies = None
        else:
            if (
                isinstance(self.sample_count, bool)
                or not isinstance(self.sample_count, int)
                or self.sample_count <= 0
            ):
                raise ValueError("sample_count must be a positive integer")
            if isinstance(self.seed, bool) or not isinstance(self.seed, int) or self.seed < 0:
                raise ValueError("seed must be a non-negative integer")
            rng = random.Random(self.seed)
            cumulative = np.cumsum(probabilities).tolist()
            cumulative[-1] = 1.0
            counts = [0] * probabilities.shape[0]
            for _ in range(self.sample_count):
                index = bisect_right(cumulative, rng.random())
                counts[index] += 1
            selected_index = None
            sample_count = self.sample_count
            seed = self.seed
            sample_counts = counts
            sample_frequencies = [count / self.sample_count for count in counts]

        return DecodingMeasurement(
            strategy=self.strategy,
            temperature=self.temperature,
            top_k=self.top_k,
            top_p=self.top_p,
            probabilities=probabilities.tolist(),
            entropy_nats=entropy,
            retained_mass_before_renormalization=retained_mass,
            selected_index=selected_index,
            sample_count=sample_count,
            seed=seed,
            sample_counts=sample_counts,
            sample_frequencies=sample_frequencies,
        )


@dataclass(frozen=True, slots=True)
class ExperimentReport:
    """Measurements and the environment needed to interpret a run."""

    synthetic_logits: list[float]
    python: str
    numpy: str
    platform: str
    randomness: str
    results: list[DecodingMeasurement]

    def to_json(self) -> str:
        """Serialize with the same JSON format as the published report."""
        return json.dumps(asdict(self), indent=2)


def run_experiment(logits: FloatArray, scenarios: Sequence[DecodingScenario]) -> ExperimentReport:
    """Evaluate scenarios in order and capture the execution environment."""
    return ExperimentReport(
        synthetic_logits=logits.tolist(),
        python=platform.python_version(),
        numpy=np.__version__,
        platform=platform.platform(),
        randomness=(
            "seeded categorical sampling with random.Random "
            "(seed=42, 10000 draws per sampled scenario); greedy is deterministic"
        ),
        results=[scenario.evaluate(logits) for scenario in scenarios],
    )


def main() -> None:
    logits = np.array([2.0, 1.0, 0.0, -1.0])
    scenarios = (
        DecodingScenario(temperature=1.0, strategy="greedy"),
        DecodingScenario(temperature=1.0),
        DecodingScenario(temperature=0.5),
        DecodingScenario(temperature=2.0),
        DecodingScenario(temperature=1.0, top_k=2),
        DecodingScenario(temperature=1.0, top_p=0.9),
    )
    print(run_experiment(logits, scenarios).to_json())  # noqa: T201 - CLI output


if __name__ == "__main__":
    main()
