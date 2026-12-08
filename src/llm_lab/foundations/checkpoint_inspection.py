"""Verified, selective loading of tensors from local Safetensors checkpoints.

This module deliberately does not download model files. Callers obtain a
checkpoint from a pinned source, then verify its SHA-256 before any tensor is
read. Only the requested tensor is materialized; the rest of a large model
checkpoint is not converted into NumPy arrays.
"""

from __future__ import annotations

import hashlib
from collections.abc import Callable
from dataclasses import dataclass
from importlib import import_module
from pathlib import Path
from typing import Any, cast

import numpy as np
from numpy.typing import NDArray

FloatMatrix = NDArray[np.float32]

GPT2_SMALL_REPOSITORY = "openai-community/gpt2"
GPT2_SMALL_REVISION = "282e17ddc99feebb3443a5904dd65ac6d0b86055"
GPT2_SMALL_FILENAME = "model.safetensors"
GPT2_SMALL_SHA256 = "248dfc3911869ec493c76e65bf2fcf7f615828b0254c12b473182f0f81d3a707"
GPT2_SMALL_EMBEDDING_TENSOR = "transformer.wte.weight"
GPT2_SMALL_EMBEDDING_SHAPE = (50257, 768)


@dataclass(frozen=True)
class TensorSpec:
    """Immutable provenance and validation contract for one checkpoint tensor."""

    repository: str
    revision: str
    filename: str
    sha256: str
    tensor_name: str
    shape: tuple[int, ...]
    dtype: str


GPT2_SMALL_EMBEDDING_SPEC = TensorSpec(
    repository=GPT2_SMALL_REPOSITORY,
    revision=GPT2_SMALL_REVISION,
    filename=GPT2_SMALL_FILENAME,
    sha256=GPT2_SMALL_SHA256,
    tensor_name=GPT2_SMALL_EMBEDDING_TENSOR,
    shape=GPT2_SMALL_EMBEDDING_SHAPE,
    dtype="float32",
)


def sha256_file(path: str | Path, *, chunk_size: int = 8 * 1024 * 1024) -> str:
    """Return a file's SHA-256 digest without reading it all into memory."""
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f"checkpoint file does not exist: {file_path}")
    if isinstance(chunk_size, bool) or not isinstance(chunk_size, int) or chunk_size < 1:
        raise ValueError("chunk_size must be a positive integer")

    digest = hashlib.sha256()
    with file_path.open("rb") as stream:
        while chunk := stream.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def load_safetensors_tensor(
    path: str | Path,
    spec: TensorSpec,
    *,
    hash_function: Callable[[str | Path], str] = sha256_file,
) -> NDArray[Any]:
    """Verify a local checkpoint, then materialize exactly one named tensor.

    The file hash is checked before Safetensors opens the file. The returned
    array is an independent NumPy copy, so it remains valid after the file
    handle closes. Shape, dtype and finite values are checked against the spec.

    Safetensors is an optional dependency. Install the pinned version used by
    the checkpoint-inspection example with
    pip install -r docs/requirements-embedding-checkpoint.txt.
    """
    actual_hash = hash_function(path)
    if actual_hash.lower() != spec.sha256.lower():
        raise ValueError(
            f"checkpoint SHA-256 mismatch: expected {spec.sha256}, got {actual_hash}"
        )

    try:
        safetensors: Any = import_module("safetensors")
    except ModuleNotFoundError as exc:
        if exc.name != "safetensors":
            raise
        raise ImportError(
            "Selective checkpoint loading requires safetensors. Install it with: "
            "pip install -r docs/requirements-embedding-checkpoint.txt"
        ) from exc

    safe_open = cast(Any, getattr(safetensors, "safe_open"))
    with safe_open(str(path), framework="np") as checkpoint:
        keys = set(checkpoint.keys())
        if spec.tensor_name not in keys:
            raise ValueError(
                f"checkpoint is missing tensor {spec.tensor_name!r}; "
                f"available keys: {sorted(keys)}"
            )
        tensor = np.asarray(checkpoint.get_tensor(spec.tensor_name))

    if tensor.shape != spec.shape:
        raise ValueError(
            f"tensor {spec.tensor_name!r} has shape {tensor.shape}, expected {spec.shape}"
        )
    expected_dtype = np.dtype(spec.dtype)
    if tensor.dtype != expected_dtype:
        raise ValueError(
            f"tensor {spec.tensor_name!r} has dtype {tensor.dtype}, expected {expected_dtype}"
        )
    if not np.isfinite(tensor).all():
        raise ValueError(f"tensor {spec.tensor_name!r} contains non-finite values")

    return np.array(tensor, dtype=expected_dtype, copy=True)


def load_gpt2_small_embedding_table(path: str | Path) -> FloatMatrix:
    """Load GPT-2 small's verified input embedding table from a local file.

    Expected source: openai-community/gpt2 at the immutable revision recorded
    in GPT2_SMALL_EMBEDDING_SPEC. The caller downloads the file; this function
    verifies its full-file SHA-256 before extracting transformer.wte.weight.
    """
    return cast(FloatMatrix, load_safetensors_tensor(path, GPT2_SMALL_EMBEDDING_SPEC))
