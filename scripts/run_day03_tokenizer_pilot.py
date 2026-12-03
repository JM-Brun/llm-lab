#!/usr/bin/env python3
"""Run the Day 03 multilingual tokenizer pilot and write per-sample CSV rows."""

from __future__ import annotations

import argparse
import csv
import hashlib
from importlib.metadata import version
import json
import platform
import sys
import unicodedata
from pathlib import Path
from typing import Any

import tiktoken

ENCODINGS = ("gpt2", "cl100k_base", "o200k_base")
LANGUAGES = {"en", "fr", "es", "ja"}
CONTENT_TYPES = {"instruction", "explanation", "technical", "normalization_probe"}
FIELDS = (
    "sample_id",
    "alignment_group",
    "language",
    "script",
    "content_type",
    "normalization",
    "raw_sha256",
    "normalized_sha256",
    "raw_utf8_bytes",
    "normalized_utf8_bytes",
    "unicode_codepoints",
    "encoding",
    "token_id_space_size",
    "token_count",
    "tokens_per_byte",
    "bytes_per_token",
    "tokens_per_codepoint",
    "round_trip_exact",
    "python_version",
    "platform",
    "tiktoken_version",
)


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_corpus(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {error}") from error
            required = {
                "sample_id",
                "alignment_group",
                "language",
                "script",
                "content_type",
                "text",
            }
            if not isinstance(row, dict) or not required.issubset(row):
                raise ValueError(f"{path}:{line_number}: missing required fields")
            if not isinstance(row["text"], str) or not row["text"].strip():
                raise ValueError(f"{path}:{line_number}: text must be a non-empty string")
            if row["language"] not in LANGUAGES:
                raise ValueError(f"{path}:{line_number}: unexpected language")
            if row["content_type"] not in CONTENT_TYPES:
                raise ValueError(f"{path}:{line_number}: unexpected content type")
            rows.append(row)

    keys = [(row["sample_id"], row["language"]) for row in rows]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate (sample_id, language) entries")
    if len(rows) != len(LANGUAGES) * len(CONTENT_TYPES):
        raise ValueError("pilot corpus must contain exactly 16 sample-language rows")

    expected_groups = {f"{kind}-01" for kind in CONTENT_TYPES}
    if {row["alignment_group"] for row in rows} != expected_groups:
        raise ValueError("unexpected alignment groups")
    for group in expected_groups:
        members = [row for row in rows if row["alignment_group"] == group]
        if {row["language"] for row in members} != LANGUAGES:
            raise ValueError(f"{group}: expected one aligned sample per language")
    return sorted(rows, key=lambda row: (row["content_type"], row["language"]))


def run(corpus_path: Path, output_path: Path, normalization: str) -> None:
    corpus = load_corpus(corpus_path)
    encodings = {name: tiktoken.get_encoding(name) for name in ENCODINGS}
    tiktoken_version = version("tiktoken")
    output: list[dict[str, Any]] = []

    for sample in corpus:
        raw_text = sample["text"]
        normalized_text = unicodedata.normalize(normalization, raw_text)
        raw_bytes = len(raw_text.encode("utf-8"))
        normalized_bytes = len(normalized_text.encode("utf-8"))
        codepoints = len(normalized_text)

        if not normalized_text:
            raise ValueError(f"{sample['sample_id']}: normalized text is empty")
        if min(raw_bytes, normalized_bytes, codepoints) <= 0:
            raise ValueError(f"{sample['sample_id']}: invalid text denominator")

        for encoding_name, encoding in encodings.items():
            token_ids = encoding.encode(normalized_text, disallowed_special=())
            token_count = len(token_ids)
            if token_count <= 0:
                raise ValueError(f"{sample['sample_id']}/{encoding_name}: zero tokens")
            decoded = encoding.decode(token_ids)
            row = {
                **{
                    key: sample[key]
                    for key in (
                        "sample_id",
                        "alignment_group",
                        "language",
                        "script",
                        "content_type",
                    )
                },
                "normalization": normalization,
                "raw_sha256": sha256(raw_text),
                "normalized_sha256": sha256(normalized_text),
                "raw_utf8_bytes": raw_bytes,
                "normalized_utf8_bytes": normalized_bytes,
                "unicode_codepoints": codepoints,
                "encoding": encoding_name,
                "token_id_space_size": encoding.n_vocab,
                "token_count": token_count,
                "tokens_per_byte": token_count / normalized_bytes,
                "bytes_per_token": normalized_bytes / token_count,
                "tokens_per_codepoint": token_count / codepoints,
                "round_trip_exact": decoded == normalized_text,
                "python_version": sys.version.split()[0],
                "platform": platform.platform(),
                "tiktoken_version": tiktoken_version,
            }
            if not row["round_trip_exact"]:
                raise ValueError(f"{sample['sample_id']}/{encoding_name}: decode mismatch")
            output.append(row)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--corpus",
        type=Path,
        default=Path("data/experiments/day-03-tokenizer-pilot.jsonl"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/experiments/results/day-03-tokenizer-pilot-nfc.csv"),
    )
    parser.add_argument("--normalization", choices=("NFC", "NFKC"), default="NFC")
    args = parser.parse_args()
    run(args.corpus, args.output, args.normalization)


if __name__ == "__main__":
    main()
