"""A small, deterministic byte-level BPE trainer for the Build learning path.

This educational profile deliberately uses Unicode whitespace/non-whitespace
runs as pre-tokenization boundaries. It is not GPT-2/tiktoken compatible.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from collections.abc import Collection, Iterable, Sequence
from pathlib import Path
from typing import Any

_PRETOKENIZER = re.compile(r"\s+|\S+", flags=re.UNICODE)
_FORMAT_VERSION = 1
_PROFILE = "unicode-whitespace-runs-v1"


def _segments(text: str) -> list[str]:
    """Split text into whitespace and non-whitespace runs without normalization."""
    return _PRETOKENIZER.findall(text)


def _merge_pair(sequence: list[bytes], pair: tuple[bytes, bytes]) -> list[bytes]:
    """Replace non-overlapping occurrences of pair, scanning left to right."""
    merged: list[bytes] = []
    index = 0
    while index < len(sequence):
        if (
            index + 1 < len(sequence)
            and sequence[index] == pair[0]
            and sequence[index + 1] == pair[1]
        ):
            merged.append(pair[0] + pair[1])
            index += 2
        else:
            merged.append(sequence[index])
            index += 1
    return merged


def _count_pairs(sequences: list[list[bytes]]) -> Counter[tuple[bytes, bytes]]:
    counts: Counter[tuple[bytes, bytes]] = Counter()
    for sequence in sequences:
        counts.update(zip(sequence, sequence[1:]))
    return counts


class ByteLevelBPETokenizer:
    """Train, serialize, replay and decode one explicitly scoped byte-level BPE.

    The initial vocabulary is the 256 single-byte values. Ordinary text is
    split into Unicode whitespace/non-whitespace runs; merges never cross
    those boundaries. No Unicode normalization is applied.

    Special tokens are optional, are assigned IDs after learned merges, and
    are recognized only when explicitly allowed by encode().
    """

    def __init__(
        self,
        merges: Sequence[tuple[bytes, bytes]],
        special_tokens: Sequence[str] = (),
    ) -> None:
        normalized_merges: list[tuple[bytes, bytes]] = []
        for merge in merges:
            if (
                not isinstance(merge, (tuple, list))
                or len(merge) != 2
                or not all(isinstance(symbol, bytes) and symbol for symbol in merge)
            ):
                raise ValueError("each merge must contain two non-empty byte symbols")
            normalized_merges.append((merge[0], merge[1]))
        self.merges = tuple(normalized_merges)

        if (
            isinstance(special_tokens, str)
            or not isinstance(special_tokens, Sequence)
            or not all(isinstance(token, str) and token for token in special_tokens)
        ):
            raise ValueError("special token spellings must be non-empty strings")
        self.special_tokens = tuple(special_tokens)
        if len(set(self.special_tokens)) != len(self.special_tokens):
            raise ValueError("special token spellings must be unique")

        vocabulary = [bytes([value]) for value in range(256)]
        known = set(vocabulary)
        for left, right in self.merges:
            if left not in known or right not in known:
                raise ValueError("each merge must refer to symbols already in the vocabulary")
            merged = left + right
            if merged in known:
                raise ValueError("a merge must create a new vocabulary symbol")
            vocabulary.append(merged)
            known.add(merged)

        self.vocabulary = tuple(vocabulary)
        self._token_to_id = {token: index for index, token in enumerate(vocabulary)}
        self._special_to_id = {
            token: len(vocabulary) + index
            for index, token in enumerate(self.special_tokens)
        }
        self.vocab_size = len(vocabulary) + len(self.special_tokens)

    @classmethod
    def train(
        cls,
        corpus: Iterable[str],
        *,
        max_vocab_size: int = 512,
        min_frequency: int = 2,
        special_tokens: Sequence[str] = (),
    ) -> ByteLevelBPETokenizer:
        """Learn merges from supplied training texts only.

        max_vocab_size counts the 256 byte symbols plus learned merges;
        special tokens are additional reserved IDs. Callers must pass only
        the training partition, never validation/test text. A corpus
        containing a reserved special-token spelling is rejected. Pair ties
        are broken lexicographically by left then right byte sequence.
        """
        if isinstance(max_vocab_size, bool) or not isinstance(max_vocab_size, int):
            raise ValueError("max_vocab_size must be an integer >= 256")
        if max_vocab_size < 256:
            raise ValueError("max_vocab_size must be an integer >= 256")
        if isinstance(min_frequency, bool) or not isinstance(min_frequency, int):
            raise ValueError("min_frequency must be a positive integer")
        if min_frequency < 1:
            raise ValueError("min_frequency must be a positive integer")

        if isinstance(corpus, str):
            raise TypeError("corpus must be an iterable of documents, not one string")
        texts = list(corpus)
        if any(not isinstance(text, str) for text in texts):
            raise TypeError("corpus must contain only strings")
        if (
            isinstance(special_tokens, str)
            or not isinstance(special_tokens, Sequence)
            or not all(isinstance(token, str) and token for token in special_tokens)
        ):
            raise ValueError("special token spellings must be non-empty strings")
        if len(set(special_tokens)) != len(special_tokens):
            raise ValueError("special token spellings must be unique")
        if any(token in text for text in texts for token in special_tokens):
            raise ValueError(
                "training corpus contains a reserved special-token spelling; "
                "remove or escape it before training"
            )

        sequences = [
            [bytes([value]) for value in segment.encode("utf-8")]
            for text in texts
            for segment in _segments(text)
        ]
        merges: list[tuple[bytes, bytes]] = []

        while len(merges) + 256 < max_vocab_size:
            counts = _count_pairs(sequences)
            if not counts:
                break
            best_frequency = max(counts.values())
            if best_frequency < min_frequency:
                break
            best_pair = min(
                (pair for pair, count in counts.items() if count == best_frequency),
                key=lambda pair: (pair[0], pair[1]),
            )
            merges.append(best_pair)
            sequences = [_merge_pair(sequence, best_pair) for sequence in sequences]

        return cls(merges, special_tokens)

    def _encode_ordinary(self, text: str) -> list[int]:
        token_ids: list[int] = []
        for segment in _segments(text):
            symbols = [bytes([value]) for value in segment.encode("utf-8")]
            for pair in self.merges:
                symbols = _merge_pair(symbols, pair)
            token_ids.extend(self._token_to_id[symbol] for symbol in symbols)
        return token_ids

    def encode(
        self,
        text: str,
        *,
        allowed_special: Collection[str] = (),
    ) -> list[int]:
        """Encode text; registered special tokens require explicit permission."""
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if isinstance(allowed_special, str):
            raise ValueError("allowed_special must be a collection of token strings")
        try:
            allowed = set(allowed_special)
        except TypeError as exc:
            raise ValueError(
                "allowed_special must be a collection of token strings"
            ) from exc
        if not all(isinstance(token, str) for token in allowed):
            raise ValueError("allowed_special must contain only strings")
        unknown = allowed.difference(self._special_to_id)
        if unknown:
            raise ValueError(f"unknown special token(s): {sorted(unknown)}")

        if not self.special_tokens:
            return self._encode_ordinary(text)

        ordered_tokens = sorted(
            self.special_tokens, key=lambda value: (-len(value), value)
        )
        pattern = re.compile("(" + "|".join(re.escape(token) for token in ordered_tokens) + ")")
        pieces = pattern.split(text)
        token_ids: list[int] = []
        for piece in pieces:
            if piece in self._special_to_id:
                if piece not in allowed:
                    raise ValueError(f"disallowed special token: {piece}")
                token_ids.append(self._special_to_id[piece])
            else:
                token_ids.extend(self._encode_ordinary(piece))
        return token_ids

    def decode(self, token_ids: Sequence[int]) -> str:
        """Decode IDs; invalid UTF-8 byte sequences use replacement characters."""
        output: list[str] = []
        pending_bytes = bytearray()

        def flush_bytes() -> None:
            if pending_bytes:
                output.append(pending_bytes.decode("utf-8", errors="replace"))
                pending_bytes.clear()

        for token_id in token_ids:
            if isinstance(token_id, bool) or not isinstance(token_id, int):
                raise ValueError("token IDs must be integers")
            if token_id < 0 or token_id >= self.vocab_size:
                raise ValueError(
                    f"token ID {token_id} is outside [0, {self.vocab_size})"
                )
            if token_id < len(self.vocabulary):
                pending_bytes.extend(self.vocabulary[token_id])
            else:
                flush_bytes()
                output.append(self.special_tokens[token_id - len(self.vocabulary)])
        flush_bytes()
        return "".join(output)

    def save(self, path: str | Path) -> None:
        """Write a versioned JSON artifact; merge symbols are stored as hex bytes."""
        payload: dict[str, Any] = {
            "format_version": _FORMAT_VERSION,
            "pre_tokenization_profile": _PROFILE,
            "normalization_policy": "none",
            "base_vocabulary": "all-256-byte-values",
            "merges": [[left.hex(), right.hex()] for left, right in self.merges],
            "special_tokens": list(self.special_tokens),
        }
        Path(path).write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    @classmethod
    def load(cls, path: str | Path) -> ByteLevelBPETokenizer:
        """Load an artifact only when its byte and segmentation profile is known."""
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("invalid tokenizer artifact")
        format_version = payload.get("format_version")
        if (
            isinstance(format_version, bool)
            or not isinstance(format_version, int)
            or format_version != _FORMAT_VERSION
        ):
            raise ValueError("unsupported tokenizer artifact format version")
        if payload.get("pre_tokenization_profile") != _PROFILE:
            raise ValueError("unsupported pre-tokenization profile")
        if payload.get("normalization_policy") != "none":
            raise ValueError("unsupported normalization policy")
        if payload.get("base_vocabulary") != "all-256-byte-values":
            raise ValueError("unsupported base vocabulary")
        try:
            merges = [
                (bytes.fromhex(left), bytes.fromhex(right))
                for left, right in payload["merges"]
            ]
            special_tokens = payload["special_tokens"]
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError("invalid tokenizer artifact") from exc
        return cls(merges, special_tokens)
