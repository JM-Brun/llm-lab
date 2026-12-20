"""Tests for the isolated educational byte-level BPE implementation."""

import json

import pytest

from llm_lab.foundations.byte_bpe import ByteLevelBPETokenizer


def test_training_is_deterministic_and_learns_replayable_merges() -> None:
    corpus = ["abab", "abab", "abab"]
    first = ByteLevelBPETokenizer.train(corpus, max_vocab_size=258, min_frequency=2)
    second = ByteLevelBPETokenizer.train(corpus, max_vocab_size=258, min_frequency=2)

    assert first.merges == second.merges
    assert first.encode("abab") == second.encode("abab")
    assert len(first.vocabulary) == 258
    assert first.decode(first.encode("abab")) == "abab"


def test_pair_ties_use_lexicographic_byte_order() -> None:
    tokenizer = ByteLevelBPETokenizer.train(
        ["ab", "ba"], max_vocab_size=257, min_frequency=1
    )

    assert tokenizer.merges == ((b"a", b"b"),)


def test_overlapping_pair_occurrences_merge_non_overlappingly() -> None:
    tokenizer = ByteLevelBPETokenizer.train(
        ["aaa", "aaa"], max_vocab_size=257, min_frequency=2
    )

    assert tokenizer.merges == ((b"a", b"a"),)
    assert tokenizer.decode(tokenizer.encode("aaa")) == "aaa"


def test_pairs_below_minimum_frequency_are_not_merged() -> None:
    tokenizer = ByteLevelBPETokenizer.train(
        ["ab"], max_vocab_size=257, min_frequency=2
    )

    assert tokenizer.merges == ()


def test_base_vocabulary_covers_all_256_byte_values() -> None:
    tokenizer = ByteLevelBPETokenizer.train([], max_vocab_size=256)

    assert tokenizer.vocabulary[:256] == tuple(bytes([value]) for value in range(256))
    assert tokenizer.vocab_size == 256


@pytest.mark.parametrize(
    "sample",
    [
        "",
        "ASCII text",
        "café — déjà vu",
        "e\u0301",
        "emoji: ☕ 🧠",
        "中文と日本語",
        "العربية",
        "नमस्ते",
        "line one\nline two\tend",
    ],
)
def test_unicode_text_round_trips(sample: str) -> None:
    tokenizer = ByteLevelBPETokenizer.train(
        [sample, sample, "shared repeated text"],
        max_vocab_size=300,
        min_frequency=2,
    )

    assert tokenizer.decode(tokenizer.encode(sample)) == sample


def test_merges_stay_within_whitespace_pretokenization_boundaries() -> None:
    tokenizer = ByteLevelBPETokenizer.train(
        ["ab cd", "ab cd"], max_vocab_size=300, min_frequency=2
    )

    assert tokenizer.merges == ((b"a", b"b"), (b"c", b"d"))
    assert tokenizer.encode("ab cd") == [256, ord(" "), 257]
    assert tokenizer.decode(tokenizer.encode("ab cd")) == "ab cd"


def test_special_tokens_are_additional_to_max_vocabulary_size() -> None:
    tokenizer = ByteLevelBPETokenizer.train(
        ["ordinary text"],
        max_vocab_size=256,
        special_tokens=["<|end|>"],
    )

    assert len(tokenizer.vocabulary) == 256
    assert tokenizer.vocab_size == 257


def test_duplicate_special_token_spellings_are_rejected() -> None:
    with pytest.raises(ValueError, match="must be unique"):
        ByteLevelBPETokenizer.train(
            ["ordinary text"], special_tokens=["<|end|>", "<|end|>"]
        )


def test_special_tokens_require_explicit_permission() -> None:
    tokenizer = ByteLevelBPETokenizer.train(
        ["hello world", "hello world"],
        max_vocab_size=260,
        special_tokens=["<|end|>"],
    )

    with pytest.raises(ValueError, match="disallowed special token"):
        tokenizer.encode("hello<|end|>")

    encoded = tokenizer.encode("hello<|end|>", allowed_special={"<|end|>"})
    assert encoded[-1] == len(tokenizer.vocabulary)
    assert tokenizer.decode(encoded) == "hello<|end|>"


