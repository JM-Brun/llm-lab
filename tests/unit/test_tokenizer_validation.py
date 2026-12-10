"""Tests for exact GPT-2 tokenizer mapping validation."""

import hashlib
import json
from importlib.metadata import PackageNotFoundError
from pathlib import Path
from typing import ClassVar

import pytest

from llm_lab.foundations.tokenizer_validation import (
    compare_gpt2_tokenizer_mapping,
    gpt2_byte_decoder,
)


class FakeGPT2Encoding:
    eot_token = 2
    n_vocab = 3
    special_tokens_set: ClassVar[set[str]] = {"<|endoftext|>"}

    @staticmethod
    def decode_single_token_bytes(token: int) -> bytes:
        return (b"a", b" ", b"")[token]


def _visible_token(value: bytes) -> str:
    reverse = {byte: character for character, byte in gpt2_byte_decoder().items()}
    return "".join(reverse[byte] for byte in value)


def _write_tokenizer(path: Path, *, wrong_id: bool = False) -> None:
    vocab = {
        _visible_token(b"a"): 1 if wrong_id else 0,
        _visible_token(b" "): 1,
    }
    document = {
        "model": {"type": "BPE", "vocab": vocab},
        "added_tokens": [{"id": 2, "content": "<|endoftext|>", "special": True}],
    }
    path.write_text(json.dumps(document), encoding="utf-8")


def test_gpt2_byte_decoder_is_a_bijection_over_all_bytes() -> None:
    decoder = gpt2_byte_decoder()

    assert len(decoder) == 256
    assert len(set(decoder.values())) == 256
    assert set(decoder.values()) == set(range(256))


def test_exact_tokenizer_mapping_is_accepted(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    path = tmp_path / "tokenizer.json"
    _write_tokenizer(path)
    monkeypatch.setattr(
        "llm_lab.foundations.tokenizer_validation.version",
        lambda _: "test-version",
    )

    report = compare_gpt2_tokenizer_mapping(path, encoding=FakeGPT2Encoding())

    assert report.as_dict() == {
        "expected_model_repository": "openai-community/gpt2",
        "expected_model_revision": "282e17ddc99feebb3443a5904dd65ac6d0b86055",
        "expected_tokenizer_asset_url": (
            "https://huggingface.co/openai-community/gpt2/resolve/"
            "282e17ddc99feebb3443a5904dd65ac6d0b86055/tokenizer.json"
        ),
        "encoding": "gpt2",
        "tiktoken_version": "test-version",
        "regular_token_count": 2,
        "special_token_count": 1,
        "vocabulary_size": 3,
        "end_of_text_id": 2,
        "tokenizer_json_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "exact_match": True,
    }


def test_injected_encoding_does_not_require_tiktoken_package_metadata(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    path = tmp_path / "tokenizer.json"
    _write_tokenizer(path)

    def missing_package(_: str) -> str:
        raise PackageNotFoundError("tiktoken")

    monkeypatch.setattr("llm_lab.foundations.tokenizer_validation.version", missing_package)

    report = compare_gpt2_tokenizer_mapping(path, encoding=FakeGPT2Encoding())

    assert report.tiktoken_version == "not-installed (injected encoding)"


def test_same_vocabulary_size_with_wrong_id_is_rejected(tmp_path: Path) -> None:
    path = tmp_path / "tokenizer.json"
    _write_tokenizer(path, wrong_id=True)

    with pytest.raises(ValueError, match="mapping mismatch"):
        compare_gpt2_tokenizer_mapping(path, encoding=FakeGPT2Encoding())


def test_missing_end_of_text_special_token_is_rejected(tmp_path: Path) -> None:
    path = tmp_path / "tokenizer.json"
    path.write_text(
        json.dumps({"model": {"type": "BPE", "vocab": {"a": 0, " ": 1}}, "added_tokens": []}),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="special-token mapping differs"):
        compare_gpt2_tokenizer_mapping(path, encoding=FakeGPT2Encoding())
