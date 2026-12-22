"""Apply a frozen tokenizer to a prepared corpus without losing split boundaries.

The encoded representation is the hand-off from G1b to G2: it keeps each
document separate, preserves its train/validation/test assignment, and
records the corpus and tokenizer fingerprints used to produce token IDs.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass

from llm_lab.build.bpe import ByteLevelBPE
from llm_lab.build.corpus import CorpusDocument, CorpusSplit

_SCHEMA_VERSION = 1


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
        """Return a JSON-serializable token artifact without source text."""
        return {
            "schema_version": _SCHEMA_VERSION,
            "corpus_fingerprint_sha256": self.corpus_fingerprint_sha256,
            "tokenizer_fingerprint_sha256": self.tokenizer_fingerprint_sha256,
            "tokenizer_vocab_size": self.tokenizer_vocab_size,
            "partitions": {
                split_name: [asdict(document) for document in documents]
                for split_name, documents in (
                    ("train", self.train),
                    ("validation", self.validation),
                    ("test", self.test),
                )
            },
            "boundary_policy": (
                "documents remain separate; no cross-document concatenation or "
                "end-of-document token is introduced"
            ),
        }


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