def test_unknown_special_tokens_and_invalid_arguments_are_rejected() -> None:
    tokenizer = ByteLevelBPETokenizer.train(["abc"])

    with pytest.raises(ValueError, match="unknown special token"):
        tokenizer.encode("abc", allowed_special={"<|unknown|>"})
    with pytest.raises(ValueError, match="only strings"):
        tokenizer.encode("abc", allowed_special={1})  # type: ignore[arg-type]
    with pytest.raises(TypeError, match="only strings"):
        ByteLevelBPETokenizer.train([1])  # type: ignore[list-item]
    with pytest.raises(ValueError, match="max_vocab_size"):
        ByteLevelBPETokenizer.train(["abc"], max_vocab_size=255)
    with pytest.raises(ValueError, match="min_frequency"):
        ByteLevelBPETokenizer.train(["abc"], min_frequency=0)


def test_save_load_preserves_merges_ids_and_special_token_behavior(tmp_path) -> None:
    tokenizer = ByteLevelBPETokenizer.train(
        ["repeat repeat", "repeat repeat"],
        max_vocab_size=275,
        special_tokens=["<|end|>"],
    )
    path = tmp_path / "tokenizer.json"
    tokenizer.save(path)
    restored = ByteLevelBPETokenizer.load(path)

    sample = "repeat repeat<|end|>"
    original_ids = tokenizer.encode(sample, allowed_special={"<|end|>"})
    restored_ids = restored.encode(sample, allowed_special={"<|end|>"})

    assert restored.merges == tokenizer.merges
    assert restored.vocabulary == tokenizer.vocabulary
    assert restored_ids == original_ids
    assert restored.decode(restored_ids) == sample


def test_loader_rejects_unknown_artifact_profile(tmp_path) -> None:
    path = tmp_path / "tokenizer.json"
    path.write_text(
        json.dumps(
            {
                "format_version": 1,
                "pre_tokenization_profile": "unknown",
                "normalization_policy": "none",
                "base_vocabulary": "all-256-byte-values",
                "merges": [],
                "special_tokens": [],
            }
        ),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="pre-tokenization profile"):
        ByteLevelBPETokenizer.load(path)


@pytest.mark.parametrize("version", [True, 1.0])
def test_loader_rejects_non_integer_format_versions(tmp_path, version) -> None:
    path = tmp_path / "tokenizer.json"
    path.write_text(
        json.dumps(
            {
                "format_version": version,
                "pre_tokenization_profile": "unicode-whitespace-runs-v1",
                "normalization_policy": "none",
                "base_vocabulary": "all-256-byte-values",
                "merges": [],
                "special_tokens": [],
            }
        ),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="format version"):
        ByteLevelBPETokenizer.load(path)


def test_decode_rejects_out_of_range_and_non_integer_ids() -> None:
    tokenizer = ByteLevelBPETokenizer.train([])

    with pytest.raises(ValueError, match="outside"):
        tokenizer.decode([256])
    with pytest.raises(ValueError, match="integers"):
        tokenizer.decode([True])  # type: ignore[list-item]


def test_reserved_special_token_spellings_are_rejected_during_training() -> None:
    with pytest.raises(ValueError, match="reserved special-token spelling"):
        ByteLevelBPETokenizer.train(
            ["hello<|end|>world"],
            special_tokens=["<|end|>"],
        )


def test_special_token_schema_rejects_a_bare_string() -> None:
    with pytest.raises(ValueError, match="non-empty strings"):
        ByteLevelBPETokenizer.train(
            ["ordinary text"], special_tokens="<|end|>"
        )  # type: ignore[arg-type]


def test_constructor_rejects_malformed_merge_symbols() -> None:
    with pytest.raises(ValueError, match="two non-empty byte symbols"):
        ByteLevelBPETokenizer([(b"a", "b")])  # type: ignore[list-item]


def test_constructor_rejects_duplicate_merge_results() -> None:
    with pytest.raises(ValueError, match="new vocabulary symbol"):
        ByteLevelBPETokenizer([(b"a", b"b"), (b"a", b"b")])


def test_training_rejects_a_single_string_as_the_corpus_container() -> None:
    with pytest.raises(TypeError, match="iterable of documents"):
        ByteLevelBPETokenizer.train("not a document collection")  # type: ignore[arg-type]

