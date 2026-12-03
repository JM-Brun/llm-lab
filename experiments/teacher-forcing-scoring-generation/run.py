"""Compare prefill, observed-target scoring, free generation, and one training step.

A deterministic synthetic bigram model keeps the shared conditional distribution
transparent and permits an analytic gradient. This is not a Transformer or GPT
benchmark; it isolates the operational distinction between the three branches.
"""

from __future__ import annotations

import json
import platform
from pathlib import Path

import numpy as np
from numpy.typing import NDArray

from llm_lab.foundations.attention import softmax_with_temperature
from llm_lab.foundations.losses import cross_entropy_from_logits, cross_entropy_gradient

FloatArray = NDArray[np.float64]
IntArray = NDArray[np.int64]
TOKEN_NAMES = ("<BOS>", "A", "B", "C")
BOS_ID = 0
VOCAB_SIZE = len(TOKEN_NAMES) - 1


def forward(weights: FloatArray, context_ids: IntArray) -> FloatArray:
    """Return next-token logits for each one-token context in a batch."""
    if weights.shape != (VOCAB_SIZE + 1, VOCAB_SIZE):
        raise ValueError("weights must have shape (vocabulary + BOS, vocabulary)")
    if not np.all(np.isfinite(weights)):
        raise ValueError("weights must contain only finite values")
    if context_ids.ndim != 1 or context_ids.size == 0:
        raise ValueError("context_ids must be a non-empty one-dimensional array")
    if not np.issubdtype(context_ids.dtype, np.integer):
        raise ValueError("context_ids must contain integers")
    if np.any(context_ids < 0) or np.any(context_ids > VOCAB_SIZE):
        raise ValueError("context id is outside the vocabulary plus BOS range")
    return np.asarray(weights[context_ids], dtype=np.float64)


def generate_greedy(weights: FloatArray, prompt_ids: IntArray, steps: int) -> IntArray:
    """Generate by selecting and feeding back the argmax token at each step."""
    if prompt_ids.ndim != 1 or prompt_ids.size == 0:
        raise ValueError("prompt_ids must be a non-empty one-dimensional array")
    if not np.issubdtype(prompt_ids.dtype, np.integer):
        raise ValueError("prompt_ids must contain integers")
    if np.any(prompt_ids < 0) or np.any(prompt_ids > VOCAB_SIZE):
        raise ValueError("prompt token id is outside the vocabulary plus BOS range")
    if isinstance(steps, bool) or not isinstance(steps, (int, np.integer)) or steps < 0:
        raise ValueError("steps must be a non-negative integer")

    context = prompt_ids.astype(np.int64, copy=True)
    generated: list[int] = []
    for _ in range(steps):
        logits = forward(weights, context[-1:])[0]
        token_id = int(np.argmax(logits)) + 1
        generated.append(token_id)
        context = np.append(context, np.int64(token_id))
    return np.asarray(generated, dtype=np.int64)


