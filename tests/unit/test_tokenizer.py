"""Tests for the optional tiktoken text-input adapter."""

from typing import NoReturn

import numpy as np
import pytest

import llm_lab.foundations.tokenizer as tokenizer_module
from llm_lab.foundations.generate import generate
from llm_lab.foundations.gpt import GPT
from llm_lab.foundations.gpt_config import GPTConfig
from llm_lab.foundations.tokenizer import TiktokenTokenizer


def _small_config(vocab_size: int, seed: int = 0) -> GPTConfig:
    return GPTConfig(
        vocab_size=vocab_size,
        context_length=16,
        embedding_dim=8,
        num_heads=2,
        num_layers=1,
        mlp_hidden_dim=16,
        seed=seed,
    )


def test_invalid_encoding_name_and_non_string_text_are_rejected(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with pytest.raises(ValueError, match="non-empty string"):
        TiktokenTokenizer(" ")

    class FakeTiktoken:
        @staticmethod
        def get_encoding(_: str) -> None:
            raise ValueError("not found")

    monkeypatch.setattr(tokenizer_module, "import_module", lambda _: FakeTiktoken())
    with pytest.raises(ValueError, match="Unknown tiktoken encoding"):
        TiktokenTokenizer("unknown")


def test_encoding_metadata_and_empty_text() -> None:
    tokenizer = TiktokenTokenizer("gpt2")

    assert tokenizer.encoding_name == "gpt2"
    assert tokenizer.package_version == "0.14.0"
    assert tokenizer.vocab_size == 50257
    encoded = tokenizer.encode("")

    assert encoded.shape == (0,)
    assert encoded.dtype == np.int64
    assert tokenizer.decode(encoded) == ""


def test_encode_decode_round_trip_for_unicode_and_punctuation() -> None:
    tokenizer = TiktokenTokenizer("gpt2")
    text = "Bonjour, monde !\nLes modèles parlent-ils déjà ? — café ☕"

    token_ids = tokenizer.encode(text)

    with pytest.raises(TypeError, match="text must be a string"):
        tokenizer.encode(42)  # type: ignore[arg-type]
    assert token_ids.ndim == 1
    assert token_ids.dtype == np.int64
    assert tokenizer.decode(token_ids) == text


def test_special_token_spellings_are_rejected_by_default() -> None:
    tokenizer = TiktokenTokenizer("gpt2")

    with pytest.raises(ValueError, match="disallowed special token"):
        tokenizer.encode("before <|endoftext|> after")


def test_special_token_can_be_allowed_explicitly() -> None:
    tokenizer = TiktokenTokenizer("gpt2")

    token_ids = tokenizer.encode(
        "<|endoftext|>",
        allowed_special={"<|endoftext|>"},
    )

    np.testing.assert_array_equal(token_ids, [50256])
    assert tokenizer.decode(token_ids) == "<|endoftext|>"


def test_unknown_allowed_special_token_is_rejected() -> None:
    tokenizer = TiktokenTokenizer("gpt2")

    with pytest.raises(ValueError, match="Unknown special token"):
        tokenizer.encode("text", allowed_special={"<|not-a-token|>"})


def test_allowed_special_argument_must_be_a_collection_of_strings() -> None:
    tokenizer = TiktokenTokenizer("gpt2")

    with pytest.raises(ValueError, match="collection of token strings"):
        tokenizer.encode("text", allowed_special="<|endoftext|>")
    with pytest.raises(ValueError, match="only strings"):
        tokenizer.encode("text", allowed_special={1})  # type: ignore[arg-type]


def test_decode_rejects_invalid_shapes_types_and_ranges() -> None:
    tokenizer = TiktokenTokenizer("gpt2")

    with pytest.raises(ValueError, match="one-dimensional"):
        tokenizer.decode(np.array([[1, 2]], dtype=np.int64))
    with pytest.raises(ValueError, match="integer values"):
        tokenizer.decode(np.array([1.5]))
    with pytest.raises(ValueError, match=r"\[0, 50257\)"):
        tokenizer.decode(np.array([-1], dtype=np.int64))
    with pytest.raises(ValueError, match=r"\[0, 50257\)"):
        tokenizer.decode(np.array([50257], dtype=np.int64))


def test_model_vocabulary_compatibility_is_checked() -> None:
    tokenizer = TiktokenTokenizer("gpt2")

    tokenizer.assert_compatible(_small_config(tokenizer.vocab_size))
    with pytest.raises(ValueError, match="expects 50"):
        tokenizer.assert_compatible(_small_config(50))


def test_missing_optional_dependency_has_install_instruction(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def missing_package(_: str) -> NoReturn:
        raise ModuleNotFoundError("No module named 'tiktoken'", name="tiktoken")

    monkeypatch.setattr(tokenizer_module, "import_module", missing_package)

    with pytest.raises(
        ImportError, match=r"pip install -r docs/requirements-tokenizer-example\.txt"
    ):
        TiktokenTokenizer()


def test_text_to_ids_generation_and_decode_integration() -> None:
    tokenizer = TiktokenTokenizer("gpt2")
    model = GPT(_small_config(tokenizer.vocab_size))
    tokenizer.assert_compatible(model.config)
    prompt_ids = tokenizer.encode("Hello, world")

    generated_ids = generate(model, prompt_ids, max_new_tokens=2)
    decoded = tokenizer.decode(generated_ids)

    assert generated_ids.shape == (prompt_ids.size + 2,)
    np.testing.assert_array_equal(generated_ids[: prompt_ids.size], prompt_ids)
    assert isinstance(decoded, str)
