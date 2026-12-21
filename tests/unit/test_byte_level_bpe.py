"""Tests for the educational byte-level BPE trainer and replay artifact."""

import json

import pytest

from llm_lab.build.bpe import (
    ByteLevelBPE,
    train_byte_level_bpe,
    train_byte_level_bpe_from_split,
)
from llm_lab.build.corpus import CorpusDocument, split_corpus


def test_training_is_deterministic_and_uses_lexical_tie_breaking() -> None:
    first = train_byte_level_bpe(["ba", "ab"], vocab_size=257, min_frequency=1)
    second = train_byte_level_bpe(["ab", "ba"], vocab_size=257, min_frequency=1)

    assert first.merges == ((ord("a"), ord("b")),)
    assert first.merges == second.merges
    assert first.to_dict() == second.to_dict()


def test_training_learns_repeated_pairs_and_reduces_encoded_length() -> None:
    tokenizer = train_byte_level_bpe(
        ["abab abab", "abab"],
        vocab_size=260,
        min_frequency=2,
    )

    assert tokenizer.merges
    assert len(tokenizer.encode("abab abab")) < len("abab abab".encode("utf-8"))
    assert tokenizer.decode(tokenizer.encode("abab abab")) == "abab abab"


def test_merges_do_not_cross_whitespace_pretokenization_boundaries() -> None:
    tokenizer = train_byte_level_bpe(["a b", "a b"], vocab_size=300, min_frequency=1)

    assert tokenizer.merges == ()
    assert tokenizer.encode("a b") == [ord("a"), ord(" "), ord("b")]


def test_unicode_round_trip_preserves_accents_combining_marks_and_emoji() -> None:
    text = "café e\u0301 — 東京 🙂"
    tokenizer = train_byte_level_bpe([text, text], vocab_size=270, min_frequency=2)

    assert tokenizer.decode(tokenizer.encode(text)) == text


def test_all_base_byte_ids_are_valid_and_utf8_bytes_decode_together() -> None:
    tokenizer = ByteLevelBPE(())

    assert tokenizer.vocab_size == 256
    assert tokenizer.decode([0xC3, 0xA9]) == "é"
    assert tokenizer.decode([0x41, 0x42, 0x43]) == "ABC"
    assert tokenizer.decode(list(range(256)))


def test_save_and_load_preserve_merge_ranks_ids_and_round_trip(tmp_path) -> None:
    tokenizer = train_byte_level_bpe(
        ["banana bandana", "banana bandana"],
        vocab_size=270,
        min_frequency=2,
    )
    path = tmp_path / "tokenizer.json"

    tokenizer.save(path)
    restored = ByteLevelBPE.load(path)

    assert restored.to_dict() == tokenizer.to_dict()
    assert restored.encode("banana bandana") == tokenizer.encode("banana bandana")
    assert restored.decode(restored.encode("banana bandana")) == "banana bandana"
    assert json.loads(path.read_text(encoding="utf-8"))["special_tokens"] == []


def test_special_token_spellings_are_ordinary_text() -> None:
    tokenizer = train_byte_level_bpe(["<|endoftext|>"], vocab_size=256)

    assert tokenizer.decode(tokenizer.encode("<|endoftext|>")) == "<|endoftext|>"


def test_invalid_training_inputs_are_rejected() -> None:
    with pytest.raises(TypeError, match="not one string"):
        train_byte_level_bpe("not an iterable of documents", vocab_size=256)
    with pytest.raises(ValueError, match="greater than or equal to 256"):
        train_byte_level_bpe(["text"], vocab_size=255)
    with pytest.raises(ValueError, match="positive integer"):
        train_byte_level_bpe(["text"], vocab_size=256, min_frequency=0)
    with pytest.raises(ValueError, match="non-empty segment"):
        train_byte_level_bpe(["", ""], vocab_size=256)
    with pytest.raises(TypeError, match="only strings"):
        train_byte_level_bpe(["valid", 1], vocab_size=256)  # type: ignore[list-item]


def test_invalid_token_ids_and_serialized_merges_are_rejected() -> None:
    tokenizer = ByteLevelBPE(())

    with pytest.raises(ValueError, match="token ID must be in"):
        tokenizer.decode([256])
    with pytest.raises(ValueError, match="must be integers"):
        tokenizer.decode([True])  # type: ignore[list-item]
    with pytest.raises(ValueError, match="previously defined"):
        ByteLevelBPE(((256, 97),))
    with pytest.raises(ValueError, match="unsupported pre-tokenization"):
        ByteLevelBPE((), pretokenizer_profile="gpt2")
    with pytest.raises(ValueError, match="does not define special tokens"):
        ByteLevelBPE.from_dict(
            {
                **tokenizer.to_dict(),
                "special_tokens": ["<|endoftext|>"],
            }
        )



def test_split_aware_training_ignores_validation_and_test_text() -> None:
    documents = [
        CorpusDocument(
            document_id=f"doc-{index}",
            source_id=f"source-{index}",
            provenance_uri=f"https://example.org/{index}",
            licence_status="unknown",
            language="en",
            group_id=f"group-{index}",
            text=text,
        )
        for index, text in enumerate(
            [
                "aaaa aaaa",
                "validation-only-zzzz",
                "test-only-yyyy",
                "more-validation",
                "more-test",
                "train-repeat-aaaa",
            ]
        )
    ]
    first_split = split_corpus(documents, seed="no-leakage")
    train_texts = [document.text for document in first_split.train]
    changed_held_out = [
        CorpusDocument(
            document_id=document.document_id,
            source_id=document.source_id,
            provenance_uri=document.provenance_uri,
            licence_status=document.licence_status,
            language=document.language,
            group_id=document.group_id,
            text=(\n                document.text\n                if document in first_split.train\n                else f"held-out-changed-{document.document_id}"\n            ),
        )
        for document in documents
    ]
    second_split = split_corpus(changed_held_out, seed="no-leakage")

    first = train_byte_level_bpe_from_split(first_split, vocab_size=270, min_frequency=1)
    second = train_byte_level_bpe_from_split(second_split, vocab_size=270, min_frequency=1)

    assert train_texts == [document.text for document in second_split.train]
    assert first.merges == second.merges
