"""Exact GPT-2 byte-level BPE vocabulary comparison against tiktoken.

The validator compares token *bytes* and IDs, not vocabulary sizes or decoded
Unicode strings. It consumes the tokenizer.json from the same immutable
Hugging Face model revision as the checkpoint; no model weights are needed.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from dataclasses import dataclass
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Protocol, cast

GPT2_SMALL_REPOSITORY = "openai-community/gpt2"
GPT2_SMALL_REVISION = "282e17ddc99feebb3443a5904dd65ac6d0b86055"
GPT2_SMALL_TOKENIZER_URL = (
    "https://huggingface.co/openai-community/gpt2/resolve/"
    f"{GPT2_SMALL_REVISION}/tokenizer.json"
)


class GPT2Encoding(Protocol):
    """Small public surface required from a GPT-2 tiktoken encoding."""

    eot_token: int
    n_vocab: int
    special_tokens_set: set[str]

    def decode_single_token_bytes(self, token: int) -> bytes: ...


@dataclass(frozen=True)
class TokenizerMappingReport:
    """Summary of an exact tokenizer vocabulary comparison."""

    expected_model_repository: str
    expected_model_revision: str
    expected_tokenizer_asset_url: str
    encoding_name: str
    tiktoken_version: str
    regular_token_count: int
    special_token_count: int
    vocabulary_size: int
    end_of_text_id: int
    tokenizer_json_sha256: str

    def as_dict(self) -> dict[str, str | int | bool]:
        """Return a JSON-serializable report."""
        return {
            "expected_model_repository": self.expected_model_repository,
            "expected_model_revision": self.expected_model_revision,
            "expected_tokenizer_asset_url": self.expected_tokenizer_asset_url,
            "encoding": self.encoding_name,
            "tiktoken_version": self.tiktoken_version,
            "regular_token_count": self.regular_token_count,
            "special_token_count": self.special_token_count,
            "vocabulary_size": self.vocabulary_size,
            "end_of_text_id": self.end_of_text_id,
            "tokenizer_json_sha256": self.tokenizer_json_sha256,
            "exact_match": True,
        }


def gpt2_byte_decoder() -> dict[str, int]:
    """Build GPT-2's reversible visible-Unicode-to-byte mapping."""
    visible_bytes = (
        list(range(ord("!"), ord("~") + 1))
        + list(range(ord("¡"), ord("¬") + 1))
        + list(range(ord("®"), ord("ÿ") + 1))
    )
    visible_codepoints = visible_bytes.copy()
    extra = 0
    for byte in range(256):
        if byte not in visible_bytes:
            visible_bytes.append(byte)
            visible_codepoints.append(256 + extra)
            extra += 1
    return {
        chr(codepoint): byte
        for byte, codepoint in zip(visible_bytes, visible_codepoints, strict=True)
    }


def _tokenizer_vocab(document: Mapping[str, object]) -> dict[str, int]:
    model = document.get("model")
    if not isinstance(model, dict) or model.get("type") != "BPE":
        raise ValueError("tokenizer.json must contain a BPE model")
    vocabulary = model.get("vocab")
    if not isinstance(vocabulary, dict) or not vocabulary:
        raise ValueError("tokenizer.json is missing model.vocab")
    if not all(
        isinstance(token, str) and isinstance(token_id, int) and not isinstance(token_id, bool)
        for token, token_id in vocabulary.items()
    ):
        raise ValueError("model.vocab must map token strings to integer IDs")
    return vocabulary


def _special_tokens(document: Mapping[str, object]) -> dict[str, int]:
    added_tokens = document.get("added_tokens", [])
    if not isinstance(added_tokens, list):
        raise ValueError("tokenizer.json added_tokens must be a list")
    result: dict[str, int] = {}
    for item in added_tokens:
        if not isinstance(item, dict) or item.get("special") is not True:
            continue
        content = item.get("content")
        token_id = item.get("id")
        if (
            not isinstance(content, str)
            or not isinstance(token_id, int)
            or isinstance(token_id, bool)
        ):
            raise ValueError("special added tokens need string content and integer IDs")
        if content in result and result[content] != token_id:
            raise ValueError(f"conflicting IDs for special token {content!r}")
        result[content] = token_id
    return result


