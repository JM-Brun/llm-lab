"""Traceable corpus records and deterministic group-aware held-out splits.

This module owns corpus identity, exact-duplicate accounting, and split
assignment. It does not parse source formats, normalize text, train a
tokenizer, or construct model training windows.
"""

from __future__ import annotations

import hashlib
import json
import math
from dataclasses import asdict, dataclass
from typing import Literal

SplitName = Literal["train", "validation", "test"]
_SPLIT_NAMES: tuple[SplitName, ...] = ("train", "validation", "test")
_DEFAULT_RATIOS = (0.8, 0.1, 0.1)


@dataclass(frozen=True)
class CorpusDocument:
    """One source-backed document eligible for corpus preparation.

    group_id identifies the unit that must remain in one partition:
    for example a source, document family, author, or time bucket. The
    provenance locator and licence status are retained in the manifest;
    this class does not decide whether a licence grants reuse permission.
    """

    document_id: str
    source_id: str
    provenance_uri: str
    licence_status: str
    language: str
    group_id: str
    text: str

    def __post_init__(self) -> None:
        for name in (
            "document_id",
            "source_id",
            "provenance_uri",
            "licence_status",
            "language",
            "group_id",
        ):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be a non-empty string")
        if not isinstance(self.text, str) or not self.text.strip():
            raise ValueError("text must be a non-empty string")


@dataclass(frozen=True)
class CorpusManifestRecord:
    """Text-free provenance and split record for one input document."""

    document_id: str
    source_id: str
    provenance_uri: str
    licence_status: str
    language: str
    group_id: str
    content_sha256: str
    split: SplitName | None
    duplicate_of: str | None


@dataclass(frozen=True)
class CorpusSplit:
    """Prepared documents plus a reproducible, text-free split manifest."""

    train: tuple[CorpusDocument, ...]
    validation: tuple[CorpusDocument, ...]
    test: tuple[CorpusDocument, ...]
    records: tuple[CorpusManifestRecord, ...]
    seed: str
    ratios: tuple[float, float, float]
    fingerprint_sha256: str

    def to_manifest(self) -> dict[str, object]:
        """Return JSON-serializable metadata without copying source text."""
        return {
            "schema_version": 1,
            "seed": self.seed,
            "ratios": dict(zip(_SPLIT_NAMES, self.ratios, strict=True)),
            "counts": {
                "input_documents": len(self.records),
                "unique_documents": len(self.train) + len(self.validation) + len(self.test),
                "duplicate_documents": sum(
                    record.duplicate_of is not None for record in self.records
                ),
                "train_documents": len(self.train),
                "validation_documents": len(self.validation),
                "test_documents": len(self.test),
                "train_groups": len({document.group_id for document in self.train}),
                "validation_groups": len({document.group_id for document in self.validation}),
                "test_groups": len({document.group_id for document in self.test}),
            },
            "fingerprint_sha256": self.fingerprint_sha256,
            "documents": [asdict(record) for record in self.records],
            "interpretation": {
                "deduplication": (
                    "Exact UTF-8 content hash; first document_id in lexical order is retained."
                ),
                "partitioning": "Whole group_id values are assigned to exactly one split.",
                "allocation_basis": "Ratios apply to group counts, not document counts; group sizes may differ.",
                "text_policy": "Source text is not copied into this manifest.",
                "licence_policy": (
                    "Licence status is recorded, not interpreted as permission to reuse."
                ),
            },
        }


