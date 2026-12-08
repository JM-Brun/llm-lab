#!/usr/bin/env python3
"""Verify every GPT-2 tokenizer token ID against a pinned tokenizer.json."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from llm_lab.foundations.tokenizer_validation import compare_gpt2_tokenizer_mapping


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--tokenizer-json",
        type=Path,
        required=True,
        help="tokenizer.json downloaded from the same pinned GPT-2 revision as the weights",
    )
    args = parser.parse_args()
    report = compare_gpt2_tokenizer_mapping(args.tokenizer_json)
    print(json.dumps(report.as_dict(), indent=2, sort_keys=True))  # noqa: T201


if __name__ == "__main__":
    main()
