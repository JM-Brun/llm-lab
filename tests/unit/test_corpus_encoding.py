"""Tests for the frozen-tokenizer corpus encoding contract."""

import json

import pytest

from llm_lab.build.bpe import train_byte_level_bpe_from_split
from llm_lab.build.corpus import CorpusDocument, CorpusSplit, split_corpus
from llm_lab.build.encoding import EncodedCorpusSplit, encode_corpus_split


def _split() -> CorpusSplit:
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
            (
                "train text repeated",
                "validation-only words",
                "test-only symbols",
                "another train text",
                "another validation document",
                "another test document",
            )
        )
    ]
    return split_corpus(documents, seed="encoding-contract")


def test_encoding_preserves_partitions_and_document_boundaries() -> None:
    corpus = _split()
    tokenizer = train_byte_level_bpe_from_split(
        corpus,
        vocab_size=270,
        min_frequency=1,
    )

    encoded = encode_corpus_split(corpus, tokenizer)

    assert [item.document_id for item in encoded.train] == [
        item.document_id for item in corpus.train
    ]
    assert [item.document_id for item in encoded.validation] == [
        item.document_id for item in corpus.validation
    ]
    assert [item.document_id for item in encoded.test] == [item.document_id for item in corpus.test]
    for split_name in ("train", "validation", "test"):
        source_documents = getattr(corpus, split_name)
        encoded_documents = getattr(encoded, split_name)
        assert len(source_documents) == len(encoded_documents)
        for source, result in zip(source_documents, encoded_documents, strict=True):
            assert result.token_ids == tuple(tokenizer.encode(source.text))
            assert result.source_id == source.source_id
            assert result.group_id == source.group_id


def test_encoding_uses_one_frozen_tokenizer_and_records_fingerprints() -> None:
    corpus = _split()
    tokenizer = train_byte_level_bpe_from_split(
        corpus,
        vocab_size=270,
        min_frequency=1,
    )

    first = encode_corpus_split(corpus, tokenizer)
    second = encode_corpus_split(corpus, tokenizer)

    assert first == second
    assert first.corpus_fingerprint_sha256 == corpus.fingerprint_sha256
    assert len(first.tokenizer_fingerprint_sha256) == 64
    assert first.tokenizer_vocab_size == tokenizer.vocab_size


def test_serialized_encoded_contract_is_json_safe_and_contains_no_source_text() -> None:
    corpus = _split()
    tokenizer = train_byte_level_bpe_from_split(
        corpus,
        vocab_size=270,
        min_frequency=1,
    )

    encoded = encode_corpus_split(corpus, tokenizer)
    payload = encoded.to_dict()
    serialized = json.dumps(payload)

    assert json.loads(serialized)["schema_version"] == 1
    assert set(payload["partitions"]) == {"train", "validation", "test"}
    assert "train text repeated" not in serialized
    assert "tokenizer_fingerprint_sha256" in serialized
    assert "boundary_policy" in serialized


def test_encoding_rejects_noncanonical_inputs() -> None:
    corpus = _split()
    tokenizer = train_byte_level_bpe_from_split(
        corpus,
        vocab_size=256,
        min_frequency=1,
    )

    with pytest.raises(TypeError, match="CorpusSplit"):
        encode_corpus_split(object(), tokenizer)  # type: ignore[arg-type]
    with pytest.raises(TypeError, match="ByteLevelBPE"):
        encode_corpus_split(corpus, object())  # type: ignore[arg-type]


def test_encoded_artifact_save_load_round_trip(tmp_path) -> None:
    corpus = _split()
    tokenizer = train_byte_level_bpe_from_split(
        corpus,
        vocab_size=270,
        min_frequency=1,
    )
    encoded = encode_corpus_split(corpus, tokenizer)
    artifact_path = tmp_path / "encoded-corpus.json"

    encoded.save(artifact_path)
    restored = EncodedCorpusSplit.load(artifact_path)

    assert restored == encoded
    assert artifact_path.read_text(encoding="utf-8").endswith("\\n")
    assert "train text repeated" not in artifact_path.read_text(encoding="utf-8")


def test_encoded_artifact_rejects_out_of_vocabulary_token_id() -> None:
    corpus = _split()
    tokenizer = train_byte_level_bpe_from_split(
        corpus,
        vocab_size=256,
        min_frequency=1,
    )
    payload = encode_corpus_split(corpus, tokenizer).to_dict()
    payload["partitions"]["train"][0]["token_ids"] = [256]

    with pytest.raises(ValueError, match="within the tokenizer vocabulary"):
        EncodedCorpusSplit.from_dict(payload)


def test_encoded_artifact_rejects_duplicate_document_ids_across_partitions() -> None:
    corpus = _split()
    tokenizer = train_byte_level_bpe_from_split(
        corpus,
        vocab_size=256,
        min_frequency=1,
    )
    payload = encode_corpus_split(corpus, tokenizer).to_dict()
    partitions = payload["partitions"]
    partitions["validation"][0]["document_id"] = partitions["train"][0]["document_id"]

    with pytest.raises(ValueError, match="unique across partitions"):
        EncodedCorpusSplit.from_dict(payload)


def test_encoded_artifact_rejects_unsupported_schema_version() -> None:
    corpus = _split()
    tokenizer = train_byte_level_bpe_from_split(
        corpus,
        vocab_size=256,
        min_frequency=1,
    )
    payload = encode_corpus_split(corpus, tokenizer).to_dict()
    payload["schema_version"] = 2

    with pytest.raises(ValueError, match="schema_version"):
        EncodedCorpusSplit.from_dict(payload)


def test_encoded_artifact_rejects_group_leakage_across_partitions() -> None:
    corpus = _split()
    tokenizer = train_byte_level_bpe_from_split(
        corpus,
        vocab_size=256,
        min_frequency=1,
    )
    payload = encode_corpus_split(corpus, tokenizer).to_dict()
    partitions = payload["partitions"]
    partitions["validation"][0]["group_id"] = partitions["train"][0]["group_id"]

    with pytest.raises(ValueError, match="must not cross corpus partitions"):
        EncodedCorpusSplit.from_dict(payload)