def _validate_ratios(ratios: tuple[float, float, float]) -> tuple[float, float, float]:
    if len(ratios) != 3:
        raise ValueError("ratios must contain train, validation, and test values")
    values: list[float] = []
    for value in ratios:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("split ratios must be finite positive numbers")
        numeric = float(value)
        if not math.isfinite(numeric) or numeric <= 0:
            raise ValueError("split ratios must be finite positive numbers")
        values.append(numeric)
    normalized = tuple(values)
    if not math.isclose(sum(normalized), 1.0, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError("split ratios must sum to 1")
    return normalized  # type: ignore[return-value]


def _group_counts(group_count: int, ratios: tuple[float, float, float]) -> tuple[int, int, int]:
    """Use largest-remainder allocation, then enforce one group per split."""
    quotas = [group_count * ratio for ratio in ratios]
    counts = [math.floor(quota) for quota in quotas]
    remainder = group_count - sum(counts)
    order = sorted(
        range(len(_SPLIT_NAMES)),
        key=lambda index: (quotas[index] - counts[index], -index),
        reverse=True,
    )
    for index in order[:remainder]:
        counts[index] += 1

    for empty_index, count in enumerate(counts):
        if count:
            continue
        donor_index = max(
            (index for index, value in enumerate(counts) if value > 1),
            key=lambda index: counts[index],
        )
        counts[donor_index] -= 1
        counts[empty_index] = 1
    return tuple(counts)  # type: ignore[return-value]


def split_corpus(
    documents: list[CorpusDocument] | tuple[CorpusDocument, ...],
    *,
    seed: str,
    ratios: tuple[float, float, float] = _DEFAULT_RATIOS,
) -> CorpusSplit:
    """Deduplicate exact texts and assign whole groups to deterministic splits.

    Documents are first sorted by document_id. For exact duplicate UTF-8
    content, the lexically first ID is retained and later records are kept in
    the manifest with duplicate_of set. Unique groups are ordered by a
    SHA-256 digest of seed and group_id before proportional assignment.
    At least three distinct groups are required so train, validation, and test
    are all represented.
    """
    if not isinstance(seed, str) or not seed.strip():
        raise ValueError("seed must be a non-empty string")
    split_ratios = _validate_ratios(ratios)
    if not documents:
        raise ValueError("documents must not be empty")
    if any(not isinstance(document, CorpusDocument) for document in documents):
        raise TypeError("documents must contain CorpusDocument instances")

    ordered = sorted(documents, key=lambda document: document.document_id)
    document_ids = [document.document_id for document in ordered]
    if len(document_ids) != len(set(document_ids)):
        raise ValueError("document_id values must be unique")

    unique_documents: list[CorpusDocument] = []
    duplicate_targets: dict[str, str] = {}
    content_hashes: dict[str, str] = {}
    seen_content: dict[str, str] = {}
    for document in ordered:
        digest = hashlib.sha256(document.text.encode("utf-8")).hexdigest()
        content_hashes[document.document_id] = digest
        canonical_id = seen_content.get(digest)
        if canonical_id is None:
            seen_content[digest] = document.document_id
            unique_documents.append(document)
        else:
            duplicate_targets[document.document_id] = canonical_id

    groups = sorted({document.group_id for document in unique_documents})
    if len(groups) < len(_SPLIT_NAMES):
        raise ValueError("at least three distinct groups are required for train/validation/test")

    group_order = sorted(
        groups,
        key=lambda group_id: hashlib.sha256(f"{seed}\0{group_id}".encode("utf-8")).digest(),
    )
    group_counts = _group_counts(len(group_order), split_ratios)
    group_splits: dict[str, SplitName] = {}
    cursor = 0
    for split_name, count in zip(_SPLIT_NAMES, group_counts, strict=True):
        for group_id in group_order[cursor : cursor + count]:
            group_splits[group_id] = split_name
        cursor += count

    split_documents: dict[SplitName, list[CorpusDocument]] = {
        split_name: [] for split_name in _SPLIT_NAMES
    }
    for document in unique_documents:
        split_documents[group_splits[document.group_id]].append(document)

    records = tuple(
        CorpusManifestRecord(
            document_id=document.document_id,
            source_id=document.source_id,
            provenance_uri=document.provenance_uri,
            licence_status=document.licence_status,
            language=document.language,
            group_id=document.group_id,
            content_sha256=content_hashes[document.document_id],
            split=group_splits.get(document.group_id)
            if document.document_id not in duplicate_targets
            else None,
            duplicate_of=duplicate_targets.get(document.document_id),
        )
        for document in ordered
    )
    fingerprint_payload = json.dumps(
        {
            "seed": seed,
            "ratios": split_ratios,
            "documents": [asdict(record) for record in records],
        },
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    fingerprint = hashlib.sha256(fingerprint_payload).hexdigest()

    return CorpusSplit(
        train=tuple(split_documents["train"]),
        validation=tuple(split_documents["validation"]),
        test=tuple(split_documents["test"]),
        records=records,
        seed=seed,
        ratios=split_ratios,
        fingerprint_sha256=fingerprint,
    )
