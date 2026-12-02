"""Tests for the evidence-backed misconception coverage registry."""

from __future__ import annotations

import copy
import runpy
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = ROOT / "site" / "tools" / "check_misconception_registry.py"
MODULE: dict[str, Any] = runpy.run_path(
    str(MODULE_PATH), run_name="misconception_registry_test"
)
validate_registry = MODULE["validate_registry"]


def _valid_record() -> dict[str, Any]:
    return {
        "id": "test-misconception",
        "claim": {"fr": "Affirmation.", "en": "Claim."},
        "kernel_truth": {"fr": "Noyau.", "en": "Kernel."},
        "correction": {"fr": "Correction.", "en": "Correction."},
        "diagnostic_question": {"fr": "Pourquoi ?", "en": "Why?"},
        "concepts": ["token"],
        "source_items": [],
        "coverage": {
            language: {
                "explanation": {
                    "level": 2,
                    "rationale": "The mechanism and its limits are explained.",
                    "evidence": [
                        {
                            "page_id": f"{language}/lesson",
                            "anchors": ["lesson-anchor"],
                        }
                    ],
                },
                "activity": {
                    "level": 3,
                    "rationale": "A transfer task has feedback and an explicit criterion.",
                    "evidence": [
                        {
                            "page_id": f"{language}/practice",
                            "anchor": "task-anchor",
                            "question": 1,
                        }
                    ],
                },
                "experiment": {
                    "level": 2,
                    "rationale": "A controlled protocol is specified but not executed.",
                    "evidence": [
                        {
                            "document": "docs/protocol.md",
                            "anchor": "protocol",
                            "status": "proposed",
                        }
                    ],
                },
            }
            for language in ("fr", "en")
        },
    }


def _validate(tmp_path: Path, data: dict[str, Any]) -> list[str]:
    (tmp_path / "docs").mkdir(exist_ok=True)
    (tmp_path / "docs" / "protocol.md").write_text(
        "## Protocol {#protocol}\n\nProposed controls and measurements.\n",
        encoding="utf-8",
    )
    pages = {
        "fr/lesson": "## Explication {#lesson-anchor}\n",
        "en/lesson": "## Explanation {#lesson-anchor}\n",
        "fr/practice": (
            '<a id="task-anchor"></a>\n\n'
            "Critère de réussite : reconstruire le mécanisme.\n"
        ),
        "en/practice": (
            '<a id="task-anchor"></a>\n\n'
            "Success criterion: reconstruct the mechanism.\n"
        ),
    }
    return validate_registry(data, pages, {"token"}, set(), tmp_path)


def test_checked_in_six_case_registry_has_valid_localized_evidence() -> None:
    data = yaml.safe_load((ROOT / "data" / "misconceptions.yml").read_text(encoding="utf-8"))
    pages = MODULE["load_published_pages"](ROOT / "site")
    published_pages = {page.page_id: page.source for page in pages}

    errors = validate_registry(
        data,
        published_pages,
        MODULE["_concept_ids"](ROOT),
        MODULE["_source_item_refs"](ROOT),
        ROOT,
    )

    assert errors == []
    assert len(data["misconceptions"]) == 6


def test_accepts_a_minimal_bilingual_record_with_all_evidence_dimensions(
    tmp_path: Path,
) -> None:
    data = {"schema_version": 1, "misconceptions": [_valid_record()]}

    assert _validate(tmp_path, data) == []


def test_rejects_duplicate_ids_unknown_concepts_and_source_item_pairs(tmp_path: Path) -> None:
    first = _valid_record()
    second = copy.deepcopy(first)
    second["concepts"] = ["not-a-concept"]
    second["source_items"] = [
        {"source_id": "unknown-source", "item_id": "unknown-source:unknown-item"}
    ]
    data = {"schema_version": 1, "misconceptions": [first, second]}

    errors = _validate(tmp_path, data)

    assert any("duplicate identifier" in error for error in errors)
    assert any("unknown concept" in error for error in errors)
    assert any("unknown source/item pair" in error for error in errors)


def test_rejects_missing_translation_and_duplicate_concepts(tmp_path: Path) -> None:
    record = _valid_record()
    record["claim"].pop("en")
    record["concepts"] = ["token", "token"]

    errors = _validate(tmp_path, {"schema_version": 1, "misconceptions": [record]})

    assert any("claim: expected exactly fr and en" in error for error in errors)
    assert any("duplicate concept IDs" in error for error in errors)


def test_rejects_unpublished_pages_and_missing_anchors(tmp_path: Path) -> None:
    record = _valid_record()
    record["coverage"]["fr"]["explanation"]["evidence"][0]["anchors"] = [
        "missing-anchor"
    ]
    record["coverage"]["en"]["activity"]["evidence"][0]["page_id"] = "en/not-published"

    errors = _validate(tmp_path, {"schema_version": 1, "misconceptions": [record]})

    assert any("absent from page" in error for error in errors)
    assert any("unknown or unpublished page" in error for error in errors)


def test_level_three_activity_requires_a_local_success_criterion(tmp_path: Path) -> None:
    record = _valid_record()
    pages = {
        "fr/lesson": "## Explication {#lesson-anchor}\n",
        "en/lesson": "## Explanation {#lesson-anchor}\n",
        "fr/practice": '<a id="task-anchor"></a>\n\nUne tâche sans critère.\n',
        "en/practice": '<a id="task-anchor"></a>\n\nA task without a criterion.\n',
    }
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "protocol.md").write_text(
        "## Protocol {#protocol}\n", encoding="utf-8"
    )

    errors = validate_registry(
        {"schema_version": 1, "misconceptions": [record]},
        pages,
        {"token"},
        set(),
        tmp_path,
    )

    assert sum("local explicit success criterion" in error for error in errors) == 2


def test_experiment_level_three_requires_executed_evidence(tmp_path: Path) -> None:
    record = _valid_record()
    for language in ("fr", "en"):
        record["coverage"][language]["experiment"]["level"] = 3

    errors = _validate(tmp_path, {"schema_version": 1, "misconceptions": [record]})

    assert sum("level 3 requires executed evidence" in error for error in errors) == 2


def test_level_zero_requires_no_positive_evidence(tmp_path: Path) -> None:
    record = _valid_record()
    record["coverage"]["fr"]["experiment"]["level"] = 0

    errors = _validate(tmp_path, {"schema_version": 1, "misconceptions": [record]})

    assert any("level 0 must not claim positive evidence" in error for error in errors)


def test_not_audited_is_distinct_from_zero_coverage(tmp_path: Path) -> None:
    record = _valid_record()
    record["coverage"]["fr"]["experiment"] = {
        "level": "not_audited",
        "rationale": "This dimension has not been reviewed.",
        "evidence": [],
    }

    assert _validate(tmp_path, {"schema_version": 1, "misconceptions": [record]}) == []

    record["coverage"]["fr"]["experiment"]["evidence"] = [
        {
            "document": "docs/protocol.md",
            "anchor": "protocol",
            "status": "proposed",
        }
    ]
    errors = _validate(tmp_path, {"schema_version": 1, "misconceptions": [record]})
    assert any("not_audited must not claim evidence" in error for error in errors)


def test_registry_rejects_parallel_domain_or_resource_fields(tmp_path: Path) -> None:
    record = _valid_record()
    record["domains"] = ["architectures-mechanisms"]
    record["resources"] = ["fr/lesson"]

    errors = _validate(tmp_path, {"schema_version": 1, "misconceptions": [record]})

    assert any("unsupported field(s)" in error for error in errors)


