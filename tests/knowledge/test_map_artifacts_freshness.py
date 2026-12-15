"""Keep the tracked learning-map artifacts synchronized with their canonical inputs."""

from __future__ import annotations

import json
import runpy
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[2]
GENERATOR: dict[str, Any] = runpy.run_path(
    str(ROOT / "site/tools/build_learning_map.py"), run_name="map_artifacts_freshness_test"
)
RENDERERS: dict[str, Any] = runpy.run_path(
    str(ROOT / "site/tools/learning_map_renderers.py"), run_name="map_artifacts_freshness_test"
)


def _published_pages(language: str) -> list[dict[str, Any]]:
    return [page for page in GENERATOR["load_pages"]() if page["language"] in {language, "shared"}]


@pytest.mark.parametrize("language", ["fr", "en"])
def test_tracked_map_list_matches_canonical_sidebar(language: str) -> None:
    """The static map list reflects the authored Quarto sidebar, not a stale copy (LM-16)."""
    pages = _published_pages(language)
    navigation = GENERATOR["load_navigation"](language, pages)
    expected = RENDERERS["render_resource_list"](
        language, navigation, {page["id"]: page for page in pages}
    )
    fragment = ROOT / "site" / "includes" / f"generated-map-list-{language}.qmd"

    assert fragment.is_file(), f"Missing tracked map list: {fragment}"
    assert fragment.read_text(encoding="utf-8") == expected, (
        f"Stale map list: {fragment}. Regenerate with "
        "uv run --no-project --with-requirements docs/requirements-history-validation.txt "
        "--python 3.12 python site/tools/build_learning_map.py"
    )


def test_tracked_interactive_map_script_matches_renderer() -> None:
    """The shared interactive script remains a tracked projection of its renderer."""
    fragment = ROOT / "site" / "includes" / "learning-map.html"
    expected = RENDERERS["render_map_script"]()

    assert fragment.is_file(), f"Missing tracked map script: {fragment}"
    assert fragment.read_text(encoding="utf-8") == expected, (
        f"Stale map script: {fragment}. Regenerate with "
        "uv run --no-project --with-requirements docs/requirements-history-validation.txt "
        "--python 3.12 python site/tools/build_learning_map.py"
    )


@pytest.mark.parametrize("language", ["fr", "en"])
def test_tracked_interactive_map_matches_renderer(language: str) -> None:
    """The interactive shell and its inline data match the production build."""
    artifacts = GENERATOR["prepare_build"](language)
    # Section headings are map data; source-page edits must refresh both tracked fragments.
    for name in ("territories", "data"):
        fragment = ROOT / "site" / "includes" / f"generated-map-{name}-{language}.qmd"
        assert fragment.is_file(), f"Missing tracked map artifact: {fragment}"
        actual = fragment.read_text(encoding="utf-8")
        expected = artifacts[fragment]
        if actual != expected:
            mismatch = next(
                (
                    index
                    for index, (left, right) in enumerate(zip(actual, expected, strict=False))
                    if left != right
                ),
                min(len(actual), len(expected)),
            )
            context_start = max(0, mismatch - 100)
            context_end = mismatch + 160
            pytest.fail(
                f"Stale map artifact: {fragment}. First difference at character {mismatch}; "
                f"actual={actual[context_start:context_end]!r}; "
                f"expected={expected[context_start:context_end]!r}. Regenerate with "
                "uv run --no-project --with-requirements docs/requirements-history-validation.txt "
                "--python 3.12 python site/tools/build_learning_map.py"
            )

    json_fragment = ROOT / "site" / f"learning-map-data-{language}.json"
    assert json_fragment.is_file(), f"Missing tracked map JSON: {json_fragment}"
    actual_json = json.loads(json_fragment.read_text(encoding="utf-8"))
    expected_json = json.loads(artifacts[json_fragment])
    page_id = f"{language}/review-path"
    actual_review_page = next(page for page in actual_json["pages"] if page["id"] == page_id)
    expected_review_page = next(page for page in expected_json["pages"] if page["id"] == page_id)
    review_fields = ("title", "scope", "purpose", "destination")
    assert {field: actual_review_page[field] for field in review_fields} == {
        field: expected_review_page[field] for field in review_fields
    }, (
        f"Stale Review page metadata in map JSON: {json_fragment}. Regenerate with "
        "uv run --no-project --with-requirements docs/requirements-history-validation.txt "
        "--python 3.12 python site/tools/build_learning_map.py"
    )
