"""Optional tiktoken adapter for the reference GPT text-input boundary.

The NumPy model consumes integer IDs. This module supplies the preceding
text/token boundary without making tiktoken a mandatory package dependency.
"""

from collections.abc import Collection
from importlib import import_module
from importlib.metadata import version
from typing import Any, cast

import numpy as np
from numpy.typing import NDArray

from llm_lab.foundations.gpt_config import GPTConfig

IntArray = NDArray[np.int64]


class TiktokenTokenizer:
    """Encode and decode text with one explicitly selected tiktoken encoding.

    Special-token spellings in ordinary input text are rejected by default.
    A caller may allow specific known special tokens for an individual
    encode call. The adapter exposes the encoding and package version so
    the choice can be recorded alongside a model or checkpoint.

    Matching vocabulary sizes are necessary for passing IDs to a GPT model,
    but are not sufficient to prove that two tokenizers assign the same IDs.
    A checkpoint must use the same tokenizer mapping, not merely the same
    vocabulary size.
    """

    def __init__(self, encoding_name: str = "gpt2") -> None:
        if not isinstance(encoding_name, str) or not encoding_name.strip():
            raise ValueError("encoding_name must be a non-empty string")

        try:
            tiktoken: Any = import_module("tiktoken")
        except ModuleNotFoundError as exc:
            if exc.name != "tiktoken":
                raise
            raise ImportError(
                "TiktokenTokenizer requires the optional tiktoken package. "
                "Install it with: pip install -r docs/requirements-tokenizer-example.txt"
            ) from exc

        try:
            self._encoding: Any = tiktoken.get_encoding(encoding_name)
        except (KeyError, ValueError) as exc:
            raise ValueError(f"Unknown tiktoken encoding: {encoding_name!r}") from exc

        self.encoding_name = encoding_name
        self.package_version = version("tiktoken")
        self.vocab_size = int(self._encoding.n_vocab)

    def encode(
        self,
        text: str,
        *,
        allowed_special: Collection[str] = (),
    ) -> IntArray:
        """Return a one-dimensional int64 token-ID array.

        Special-token spellings are disallowed unless explicitly named in
        allowed_special. This avoids silently interpreting ordinary user
        text as control tokens such as GPT-2's end-of-text marker.
        """
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if isinstance(allowed_special, str):
            raise ValueError("allowed_special must be a collection of token strings")

        try:
            allowed = set(allowed_special)
        except TypeError as exc:
            raise ValueError("allowed_special must be a collection of token strings") from exc

        if not all(isinstance(token, str) for token in allowed):
            raise ValueError("allowed_special must contain only strings")

        unknown = allowed.difference(self._encoding.special_tokens_set)
        if unknown:
            raise ValueError(
                f"Unknown special token(s) for {self.encoding_name}: {sorted(unknown)}"
            )

        token_ids = self._encoding.encode(
            text,
            allowed_special=allowed,
            disallowed_special="all",
        )
        return np.asarray(token_ids, dtype=np.int64)

    def decode(self, token_ids: NDArray[np.integer] | list[int]) -> str:
        """Decode a one-dimensional sequence of IDs into text.

        As in tiktoken, byte sequences that are not valid UTF-8 are decoded
        with replacement characters. This is expected for arbitrary token
        sequences; round-trip equality is guaranteed for text encoded by the
        same encoding, not for every possible sequence of token IDs.
        """
        ids = np.asarray(token_ids)
        if ids.ndim != 1:
            raise ValueError("token_ids must be a one-dimensional sequence")
        if not np.issubdtype(ids.dtype, np.integer):
            raise ValueError("token_ids must contain integer values")
        if np.any(ids < 0) or np.any(ids >= self.vocab_size):
            raise ValueError(f"token ids must be in [0, {self.vocab_size})")
        return cast(str, self._encoding.decode(ids.astype(np.int64, copy=False).tolist()))

    def assert_compatible(self, config: GPTConfig) -> None:
        """Raise when the tokenizer ID space and model output vocabulary differ.

        This is a dimensional compatibility check only. Equal vocabulary
        sizes do not prove that the model learned embeddings for this
        tokenizer token-to-ID mapping.
        """
        if self.vocab_size != config.vocab_size:
            raise ValueError(
                f"Tokenizer {self.encoding_name!r} has vocabulary size "
                f"{self.vocab_size}, but the model expects {config.vocab_size}. "
                "Token IDs cannot be passed to this model."
            )
