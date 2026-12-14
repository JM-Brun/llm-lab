"""Regression tests for strict YAML parsing in extraction inventories."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "site" / "tools"


def _load_tool(name: str):
    spec = importlib.util.spec_from_file_location(name, TOOLS / f"{name}.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _write_duplicate_extraction(root: Path) -> None:
    path = root / "data" / "extractions" / "duplicate.yml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "schema_version: 1\\nschema_version: 2\\nitems: []\\n",
        encoding="utf-8",
    )


def test_locator_inventory_reports_duplicate_yaml_keys(tmp_path: Path) -> None:
    module = _load_tool("report_extraction_locator_inventory")
    _write_duplicate_extraction(tmp_path)

    report = module.collect_inventory(tmp_path)

    assert report["files_seen"] == 1
    assert report["yaml_or_record_errors"][0]["category"] == "yaml-parse-failed"
    assert report["yaml_or_record_errors"][0]["exception_type"] == "ConstructorError"


def test_destination_inventory_rejects_duplicate_yaml_keys(tmp_path: Path) -> None:
    module = _load_tool("report_extraction_destination_inventory")
    _write_duplicate_extraction(tmp_path)

    with pytest.raises(yaml.YAMLError, match="duplicate key 'schema_version'"):
        module._load(tmp_path / "data" / "extractions" / "duplicate.yml")
