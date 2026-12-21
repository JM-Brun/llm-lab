"""Inspectable byte-level BPE training, serialization, and deterministic replay.

This educational profile starts from the 256 byte values and uses
Unicode-whitespace runs as explicit pre-tokenization boundaries. It does
not implement GPT-2's regex pre-tokenizer, byte-to-Unicode mapping, or
special-token conventions, and must not be used with GPT-2 checkpoints.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import Self

from llm_lab.build.corpus import CorpusSplit

_PRETOKENIZER_PROFILE = "unicode-whitespace-runs-v1"
_SCHEMA_VERSION = 1
_BYTE_VOCAB_SIZE = 256
_SEGMENT_PATTERN = re.compile(r"\s+|\S+")


def _merge_pair(sequence: list[int], pair: tuple[int, int], new_id: int) -> list[int]:
    """Merge non-overlapping occurrences of one pair, left to right."""
    merged: list[int] = []
    index = 0
    while index < len(sequence):
        if (
            index + 1 < len(sequence)
            and sequence[index] == pair[0]
            and sequence[index + 1] == pair[1]
        ):
            merged.append(new_id)
            index += 2
        else:
            merged.append(sequence[index])
            index += 1
    return merged


def _token_bytes(merges: tuple[tuple[int, int], ...]) -> tuple[bytes, ...]:
    vocabulary = [bytes((value,)) for value in range(_BYTE_VOCAB_SIZE)]
    for rank, (left_id, right_id) in enumerate(merges):
        new_id = _BYTE_VOCAB_SIZE + rank
        if left_id >= new_id or right_id >= new_id:
            raise ValueError("merge inputs must refer to previously defined token IDs")
        vocabulary.append(vocabulary[left_id] + vocabulary[right_id])
    return tuple(vocabulary)


@dataclass(frozen=True)
class ByteLevelBPE:
    """A frozen byte-level BPE vocabulary and ordered merge sequence.

    IDs 0..255 represent individual bytes. Merge IDs are assigned in
    training order starting at 256. The profile performs no normalization,
    splits text into maximal Unicode-whitespace/non-whitespace runs, and
    never merges across those boundaries. Special-token spellings are
    ordinary text; this first profile defines no special tokens.
    """

    merges: tuple[tuple[int, int], ...]
    pretokenizer_profile: str = _PRETOKENIZER_PROFILE

    def __post_init__(self) -> None:
        if self.pretokenizer_profile != _PRETOKENIZER_PROFILE:
            raise ValueError("unsupported pre-tokenization profile")
        seen: set[tuple[int, int]] = set()
        for rank, pair in enumerate(self.merges):
            if (
                len(pair) != 2
                or any(isinstance(value, bool) or not isinstance(value, int) for value in pair)
            ):
                raise ValueError("each merge must contain two integer token IDs")
            new_id = _BYTE_VOCAB_SIZE + rank
            if any(value < 0 or value >= new_id for value in pair):
                raise ValueError("merge inputs must refer to previously defined token IDs")
            if pair in seen:
                raise ValueError("merge pairs must be unique")
            seen.add(pair)

    @property
    def vocab_size(self) -> int:
        """Return the number of byte and learned merge tokens."""
        return _BYTE_VOCAB_SIZE + len(self.merges)

    def encode(self, text: str) -> list[int]:
        """Encode text using the frozen merge ranks."""
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        encoded: list[int] = []
        for segment in _SEGMENT_PATTERN.findall(text):
            sequence = list(segment.encode("utf-8"))
            for rank, pair in enumerate(self.merges):
                sequence = _merge_pair(sequence, pair, _BYTE_VOCAB_SIZE + rank)
            encoded.extend(sequence)
        return encoded

    def decode(self, token_ids: Iterable[int]) -> str:
        """Decode IDs by concatenating bytes; malformed UTF-8 uses replacement."""
        vocabulary = _token_bytes(self.merges)
        output = bytearray()
        for token_id in token_ids:
            if isinstance(token_id, bool) or not isinstance(token_id, int):
                raise ValueError("token IDs must be integers")
            if token_id < 0 or token_id >= len(vocabulary):
                raise ValueError(f"token ID must be in [0, {len(vocabulary)})")
            output.extend(vocabulary[token_id])
        return output.decode("utf-8", errors="replace")

    def to_dict(self) -> dict[str, object]:
        """Return the complete, text-free tokenizer artifact."""
        return {
            "schema_version": _SCHEMA_VERSION,
            "algorithm": "byte-level-bpe",
            "vocab_size": self.vocab_size,
            "base_vocabulary": "all-256-byte-values",
            "merges": [list(pair) for pair in self.merges],
            "pretokenizer_profile": self.pretokenizer_profile,
            "normalization": "none",
            "special_tokens": [],
            "special_token_policy": "none; literal spellings are ordinary text",
            "compatibility": (
                "educational byte-level BPE; not GPT-2/tiktoken compatible"
            ),
        }

    def save(self, path: str | Path) -> None:
        """Persist the tokenizer configuration and ordered merge ranks as JSON."""
        Path(path).write_text(
            json.dumps(self.to_dict(), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> Self:
        """Reconstruct a tokenizer from its serialized artifact."""
        if payload.get("schema_version") != _SCHEMA_VERSION:
            raise ValueError("unsupported tokenizer schema_version")
        if payload.get("algorithm") != "byte-level-bpe":
            raise ValueError("unsupported tokenizer algorithm")
        if payload.get("base_vocabulary") != "all-256-byte-values":
            raise ValueError("unsupported base vocabulary")
        if payload.get("normalization") != "none":
            raise ValueError("unsupported normalization policy")
        if payload.get("special_tokens") != []:
            raise ValueError("this profile does not define special tokens")
        if payload.get("special_token_policy") != "none; literal spellings are ordinary text":
            raise ValueError("unsupported special-token policy")
        raw_merges = payload.get("merges")
        if not isinstance(raw_merges, list):
            raise ValueError("merges must be a list")
        merges: list[tuple[int, int]] = []
        for pair in raw_merges:
            if (
                not isinstance(pair, list)
                or len(pair) != 2
                or any(isinstance(value, bool) or not isinstance(value, int) for value in pair)
            ):
                raise ValueError("each merge must contain two integer token IDs")
            merges.append((pair[0], pair[1]))
        tokenizer = cls(tuple(merges), str(payload.get("pretokenizer_profile", "")))
        if payload.get("vocab_size") != tokenizer.vocab_size:
            raise ValueError("serialized vocab_size does not match merge count")
        return tokenizer

    @classmethod
    def load(cls, path: str | Path) -> Self:
        """Load a tokenizer artifact written by :meth:`save`."""
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("tokenizer artifact must contain a JSON object")
        return cls.from_dict(payload)


def train_byte_level_bpe(
    texts: Iterable[str],
    *,
    vocab_size: int,
    min_frequency: int = 2,
) -> ByteLevelBPE:
    """Learn deterministic BPE merges from text in the supplied iterable.

    The caller is responsible for passing only the training partition.
    Pair frequencies are counted within pre-tokenized segments; ties are
    resolved by the lexicographic order of the pair's integer token IDs.
    """
    if isinstance(texts, str):
        raise TypeError("texts must be an iterable of strings, not one string")
    if isinstance(vocab_size, bool) or not isinstance(vocab_size, int) or vocab_size < 256:
        raise ValueError("vocab_size must be an integer greater than or equal to 256")
    if (
        isinstance(min_frequency, bool)
        or not isinstance(min_frequency, int)
        or min_frequency < 1
    ):
        raise ValueError("min_frequency must be a positive integer")

    sequences: list[list[int]] = []
    for text in texts:
        if not isinstance(text, str):
            raise TypeError("texts must contain only strings")
        sequences.extend(
            list(segment.encode("utf-8")) for segment in _SEGMENT_PATTERN.findall(text)
        )
    if not sequences:
        raise ValueError("training texts must contain at least one non-empty segment")

    merges: list[tuple[int, int]] = []
    while _BYTE_VOCAB_SIZE + len(merges) < vocab_size:
        pair_counts: Counter[tuple[int, int]] = Counter()
        for sequence in sequences:
            pair_counts.update(zip(sequence, sequence[1:]))
        if not pair_counts:
            break
        best_pair, frequency = min(
            pair_counts.items(),
            key=lambda item: (-item[1], item[0]),
        )
        if frequency < min_frequency:
            break
        new_id = _BYTE_VOCAB_SIZE + len(merges)
        sequences = [_merge_pair(sequence, best_pair, new_id) for sequence in sequences]
        merges.append(best_pair)

    return ByteLevelBPE(tuple(merges))



def train_byte_level_bpe_from_split(
    corpus_split: CorpusSplit,
    *,
    vocab_size: int,
    min_frequency: int = 2,
) -> ByteLevelBPE:
    """Train only from the training partition of a prepared corpus split.

    Validation and test documents are deliberately not read by this helper.
    """
    if not isinstance(corpus_split, CorpusSplit):
        raise TypeError("corpus_split must be a CorpusSplit")
    return train_byte_level_bpe(
        (document.text for document in corpus_split.train),
        vocab_size=vocab_size,
        min_frequency=min_frequency,
    )
