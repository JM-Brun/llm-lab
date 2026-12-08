#!/usr/bin/env python3
"""Compare the NumPy GPT with the pinned, published GPT-2 small checkpoint.

This is an opt-in local validation. It downloads nothing and is deliberately
excluded from ordinary CI because the checkpoint is large.
"""

from __future__ import annotations

import argparse
import json
from importlib.metadata import version
from pathlib import Path
from typing import Any

import numpy as np

from llm_lab.foundations.checkpoint_inspection import (
    GPT2_SMALL_FILENAME,
    GPT2_SMALL_REVISION,
    GPT2_SMALL_SHA256,
    sha256_file,
)
from llm_lab.foundations.gpt import GPT
from llm_lab.foundations.gpt2_weights import GPT2_SMALL_CONFIG, load_gpt2_state_dict


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model-dir",
        type=Path,
        required=True,
        help="Local directory containing the pinned config.json and model.safetensors",
    )
    parser.add_argument("--atol", type=float, default=1e-5)
    parser.add_argument("--rtol", type=float, default=0.0)
    args = parser.parse_args()

    if args.atol < 0 or args.rtol < 0:
        parser.error("--atol and --rtol must be non-negative")

    checkpoint_path = args.model_dir / GPT2_SMALL_FILENAME
    config_path = args.model_dir / "config.json"
    if not config_path.is_file():
        parser.error(f"missing local model configuration: {config_path}")
    if not checkpoint_path.is_file():
        parser.error(f"missing local checkpoint: {checkpoint_path}")

    actual_sha256 = sha256_file(checkpoint_path)
    if actual_sha256 != GPT2_SMALL_SHA256:
        raise ValueError(
            "checkpoint SHA-256 mismatch: "
            f"expected {GPT2_SMALL_SHA256}, got {actual_sha256}"
        )

    try:
        import torch
        from safetensors.numpy import load_file
        from transformers import AutoModelForCausalLM
    except ImportError as exc:
        raise SystemExit(
            "Install optional dependencies from "
            "docs/requirements-embedding-checkpoint.txt and "
            "docs/requirements-gpt2-reference.txt first."
        ) from exc

    # Load the exact same local file into both implementations. The NumPy
    # loader validates all parameter names and shapes before mutating the model.
    state_dict: dict[str, Any] = load_file(str(checkpoint_path))
    numpy_model = GPT(GPT2_SMALL_CONFIG)
    load_gpt2_state_dict(numpy_model, state_dict)

    torch.set_num_threads(1)
    reference = AutoModelForCausalLM.from_pretrained(
        str(args.model_dir),
        local_files_only=True,
        torch_dtype=torch.float32,
        attn_implementation="eager",
    ).eval()

    expected_config = {
        "vocab_size": 50257,
        "n_positions": 1024,
        "n_embd": 768,
        "n_layer": 12,
        "n_head": 12,
        "activation_function": "gelu_new",
        "layer_norm_epsilon": 1e-5,
    }
    config_mismatches = {
        name: {"expected": expected, "actual": getattr(reference.config, name, None)}
        for name, expected in expected_config.items()
        if getattr(reference.config, name, None) != expected
    }
    if config_mismatches:
        raise ValueError(
            "pinned GPT-2 config does not match the reference contract: "
            f"{config_mismatches}"
        )

    # Fixed, in-vocabulary token-ID sequences make the comparison deterministic
    # and independent of tokenizer installation. Tokenizer IDs are validated
    # separately by validate_gpt2_tokenizer_mapping.py.
    token_ids = np.asarray(
        [
            [15496, 11, 995, 318, 257, 1332],
            [464, 995, 318, 257, 1332, 13],
        ],
        dtype=np.int64,
    )
    with torch.no_grad():
        reference_logits = (
            reference(torch.from_numpy(token_ids)).logits.detach().cpu().numpy()
        )
    numpy_logits = numpy_model.forward(token_ids)

    if numpy_logits.shape != reference_logits.shape:
        raise ValueError(
            f"logit shape mismatch: NumPy {numpy_logits.shape}, "
            f"Transformers {reference_logits.shape}"
        )

    difference = np.abs(numpy_logits - reference_logits)
    denominator = np.maximum(np.abs(reference_logits), np.finfo(np.float64).tiny)
    max_absolute_error = float(np.max(difference))
    max_relative_error = float(np.max(difference / denominator))
    exact_within_tolerance = bool(
        np.allclose(
            numpy_logits,
            reference_logits,
            atol=args.atol,
            rtol=args.rtol,
        )
    )

    report = {
        "model_repository": "openai-community/gpt2",
        "model_revision": GPT2_SMALL_REVISION,
        "checkpoint_filename": GPT2_SMALL_FILENAME,
        "checkpoint_sha256": actual_sha256,
        "config_sha256": sha256_file(config_path),
        "numpy_version": np.__version__,
        "torch_version": torch.__version__,
        "transformers_version": version("transformers"),
        "safetensors_version": version("safetensors"),
        "reference_dtype": str(reference_logits.dtype),
        "attention_implementation": "eager",
        "numpy_model_dtype": str(numpy_logits.dtype),
        "token_ids": token_ids.tolist(),
        "logits_shape": list(numpy_logits.shape),
        "atol": args.atol,
        "rtol": args.rtol,
        "max_absolute_error": max_absolute_error,
        "max_relative_error": max_relative_error,
        "within_tolerance": exact_within_tolerance,
    }
    print(json.dumps(report, indent=2, sort_keys=True))  # noqa: T201

    if not exact_within_tolerance:
        raise SystemExit("GPT-2 checkpoint logits differ beyond the stated tolerance.")


if __name__ == "__main__":
    main()
