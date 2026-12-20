"""A small, deterministic byte-level BPE trainer for the Build learning path.

This is an educational tokenizer profile, not a GPT-2/tiktoken-compatible
implementation. It uses a deliberately simple whitespace-preserving
pre-tokenizer and does not recognize special tokens.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

_PRETOKENIZER = re.compile(r"\\s+|[^\\s]+")
_FORMAT_VERSION = 1
_PRETOKENIZATION_PROFILE = "whitespace-runs-v1"


class ByteLevelBPE:
    """Train, serialize, replay and inspect a byte-level BPE vocabulary.

    IDs 0–255 are the individual byte values. Each learned merge appends one
    new token. Training is deterministic: the most frequent adjacent pair
    wins, with a lexicographic byte-pair tie-break. Merges never cross the
    whitespace/non-whitespace boundaries defined by this profile.
    """

    def __init__(self, merges: Sequence[tuple[bytes, bytes]] = ()) -> None:
        self.merges = tuple(merges)
        vocabulary = {bytes((value,)): value for value in range(256)}
        seen_pairs: set[tuple[bytes, bytes]] = set()

        for rank, pair in enumerate(self.merges, start=256):
            if (
                not isinstance(pair, tuple)
                or len(pair) != 2
                or not all(isinstance(part, bytes) and part for part in pair)
            ):
                raise ValueError("each merge must be a pair of non-empty byte strings")
            left, right = pair
            if left not in vocabulary or right not in vocabulary:
                raise ValueError("each merge must combine symbols already in the vocabulary")
            if pair in seen_pairs:
                raise ValueError("merge pairs must be unique")
            merged = left + right
            if merged in vocabulary:
                raise ValueError("a merge must create a new byte-string token")
            seen_pairs.add(pair)
            vocabulary[merged] = rank

        self._vocabulary = vocabulary
        self._merge_ranks = {pair: rank for rank, pair in enumerate(self.merges)}

    @classmethod
    def train(
        cls,
        training_texts: Iterable[str],
        *,
        vocab_size: int = 300,
    ) -> ByteLevelBPE:
        """Learn merges from training text only; callers own data splitting."""
        if isinstance(vocab_size, bool) or not isinstance(vocab_size, int):
            raise TypeError("vocab_size must be an integer")
        if vocab_size < 256:
            raise ValueError("vocab_size must be at least 256 for byte coverage")

        sequences: list[list[bytes]] = []
        for text in training_texts:
            if not isinstance(text, str):
                raise TypeError("training_texts must contain only strings")
            sequences.extend(
                [[bytes((value,)) for value in piece.encode("utf-8")] for piece in _PRETOKENIZER.findall(text)]
            )

        merges: list[tuple[bytes, bytes]] = []
        vocabulary = {bytes((value,)) for value in range(256)}

        while len(vocabulary) < vocab_size:
            frequencies: Counter[tuple[bytes, bytes]] = Counter()
            for sequence in sequences:
                frequencies.update(zip(sequence, sequence[1:]))

            candidates = [
                pair for pair in frequencies
                if pair[0] + pair[1] not in vocabulary
            ]
            if not candidates:
                break

            best_pair = min(candidates, key=lambda pair: (-frequencies[pair], pair))
            left, right = best_pair
            merged = left + right
            merges.append(best_pair)
            vocabulary.add(merged)

            updated: list[list[bytes]] = []
            for sequence in sequences:
                result: list[bytes] = []
                index = 0
                while index < len(sequence):
                    if (
                        index + 1 < len(sequence)
                        and sequence[index] == left
                        and sequence[index + 1] == right
                    ):
                        result.append(merged)
                        index += 2
                    else:
                        result.append(sequence[index])
                        index += 1
                updated.append(result)
            sequences = updated

        return cls(merges)

    @property
    def vocab_size(self) -> int:
        """Number of byte tokens plus learned merge tokens."""
        return len(self._vocabulary)

    @property
    def vocabulary(self) -> dict[bytes, int]:
        """Return a copy of the token-bytes to ID mapping."""
        return self._vocabulary.copy()

    def encode(self, text: str) -> list[int]:
        """Encode text using the stored merge order and fixed pre-tokenizer."""
        if not isinstance(text, str):
            raise TypeError("text must be a string")

        token_ids: list[int] = []
        for piece in _PRETOKENIZER.findall(text):
            sequence = [bytes((value,)) for value in piece.encode("utf-8")]
            for left, right in self.merges:
                merged = left + right
                result: list[bytes] = []
                index = 0
                while index < len(sequence):
                    if (
                        index + 1 < len(sequence)
                        and sequence[index] == left
                        and sequence[index + 1] == right
                    ):
                        result.append(merged)
                        index += 2
                    else:
                        result.append(sequence[index])
                        index += 1
                sequence = result
            token_ids.extend(self._vocabulary[token] for token in sequence)
        return token_ids

    def decode(self, token_ids: Iterable[int]) -> str:
        """Decode IDs by concatenating bytes, replacing invalid UTF-8 sequences."""
        try:
            ids = list(token_ids)
        except TypeError as exc:
            raise TypeError("token_ids must be an iterable of integers") from exc

        output = bytearray()
        for token_id in ids:
            if isinstance(token_id, bool) or not isinstance(token_id, int):
                raise TypeError("token_ids must contain integers")
            if token_id < 0 or token_id >= self.vocab_size:
                raise ValueError(f"token IDs must be in [0, {self.vocab_size})")
            token = next(
                token_bytes
                for token_bytes, candidate_id in self._vocabulary.items()
                if candidate_id == token_id
            )
            output.extend(token)
        return output.decode("utf-8", errors="replace")

    def to_dict(self) -> dict[str, Any]:
        """Return the versioned, JSON-compatible tokenizer specification."""
        return {
            "format_version": _FORMAT_VERSION,
            "pre_tokenization": _PRETOKENIZATION_PROFILE,
            "normalization": "none",
            "special_tokens": [],
            "base_vocabulary": "all-256-byte-values",
            "merges": [[left.hex(), right.hex()] for left, right in self.merges],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ByteLevelBPE:
        """Reconstruct a tokenizer from its versioned serialized specification."""
        if data.get("format_version") != _FORMAT_VERSION:
            raise ValueError("unsupported tokenizer format_version")
        if data.get("pre_tokenization") != _PRETOKENIZATION_PROFILE:
            raise ValueError("unsupported pre-tokenization profile")
        if data.get("normalization") != "none":
            raise ValueError("unsupported normalization policy")
        if data.get("special_tokens") != []:
            raise ValueError("this tokenizer profile does not support special tokens")
        if data.get("base_vocabulary") != "all-256-byte-values":
            raise ValueError("unsupported base vocabulary")
        raw_merges = data.get("merges")
        if not isinstance(raw_merges, list):
            raise ValueError("merges must be a list")
        try:
            merges = [(bytes.fromhex(pair[0]), bytes.fromhex(pair[1])) for pair in raw_merges]
        except (TypeError, ValueError, IndexError) as exc:
            raise ValueError("merges must contain pairs of hexadecimal byte strings") from exc
        if any(not isinstance(pair, list) or len(pair) != 2 for pair in raw_merges):
            raise ValueError("merges must contain pairs of hexadecimal byte strings")
        return cls(merges)

    def save(self, path: str | Path) -> None:
        """Write the tokenizer specification as UTF-8 JSON."""
        Path(path).write_text(
            json.dumps(self.to_dict(), ensure_ascii=False, indent=2) + "\\n",
            encoding="utf-8",
        )

    @classmethod
    def load(cls, path: str | Path) -> ByteLevelBPE:
        """Load a tokenizer specification written by :meth:`save`."""
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("tokenizer file must contain a JSON object")
        return cls.from_dict(data)
