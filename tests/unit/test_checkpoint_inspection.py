"""Tests for hash-verified, selective Safetensors tensor loading."""

from __future__ import annotations

import hashlib
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import numpy as np
import pytest

import llm_lab.foundations.checkpoint_inspection as checkpoint_module
from llm_lab.foundations.checkpoint_inspection import (
    TensorSpec,
    load_gpt2_small_embedding_table,
    load_safetensors_tensor,
    sha256_file,
)

SMALL_SPEC = TensorSpec(
    repository="example/model",
    revision="0123456789abcdef",
    filename="weights.safetensors",
    sha256="a" * 64,
    tensor_name="model.embed_tokens.weight",
    shape=(3, 2),
    dtype="float32",
)


class FakeCheckpoint:
    def __init__(self, tensors: dict[str, np.ndarray]) -> None:
        self.tensors = tensors

    def __enter__(self) -> FakeCheckpoint:
        return self

    def __exit__(self, *_: object) -> None:
        return None

    def keys(self) -> list[str]:
        return list(self.tensors)

    def get_tensor(self, name: str) -> np.ndarray:
        return self.tensors[name]


def _install_fake_safetensors(
    monkeypatch: pytest.MonkeyPatch,
    tensors: dict[str, np.ndarray],
) -> list[tuple[str, str]]:
    opened: list[tuple[str, str]] = []

    def safe_open(path: str, *, framework: str) -> FakeCheckpoint:
        opened.append((path, framework))
        return FakeCheckpoint(tensors)

    monkeypatch.setattr(
        checkpoint_module,
        "import_module",
        lambda name: SimpleNamespace(safe_open=safe_open) if name == "safetensors" else None,
    )
    return opened


def test_sha256_file_reads_local_file(tmp_path: Path) -> None:
    file_path = tmp_path / "weights.safetensors"
    file_path.write_bytes(b"checkpoint bytes")

    assert sha256_file(file_path) == hashlib.sha256(b"checkpoint bytes").hexdigest()


def test_sha256_file_rejects_missing_file_and_invalid_chunk_size(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        sha256_file(tmp_path / "missing.safetensors")
    file_path = tmp_path / "weights.safetensors"
    file_path.write_bytes(b"x")
    with pytest.raises(ValueError, match="chunk_size"):
        sha256_file(file_path, chunk_size=0)


def test_loads_only_requested_tensor_after_hash_verification(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    file_path = tmp_path / "weights.safetensors"
    file_path.write_bytes(b"valid checkpoint bytes")
    source = np.arange(6, dtype=np.float32).reshape(3, 2)
    opened = _install_fake_safetensors(
        monkeypatch,
        {"model.embed_tokens.weight": source, "other.weight": np.ones((2, 2), dtype=np.float32)},
    )

    result = load_safetensors_tensor(
        file_path,
        SMALL_SPEC,
        hash_function=lambda _: SMALL_SPEC.sha256,
    )

    np.testing.assert_array_equal(result, source)
    assert result.dtype == np.float32
    assert not np.shares_memory(result, source)
    assert opened == [(str(file_path), "np")]


def test_hash_mismatch_fails_before_opening_safetensors(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    file_path = tmp_path / "weights.safetensors"
    file_path.write_bytes(b"untrusted bytes")
    opened = _install_fake_safetensors(monkeypatch, {})

    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        load_safetensors_tensor(file_path, SMALL_SPEC, hash_function=lambda _: "b" * 64)

    assert opened == []


def test_missing_optional_dependency_has_install_instruction(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    file_path = tmp_path / "weights.safetensors"
    file_path.write_bytes(b"valid")

    def missing(_: str) -> Any:
        raise ModuleNotFoundError("No module named 'safetensors'", name="safetensors")

    monkeypatch.setattr(checkpoint_module, "import_module", missing)
    with pytest.raises(ImportError, match="requirements-embedding-checkpoint"):
        load_safetensors_tensor(
            file_path,
            SMALL_SPEC,
            hash_function=lambda _: SMALL_SPEC.sha256,
        )


@pytest.mark.parametrize(
    ("tensors", "message"),
    [
        ({}, "missing tensor"),
        ({"model.embed_tokens.weight": np.zeros((2, 2), dtype=np.float32)}, "shape"),
        ({"model.embed_tokens.weight": np.zeros((3, 2), dtype=np.float64)}, "dtype"),
        (
            {
                "model.embed_tokens.weight": np.array(
                    [[np.nan, 0], [0, 0], [0, 0]], dtype=np.float32
                )
            },
            "non-finite",
        ),
    ],
)
def test_rejects_invalid_checkpoint_tensor(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    tensors: dict[str, np.ndarray],
    message: str,
) -> None:
    file_path = tmp_path / "weights.safetensors"
    file_path.write_bytes(b"valid")
    _install_fake_safetensors(monkeypatch, tensors)

    with pytest.raises(ValueError, match=message):
        load_safetensors_tensor(
            file_path,
            SMALL_SPEC,
            hash_function=lambda _: SMALL_SPEC.sha256,
        )


def test_gpt2_small_wrapper_uses_canonical_spec(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    file_path = tmp_path / "gpt2.safetensors"
    file_path.write_bytes(b"valid")
    source = np.zeros((50257, 768), dtype=np.float32)
    calls: list[tuple[str | Path, TensorSpec]] = []

    def fake_loader(path: str | Path, spec: TensorSpec) -> np.ndarray:
        calls.append((path, spec))
        return source

    monkeypatch.setattr(checkpoint_module, "load_safetensors_tensor", fake_loader)

    result = load_gpt2_small_embedding_table(file_path)

    assert result is source
    assert calls == [(file_path, checkpoint_module.GPT2_SMALL_EMBEDDING_SPEC)]