def run_experiment() -> dict[str, object]:
    """Run inference, observed-target scoring, and one explicit training step."""
    # Rows: BOS, A, B, C. Columns: next-token logits for A, B, C.
    weights = np.array(
        [
            [1.2, 0.2, -0.4],
            [-0.2, 1.0, 0.1],
            [0.1, -0.3, 1.1],
            [0.1, 1.2, -0.3],
        ],
        dtype=np.float64,
    )
    initial_weights = weights.copy()
    prompt = np.array([BOS_ID, 1], dtype=np.int64)
    targets = np.array([2, 3, 1], dtype=np.int64)  # observed continuation B, C, A

    # Inference prefill: process the supplied prompt positions together.
    prompt_logits = forward(weights, prompt)
    prefill_probabilities = softmax_with_temperature(prompt_logits, axis=-1)

    # Score observed targets with their observed preceding tokens.
    # These three positions are evaluated together, with fixed parameters.
    scoring_contexts = np.array([prompt[-1], targets[0], targets[1]], dtype=np.int64)
    target_classes = targets - 1  # token IDs reserve 0 for BOS
    scoring_logits = forward(weights, scoring_contexts)
    scoring_probabilities = softmax_with_temperature(scoring_logits, axis=-1)
    target_probabilities = scoring_probabilities[np.arange(targets.size), target_classes]
    target_log_probabilities = np.log(target_probabilities)
    sequence_log_likelihood = float(target_log_probabilities.sum())
    sequence_nll = -sequence_log_likelihood
    mean_nll = sequence_nll / targets.size

    # Free generation feeds model-selected tokens back into its context.
    generated = generate_greedy(weights, prompt, int(targets.size))

    # Training: calculate mean NLL, its analytic gradient, then an explicit SGD step.
    training_loss_before = cross_entropy_from_logits(scoring_logits, target_classes)
    logits_gradient = cross_entropy_gradient(scoring_logits, target_classes)
    parameter_gradient = np.zeros_like(weights)
    for row, context_id in enumerate(scoring_contexts):
        parameter_gradient[context_id] += logits_gradient[row]
    learning_rate = 0.5
    gradient_norm = float(np.linalg.norm(parameter_gradient))
    updated_weights = weights - learning_rate * parameter_gradient
    training_loss_after = cross_entropy_from_logits(
        forward(updated_weights, scoring_contexts), target_classes
    )
    parameter_delta = float(np.linalg.norm(updated_weights - weights))

    unchanged = np.array_equal(weights, initial_weights)
    if not unchanged:
        raise RuntimeError("scoring or generation unexpectedly mutated model parameters")
    if not training_loss_after < training_loss_before:
        raise RuntimeError("the explicit SGD step did not reduce this training objective")

    return {
        "experiment_id": "EXP-04",
        "model": "synthetic first-order (bigram) next-token model; one context token",
        "initial_logits_by_context": initial_weights.tolist(),
        "python": platform.python_version(),
        "numpy": np.__version__,
        "platform": platform.platform(),
        "randomness": "none; all operations are deterministic",
        "measurement": {
            "prompt_ids": prompt.tolist(),
            "continuation_targets": targets.tolist(),
            "prefill_logits": prompt_logits.tolist(),
            "prefill_last_position_probabilities": prefill_probabilities[-1].tolist(),
            "teacher_forced_context_ids": scoring_contexts.tolist(),
            "teacher_forced_targets": targets.tolist(),
            "teacher_forced_probabilities": scoring_probabilities.tolist(),
            "target_probabilities": target_probabilities.tolist(),
            "target_log_probabilities_nats": target_log_probabilities.tolist(),
            "sequence_log_likelihood_nats": sequence_log_likelihood,
            "sequence_nll_nats": sequence_nll,
            "mean_nll_nats": mean_nll,
            "generated_ids": generated.tolist(),
            "generated_names": [TOKEN_NAMES[token_id] for token_id in generated],
            "training_loss_before_nats": training_loss_before,
            "training_loss_after_nats": training_loss_after,
            "gradient_l2_norm": gradient_norm,
            "parameter_gradient": parameter_gradient.tolist(),
            "learning_rate": learning_rate,
            "parameter_delta_l2": parameter_delta,
            "updated_parameters": updated_weights.tolist(),
            "parameters_unchanged_after_scoring_and_generation": unchanged,
        },
        "limitations": [
            "This is a synthetic bigram model, not a Transformer or GPT checkpoint.",
            "The context is one token; no attention, positional encoding, or KV cache is modeled.",
            "Greedy generation is deterministic; sampling quality and decoding diversity "
            "are not evaluated.",
            "The analytic gradient and SGD update apply to the toy context-to-logits matrix only.",
            "One fixed sequence and one update do not establish convergence or generalization.",
        ],
    }


def main() -> None:
    report = run_experiment()
    report_path = "reports/teacher-forcing-scoring-generation.json"
    output = Path(__file__).resolve().parents[2] / report_path
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))  # noqa: T201 - reproducible CLI output


if __name__ == "__main__":
    main()
