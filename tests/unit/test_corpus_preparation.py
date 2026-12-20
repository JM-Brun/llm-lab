"""Tests for traceable corpus preparation and deterministic splits."""

import json

import pytest

from llm_lab.build.corpus import CorpusDocument, split_corpus


def _document(index: int, *, group: str | None = None, text: str | None = None) -> CorpusDocument:
    return CorpusDocument(
        document_id=f"doc-{index:02d}",
        source_id=f"source-{index:02d}",
        provenance_uri=f"https://example.org/doc/{index}",
        licence_status="unknown",
        language="en",
        group_id=group or f"group-{index:02d}",
        text=text or f"Example corpus text {index}.",
    )


def test_group_split_is_deterministic_and_independent_of_input_order() -> None:
    documents = [_document(index) for index in range(30)]

    first = split_corpus(documents, seed="g1b-v1")
    second = split_corpus(list(reversed(documents)), seed="g1b-v1")

    assert first.fingerprint_sha256 == second.fingerprint_sha256
    assert first.to_manifest() == second.to_manifest()
    assert len(first.train) == 24
    assert len(first.validation) == 3
    assert len(first.test) == 3


def test_fingerprint_includes_seed_and_split_ratios() -> None:
    documents = [_document(index) for index in range(30)]

    default = split_corpus(documents, seed="seed-a")
    other_seed = split_corpus(documents, seed="seed-b")
    other_ratios = split_corpus(
        documents,
        seed="seed-a",
        ratios=(0.7, 0.2, 0.1),
    )

    assert default.fingerprint_sha256 != other_seed.fingerprint_sha256
    assert default.fingerprint_sha256 != other_ratios.fingerprint_sha256


def test_groups_never_cross_splits_and_every_document_is_assigned() -> None:
    documents = [
        _document(index, group=f"source-family-{index // 2:02d}")
        for index in range(30)
    ]

    split = split_corpus(documents, seed="group-isolation")
    group_assignments = {
        record.group_id: record.split
        for record in split.records
        if record.duplicate_of is None
    }

    assert len(group_assignments) == 15
    assert {record.split for record in split.records if record.duplicate_of is None} == {
        "train",
        "validation",
        "test",
    }
    assert all(
        group_assignments[document.group_id] == split_name
        for split_name, members in (
            ("train", split.train),
            ("validation", split.validation),
            ("test", split.test),
        )
        for document in members
    )


def test_exact_duplicates_are_audited_and_not_assigned_twice() -> None:
    documents = [
        _document(0, text="identical text"),
        _document(1, text="unique one"),
        _document(2, text="unique two"),
        _document(3, text="unique three"),
        _document(4, text="identical text"),
    ]

    split = split_corpus(documents, seed="deduplicate")

    duplicate = next(record for record in split.records if record.document_id == "doc-04")
    assert duplicate.duplicate_of == "doc-00"
    assert duplicate.split is None
    assert len(split.train) + len(split.validation) + len(split.test) == 4
    assert split.to_manifest()["counts"]["duplicate_documents"] == 1


def test_manifest_contains_provenance_and_hashes_but_never_source_text() -> None:
    split = split_corpus([_document(index) for index in range(6)], seed="manifest")

    serialized = json.dumps(split.to_manifest(), ensure_ascii=False)

    assert "https://example.org/doc/0" in serialized
    assert "content_sha256" in serialized
    assert "Example corpus text" not in serialized
    assert split.fingerprint_sha256


def test_split_requires_three_groups_and_valid_ratios() -> None:
    with pytest.raises(ValueError, match="at least three distinct groups"):
        split_corpus([_document(0), _document(1)], seed="too-small")

    documents = [_document(index) for index in range(6)]
    with pytest.raises(ValueError, match="sum to 1"):
        split_corpus(documents, seed="bad-ratios", ratios=(0.7, 0.2, 0.2))
    with pytest.raises(ValueError, match="finite positive"):
        split_corpus(documents, seed="bad-ratios", ratios=(1.0, 0.0, 0.0))


def test_three_groups_produce_one_group_per_split() -> None:
    split = split_corpus([_document(index) for index in range(3)], seed="minimum")

    assert len(split.train) == 1
    assert len(split.validation) == 1
    assert len(split.test) == 1


def test_empty_or_invalid_corpus_inputs_and_ratios_are_rejected() -> None:
    with pytest.raises(ValueError, match="documents must not be empty"):
        split_corpus([], seed="empty")

    with pytest.raises(TypeError, match="CorpusDocument instances"):
        split_corpus([object()], seed="invalid")  # type: ignore[list-item]

    documents = [_document(index) for index in range(3)]
    with pytest.raises(ValueError, match="seed must be a non-empty string"):
        split_corpus(documents, seed=1)  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="ratios must contain"):
        split_corpus(documents, seed="ratios", ratios=(0.5, 0.5))  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="finite positive"):
        split_corpus(documents, seed="ratios", ratios=(True, 0.5, 0.5))
    with pytest.raises(ValueError, match="finite positive"):
        split_corpus(documents, seed="ratios", ratios=(float("nan"), 0.5, 0.5))


def test_duplicate_ids_and_blank_seed_are_rejected() -> None:
    first = _document(1)
    duplicate_id = CorpusDocument(
        document_id=first.document_id,
        source_id="source-other",
        provenance_uri="https://example.org/other",
        licence_status="unknown",
        language="en",
        group_id="other-group",
        text="different text",
    )
    with pytest.raises(ValueError, match="document_id values must be unique"):
        split_corpus([first, duplicate_id], seed="ids")

    with pytest.raises(ValueError, match="seed must be a non-empty string"):
        split_corpus([_document(index) for index in range(3)], seed=" ")


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("document_id", ""),
        ("source_id", ""),
        ("provenance_uri", ""),
        ("licence_status", ""),
        ("language", ""),
        ("group_id", ""),
        ("text", "   "),
    ],
)
def test_document_requires_traceable_non_empty_fields(field: str, value: str) -> None:
    values = {
        "document_id": "doc",
        "source_id": "source",
        "provenance_uri": "https://example.org/doc",
        "licence_status": "unknown",
        "language": "en",
        "group_id": "group",
        "text": "content",
    }
    values[field] = value

    message = f"{field} must be a non-empty string|text must be a non-empty string"
    with pytest.raises(ValueError, match=message):
        CorpusDocument(**values)
