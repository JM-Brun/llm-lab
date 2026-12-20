"""Tests for the educational byte-level BPE trainer."""

import json

import pytest

from llm_lab.foundations.byte_bpe import ByteLevelBPE


def test_training_is_deterministic_and_uses_lexicographic_tie_break() -> None:
    first = ByteLevelBPE.train(["ab", "ba"], vocab_size=257)
    second = ByteLevelBPE.train(["ab", "ba"], vocab_size=257)

    assert first.merges == second.merges
    assert first.merges == ((b"a", b"b"),)


def test_training_learns_repeated_pairs_and_replays_them() -> None:
    tokenizer = ByteLevelBPE.train(["abab", "abab"], vocab_size=258)

    assert tokenizer.vocab_size == 258
    assert tokenizer.merges == ((b"a", b"b"), (b"ab", b"ab"))
    assert tokenizer.encode("abab") == [257]
    assert tokenizer.decode(tokenizer.encode("abab")) == "abab"


def test_unicode_round_trip_and_byte_coverage() -> None:
    tokenizer = ByteLevelBPE.train(
        ["Bonjour, café ☕ — नमस्ते — 日本語 — e\u0301"],
        vocab_size=280,
    )
    text = "Bonjour, café ☕ — नमस्ते — 日本語 — e\u0301"

    assert tokenizer.decode(tokenizer.encode(text)) == text
    assert all(bytes((value,)) in tokenizer.vocabulary for value in range(256))


def test_merges_do_not_cross_whitespace_boundaries() -> None:
    tokenizer = ByteLevelBPE.train(["ab ab"], vocab_size=257)

    assert tokenizer.encode("ab ab") == [256, 32, 256]
    assert tokenizer.decode(tokenizer.encode("ab ab")) == "ab ab"


def test_empty_corpus_and_empty_text_keep_the_base_vocabulary() -> None:
    tokenizer = ByteLevelBPE.train([], vocab_size=256)

    assert tokenizer.vocab_size == 256
    assert tokenizer.encode("") == []
    assert tokenizer.decode([]) == ""


def test_save_load_preserves_merges_ids_and_round_trip(tmp_path) -> None:
    tokenizer = ByteLevelBPE.train(["repeat repeat", "repeat"], vocab_size=270)
    path = tmp_path / "tokenizer.json"

    tokenizer.save(path)
    restored = ByteLevelBPE.load(path)

    assert json.loads(path.read_text(encoding="utf-8")) == tokenizer.to_dict()
    assert restored.merges == tokenizer.merges
    assert restored.vocabulary == tokenizer.vocabulary
    assert restored.encode("repeat repeat") == tokenizer.encode("repeat repeat")
    assert restored.decode(restored.encode("repeat repeat")) == "repeat repeat"


def test_decode_rejects_non_integer_and_out_of_range_ids() -> None:
    tokenizer = ByteLevelBPE.train([], vocab_size=256)

    with pytest.raises(TypeError, match="integers"):
        tokenizer.decode([1.5])  # type: ignore[list-item]
    with pytest.raises(TypeError, match="integers"):
        tokenizer.decode([True])  # type: ignore[list-item]
    with pytest.raises(ValueError, match=r"\[0, 256\)"):
        tokenizer.decode([-1])
    with pytest.raises(ValueError, match=r"\[0, 256\)"):
        tokenizer.decode([256])


def test_training_rejects_invalid_input_and_vocabulary_size() -> None:
    with pytest.raises(ValueError, match="at least 256"):
        ByteLevelBPE.train(["text"], vocab_size=255)
    with pytest.raises(TypeError, match="integer"):
        ByteLevelBPE.train(["text"], vocab_size=True)
    with pytest.raises(TypeError, match="only strings"):
        ByteLevelBPE.train(["text", 42], vocab_size=256)  # type: ignore[list-item]


def test_serialization_rejects_unknown_profile_and_malformed_merges() -> None:
    tokenizer = ByteLevelBPE.train(["ab"], vocab_size=257)
    data = tokenizer.to_dict()
    data["pre_tokenization"] = "unknown"
    with pytest.raises(ValueError, match="pre-tokenization"):
        ByteLevelBPE.from_dict(data)

    data = tokenizer.to_dict()
    data["merges"] = [["61"]]
    with pytest.raises(ValueError, match="pairs of hexadecimal"):
        ByteLevelBPE.from_dict(data)


def test_constructor_rejects_merge_that_does_not_create_new_token() -> None:
    with pytest.raises(ValueError, match="new byte-string token"):
        ByteLevelBPE(\n            ((b"a", b"b"), (b"b", b"c"), (b"ab", b"c"), (b"a", b"bc"))\n        )
