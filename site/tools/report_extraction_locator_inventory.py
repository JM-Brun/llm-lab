#!/usr/bin/env python3
"""Inventory extraction locator shapes without imposing new validation rules."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import yaml
from strict_yaml import load_yaml

ROOT = Path(__file__).resolve().parents[2]


def _error_record(path: Path, category: str, exc: Exception | None = None) -> dict[str, Any]:
    """Return a source-safe diagnostic without serializing exception messages."""
    record: dict[str, Any] = {
        "file": path.name,
        "category": category,
    }
    if exc is not None:
        record["exception_type"] = type(exc).__name__
        mark = getattr(exc, "problem_mark", None)
        if mark is not None:
            record["line"] = mark.line + 1
            record["column"] = mark.column + 1
    return record


def _value_shape(value: Any) -> str:
    if not isinstance(value, str):
        return f"non-string:{type(value).__name__}"
    text = value.strip()
    if not text:
        return "empty"
    if re.match(r"^https?://", text, re.IGNORECASE):
        return "http-url"
    timestamp = r"(?:\d{1,2}:)?\d{1,2}:\d{2}(?:\.\d+)?"
    timestamp_or_range = rf"{timestamp}(?:\s*[-\u2013\u2014]\s*{timestamp})?"
    if re.fullmatch(
        rf"{timestamp_or_range}(?:\s+(?:and|or)\s+{timestamp_or_range})*(?:\s+onward)?",
        text,
        flags=re.IGNORECASE,
    ):
        return "timestamp-like"
    if re.match(r"^(?:p(?:age)?\s*)?\d+(?:\s*[-\u2013]\s*\d+)?$", text, re.IGNORECASE):
        return "page-number-like"
    if re.search(r"(?:^|\b)(?:line|lines|l\.)\s*\d+", text, re.IGNORECASE):
        return "line-reference-like"
    if re.search(r"\b(?:section|chapter|part|appendix)\b", text, re.IGNORECASE):
        return "section-like"
    return "opaque-text"


def collect_inventory(root: Path = ROOT) -> dict[str, Any]:
    extraction_dir = root / "data" / "extractions"
    files = sorted(extraction_dir.glob("*.yml"))
    types: Counter[str] = Counter()
    shapes: Counter[str] = Counter()
    scalar_shapes: Counter[str] = Counter()
    key_shapes: Counter[str] = Counter()
    examples: dict[str, list[str]] = defaultdict(list)
    scalar_examples: dict[str, list[str]] = defaultdict(list)
    missing = 0
    scalar = 0
    unsupported = 0
    malformed_items = 0
    unsupported_shapes: Counter[str] = Counter()
    unsupported_examples: dict[str, list[str]] = defaultdict(list)
    malformed = 0
    items_count = 0
    yaml_errors: list[dict[str, Any]] = []

    for path in files:
        try:
            data = load_yaml(path)
        except OSError as exc:
            yaml_errors.append(_error_record(path, "file-read-failed", exc))
            continue
        except yaml.YAMLError as exc:
            yaml_errors.append(_error_record(path, "yaml-parse-failed", exc))
            continue
        if not isinstance(data, dict) or not isinstance(data.get("items"), list):
            yaml_errors.append(_error_record(path, "invalid-record-structure"))
            continue
        for index, item in enumerate(data["items"]):
            items_count += 1
            record_path = f"{path.name}:items[{index}]"
            if not isinstance(item, dict):
                malformed_items += 1
                continue
            locator = item.get("locator")
            if locator is None:
                missing += 1
                continue
            if isinstance(locator, str):
                scalar += 1
                shape = _value_shape(locator)
                scalar_shapes[shape] += 1
                if len(scalar_examples[shape]) < 3:
                    scalar_examples[shape].append(record_path)
                continue
            if not isinstance(locator, dict):
                unsupported += 1
                shape = f"{type(locator).__name__}::{_value_shape(locator)}"
                unsupported_shapes[shape] += 1
                if len(unsupported_examples[shape]) < 3:
                    unsupported_examples[shape].append(record_path)
                continue

            key_shapes[",".join(sorted(str(key) for key in locator))] += 1
            locator_type = locator.get("type")
            if not isinstance(locator_type, str) or not locator_type.strip():
                malformed += 1
                locator_type = "<missing-or-invalid-type>"
            types[locator_type] += 1
            value = locator.get("value")
            if value is None or (isinstance(value, str) and not value.strip()):
                malformed += 1
            shape = _value_shape(value)
            shapes[f"{locator_type}::{shape}"] += 1
            if len(examples[f"{locator_type}::{shape}"]) < 3:
                examples[f"{locator_type}::{shape}"].append(record_path)

    return {
        "inventory": "extraction-locator-shapes",
        "scope": "data/extractions/*.yml",
        "files_seen": len(files),
        "items_seen": items_count,
        "items_without_locator": missing,
        "items_with_scalar_locator": scalar,
        "items_with_unsupported_locator_shape": unsupported,
        "unsupported_locator_shapes": dict(sorted(unsupported_shapes.items())),
        "representative_unsupported_locator_record_paths": dict(
            sorted(unsupported_examples.items())
        ),
        "items_with_non_mapping_extraction_record": malformed_items,
        "items_without_locator_mapping": missing + scalar + unsupported,
        "locators_with_missing_or_invalid_required_fields": malformed,
        "yaml_or_record_errors": yaml_errors,
        "locator_types": dict(sorted(types.items())),
        "locator_key_shapes": dict(sorted(key_shapes.items())),
        "mapping_value_shapes_by_type": dict(sorted(shapes.items())),
        "scalar_locator_value_shapes": dict(sorted(scalar_shapes.items())),
        "representative_mapping_record_paths": dict(sorted(examples.items())),
        "representative_scalar_record_paths": dict(sorted(scalar_examples.items())),
        "interpretation": (
            "Observed shape inventory only. Scalar locators are reported separately, not "
            "assumed invalid. The report does not assert that any locator resolves, that its "
            "source was inspected, or that a type-specific grammar is correct."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = collect_inventory(args.root)
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    sys.stdout.write(rendered)
    return 1 if report["yaml_or_record_errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