def _installed_tiktoken_version() -> str:
    """Return package provenance without requiring the optional package."""
    try:
        return version("tiktoken")
    except PackageNotFoundError:
        return "not-installed (injected encoding)"


def compare_gpt2_tokenizer_mapping(
    tokenizer_json_path: str | Path,
    *,
    encoding: GPT2Encoding | None = None,
    encoding_name: str = "gpt2",
) -> TokenizerMappingReport:
    """Compare every regular token byte sequence and special-token ID.

    The tokenizer.json must come from the same pinned model repository
    revision as the checkpoint. Equal vocabulary sizes are not accepted as
    evidence: all regular token byte sequences are matched to their IDs.
    """
    if encoding is None:
        try:
            import tiktoken
        except ModuleNotFoundError as exc:
            if exc.name != "tiktoken":
                raise
            raise ImportError(
                "Install the optional tokenizer dependency with "
                "pip install -r docs/requirements-tokenizer-example.txt"
            ) from exc
        selected_encoding = cast(GPT2Encoding, tiktoken.get_encoding(encoding_name))
    else:
        selected_encoding = encoding

    path = Path(tokenizer_json_path)
    raw_bytes = path.read_bytes()
    document = json.loads(raw_bytes)
    if not isinstance(document, dict):
        raise ValueError("tokenizer.json root must be an object")

    vocabulary = _tokenizer_vocab(document)
    special_tokens = _special_tokens(document)
    expected_special = {"<|endoftext|>": int(selected_encoding.eot_token)}
    if selected_encoding.special_tokens_set != set(expected_special):
        raise ValueError(
            "the selected tiktoken encoding does not have the expected GPT-2 special-token set"
        )

    for token, token_id in expected_special.items():
        vocab_id = vocabulary.get(token)
        if vocab_id is not None and vocab_id != token_id:
            raise ValueError(f"special token {token!r} has inconsistent model.vocab ID")
        added_id = special_tokens.get(token)
        if added_id is not None and added_id != token_id:
            raise ValueError(f"special token {token!r} has ID {added_id}, expected {token_id}")
    if special_tokens != expected_special:
        raise ValueError(
            f"special-token mapping differs: expected {expected_special!r}, got {special_tokens!r}"
        )

    decoder = gpt2_byte_decoder()
    actual_regular: dict[bytes, int] = {}
    for token, token_id in vocabulary.items():
        if token in expected_special:
            continue
        try:
            token_bytes = bytes(decoder[character] for character in token)
        except KeyError as exc:
            raise ValueError(
                f"model.vocab token {token!r} is not valid GPT-2 byte-level text"
            ) from exc
        if token_bytes in actual_regular:
            raise ValueError(f"duplicate byte sequence in model.vocab: {token!r}")
        actual_regular[token_bytes] = token_id

    expected_regular = {
        selected_encoding.decode_single_token_bytes(token_id): token_id
        for token_id in range(int(selected_encoding.eot_token))
    }
    missing = expected_regular.keys() - actual_regular.keys()
    unexpected = actual_regular.keys() - expected_regular.keys()
    mismatched_ids = [
        token_bytes
        for token_bytes in expected_regular.keys() & actual_regular.keys()
        if expected_regular[token_bytes] != actual_regular[token_bytes]
    ]
    if missing or unexpected or mismatched_ids:
        raise ValueError(
            "GPT-2 token-to-ID mapping mismatch: "
            f"{len(missing)} missing tokens, {len(unexpected)} unexpected tokens, "
            f"{len(mismatched_ids)} IDs differ"
        )

    expected_vocab_size = int(selected_encoding.n_vocab)
    if expected_vocab_size != len(expected_regular) + len(expected_special):
        raise ValueError("tiktoken vocabulary is not the expected GPT-2 vocabulary")
    return TokenizerMappingReport(
        expected_model_repository=GPT2_SMALL_REPOSITORY,
        expected_model_revision=GPT2_SMALL_REVISION,
        expected_tokenizer_asset_url=GPT2_SMALL_TOKENIZER_URL,
        encoding_name=encoding_name,
        tiktoken_version=_installed_tiktoken_version(),
        regular_token_count=len(expected_regular),
        special_token_count=len(expected_special),
        vocabulary_size=expected_vocab_size,
        end_of_text_id=int(selected_encoding.eot_token),
        tokenizer_json_sha256=hashlib.sha256(raw_bytes).hexdigest(),
    )
