"""Apply and persist a frozen tokenizer over a prepared corpus split.

The encoded representation is the hand-off from G1b to G2: it keeps each
document separate, preserves its train/validation/test assignment, and
records the corpus and tokenizer fingerprints used to produce token IDs.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Self

from llm_lab.build.bpe import ByteLevelBPE
from llm_lab.build.corpus import CorpusDocument, CorpusSplit

_SCHEMA_VERSION = 1
_BOUNDARY_POLICY = (
    "documents remain separate; no cross-document concatenation or "
    "end-of-document token is introduced"
)
_FINGERPRINT_PATTERN = re.compile(r"[0-9a-f]{64}")


@dataclass(frozen=True)
class EncodedDocument:
    """One document encoded independently with a frozen tokenizer."""

    document_id: str
    source_id: str
    group_id: str
    token_ids: tuple[int, ...]


@dataclass(frozen=True)
class EncodedCorpusSplit:
    """Encoded partitions and the identities of the inputs used to create them.

    Documents remain separate: consumers must choose explicitly whether and
    how to concatenate, pack, or window them. This prevents accidental
    cross-document next-token targets in the G2 training-example step.
    """

    train: tuple[EncodedDocument, ...]
    validation: tuple[EncodedDocument, ...]
    test: tuple[EncodedDocument, ...]
    corpus_fingerprint_sha256: str
    tokenizer_fingerprint_sha256: str
    tokenizer_vocab_size: int

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-compatible token artifact without source text."""
        return {
            "schema_version": _SCHEMA_VERSION,
            "corpus_fingerprint_sha256": self.corpus_fingerprint_sha256,
            "tokenizer_fingerprint_sha256": self.tokenizer_fingerprint_sha256,
            "tokenizer_vocab_size": self.tokenizer_vocab_size,
            "partitions": {
                split_name: [
                    {
                        "document_id": document.document_id,
                        "source_id": document.source_id,
                        "group_id": document.group_id,
                        "token_ids": list(document.token_ids),
                    }
                    for document in documents
                ]
                for split_name, documents in (
                    ("train", self.train),
                    ("validation", self.validation),
                    ("test", self.test),
                )
            },
            "boundary_policy": _BOUNDARY_POLICY,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> Self:
        """Validate and reconstruct a token artifact from decoded JSON data."""
        if not isinstance(payload, dict):
            raise ValueError("encoded corpus artifact must be a JSON object")
        if payload.get("schema_version") != _SCHEMA_VERSION:
            raise ValueError("unsupported encoded corpus schema_version")

        corpus_fingerprint = payload.get("corpus_fingerprint_sha256")
        tokenizer_fingerprint = payload.get("tokenizer_fingerprint_sha256")
        if (
            not isinstance(corpus_fingerprint, str)
            or _FINGERPRINT_PATTERN.fullmatch(corpus_fingerprint) is None
        ):
            raise ValueError(
                "corpus_fingerprint_sha256 must be a lowercase SHA-256 hex digest"
            )
        if (
            not isinstance(tokenizer_fingerprint, str)
            or _FINGERPRINT_PATTERN.fullmatch(tokenizer_fingerprint) is None
        ):
            raise ValueError(
                "tokenizer_fingerprint_sha256 must be a lowercase SHA-256 hex digest"
            )

        vocab_size = payload.get("tokenizer_vocab_size")
        if (
            isinstance(vocab_size, bool)
            or not isinstance(vocab_size, int)
            or vocab_size < 256
        ):
            raise ValueError("tokenizer_vocab_size must be an integer of at least 256")

        if payload.get("boundary_policy") != _BOUNDARY_POLICY:
            raise ValueError("unsupported document boundary policy")

        partitions = payload.get("partitions")
        if not isinstance(partitions, dict) or set(partitions) != {
            "train",
            "validation",
            "test",
        }:
            raise ValueError("partitions must contain train, validation, and test")

        decoded: dict[str, tuple[EncodedDocument, ...]] = {}
        seen_document_ids: set[str] = set()
        group_splits: dict[str, str] = {}
        for split_name in ("train", "validation", "test"):
            raw_documents = partitions[split_name]
            if not isinstance(raw_documents, list):
                raise ValueError(f"{split_name} partition must be a list")
            documents: list[EncodedDocument] = []
            for raw_document in raw_documents:
                if not isinstance(raw_document, dict) or set(raw_document) != {
                    "document_id",
                    "source_id",
                    "group_id",
                    "token_ids",
                }:
                    raise ValueError("each encoded document must have the exact schema fields")

                identifiers: dict[str, str] = {}
                for field in ("document_id", "source_id", "group_id"):
                    value = raw_document[field]
                    if not isinstance(value, str) or not value.strip():
                        raise ValueError(f"{field} must be a non-empty string")
                    identifiers[field] = value

                document_id = identifiers["document_id"]
                if document_id in seen_document_ids:
                    raise ValueError("document_id values must be unique across partitions")
                seen_document_ids.add(document_id)

                group_id = identifiers["group_id"]
                assigned_split = group_splits.setdefault(group_id, split_name)
                if assigned_split != split_name:
                    raise ValueError("group_id values must not cross corpus partitions")

                raw_token_ids = raw_document["token_ids"]
                if not isinstance(raw_token_ids, list):
                    raise ValueError("token_ids must be a list")
                token_ids: list[int] = []
                for token_id in raw_token_ids:
                    if (
                        isinstance(token_id, bool)
                        or not isinstance(token_id, int)
                        or token_id < 0
                        or token_id >= vocab_size
                    ):
                        raise ValueError("token_ids must be integers within the tokenizer vocabulary")
                    token_ids.append(token_id)

                documents.append(
                    EncodedDocument(
                        document_id=document_id,
                        source_id=identifiers["source_id"],
                        group_id=identifiers["group_id"],
                        token_ids=tuple(token_ids),
                    )
                )
            decoded[split_name] = tuple(documents)

        return cls(
            train=decoded["train"],
            validation=decoded["validation"],
            test=decoded["test"],
            corpus_fingerprint_sha256=corpus_fingerprint,
            tokenizer_fingerprint_sha256=tokenizer_fingerprint,
            tokenizer_vocab_size=vocab_size,
        )

    def save(self, path: str | Path) -> None:
        """Validate and persist the encoded artifact as UTF-8 JSON."""
        validated = self.from_dict(self.to_dict())
        Path(path).write_text(
            json.dumps(validated.to_dict(), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    @classmethod
    def load(cls, path: str | Path) -> Self:
        """Load and validate an encoded artifact from UTF-8 JSON."""
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("encoded corpus artifact must contain a JSON object")
        return cls.from_dict(payload)


def _tokenizer_fingerprint(tokenizer: ByteLevelBPE) -> str:
    payload = json.dumps(
        tokenizer.to_dict(),
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _encode_documents(
    documents: tuple[CorpusDocument, ...],
    tokenizer: ByteLevelBPE,
) -> tuple[EncodedDocument, ...]:
    return tuple(
        EncodedDocument(
            document_id=document.document_id,
            source_id=document.source_id,
            group_id=document.group_id,
            token_ids=tuple(tokenizer.encode(document.text)),
        )
        for document in documents
    )


def encode_corpus_split(
    corpus_split: CorpusSplit,
    tokenizer: ByteLevelBPE,
) -> EncodedCorpusSplit:
    """Encode all partitions with one frozen tokenizer, without fitting it.

    Tokenizer training remains a separate operation and must use only the
    training partition. This function applies the resulting frozen tokenizer
    to train, validation, and test. Each document is encoded independently;
    the function never concatenates document token streams.
    """
    if not isinstance(corpus_split, CorpusSplit):
        raise TypeError("corpus_split must be a CorpusSplit")
    if not isinstance(tokenizer, ByteLevelBPE):
        raise TypeError("tokenizer must be a ByteLevelBPE instance")

    return EncodedCorpusSplit(
        train=_encode_documents(corpus_split.train, tokenizer),
        validation=_encode_documents(corpus_split.validation, tokenizer),
        test=_encode_documents(corpus_split.test, tokenizer),
        corpus_fingerprint_sha256=corpus_split.fingerprint_sha256,
        tokenizer_fingerprint_sha256=_tokenizer_fingerprint(tokenizer),
        tokenizer_vocab_size=tokenizer.vocab_size,
    )
