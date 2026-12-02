#!/usr/bin/env python3
"""Validate the evidence-backed bilingual misconception coverage registry."""

from __future__ import annotations

import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

import yaml  # type: ignore[import-untyped]
from page_index import load_published_pages
from strict_yaml import load_yaml

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "data" / "misconceptions.yml"
IDENTIFIER = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
ANCHOR = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
EXPLICIT_ANCHOR = re.compile(r"\{#([a-z0-9][a-z0-9-]*)\}")
HTML_ID = re.compile(r"\bid=[\"']([a-z0-9][a-z0-9-]*)[\"']")
BILINGUAL_FIELDS = ("claim", "kernel_truth", "correction", "diagnostic_question")
DIMENSIONS = ("explanation", "activity", "experiment")
ITEM_FIELDS = {
    "id",
    *BILINGUAL_FIELDS,
    "concepts",
    "source_items",
    "coverage",
}


def _anchors(source: str) -> set[str]:
    """Return explicit Quarto heading and HTML anchors from an authored source."""
    return set(EXPLICIT_ANCHOR.findall(source)) | set(HTML_ID.findall(source))


def _has_local_success_criterion(source: str, anchor: str) -> bool:
    """Check that a level-3 task has its own criterion before the next section/task."""
    escaped = re.escape(anchor)
    marker = re.search(rf"\{{#{escaped}\}}|\bid=[\"']{escaped}[\"']", source)
    if marker is None:
        return False
    tail = source[marker.end() :]
    boundaries = [
        match.start()
        for pattern in (
            r"^#{1,6}\s",
            r"\{#[a-z0-9][a-z0-9-]*\}|<a\s+[^>]*\bid=[\"'][a-z0-9][a-z0-9-]*[\"']",
        )
        if (match := re.search(pattern, tail, re.MULTILINE))
    ]
    segment = tail[: min(boundaries)] if boundaries else tail
    return re.search(r"Critère de réussite|Success criterion", segment, re.IGNORECASE) is not None


def _concept_ids(root: Path) -> set[str]:
    data = load_yaml(root / "data" / "concepts.yml")
    entries = data.get("concepts", []) if isinstance(data, dict) else []
    return {
        item["id"] for item in entries if isinstance(item, dict) and isinstance(item.get("id"), str)
    }


def _source_item_refs(root: Path) -> set[tuple[str, str]]:
    """Return registered source/item pairs from the source catalogue and extractions."""
    catalogue = load_yaml(root / "data" / "sources.yml")
    sources = catalogue.get("sources", []) if isinstance(catalogue, dict) else []
    source_ids = {
        item["id"] for item in sources if isinstance(item, dict) and isinstance(item.get("id"), str)
    }
    refs: set[tuple[str, str]] = set()
    extraction_dir = root / "data" / "extractions"
    for path in sorted(extraction_dir.glob("*.yml")):
        data = load_yaml(path)
        if not isinstance(data, dict):
            continue
        source_id = data.get("source_id")
        if not isinstance(source_id, str) or source_id not in source_ids:
            continue
        items = data.get("items", [])
        if not isinstance(items, list):
            continue
        for item in items:
            if isinstance(item, dict) and isinstance(item.get("id"), str):
                refs.add((source_id, item["id"]))
    return refs


def _document_source(root: Path, value: Any, where: str, errors: list[str]) -> str | None:
    """Resolve a safe repository-relative Markdown evidence document."""
    if not isinstance(value, str) or not value or "\\" in value:
        errors.append(f"{where}.document: expected a repository-relative POSIX path")
        return None
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in value.split("/")):
        errors.append(f"{where}.document: absolute, dot, and parent paths are not allowed")
        return None
    try:
        root_resolved = root.resolve(strict=True)
        resolved = (root / Path(*path.parts)).resolve(strict=True)
        resolved.relative_to(root_resolved)
    except (OSError, ValueError):
        errors.append(f"{where}.document: file must exist inside the repository")
        return None
    if not resolved.is_file():
        errors.append(f"{where}.document: expected a file")
        return None
    return resolved.read_text(encoding="utf-8")


def _validate_evidence(
    evidence: Any,
    dimension: str,
    language: str,
    level: int,
    where: str,
    published_pages: dict[str, str],
    root: Path,
    errors: list[str],
) -> None:
    if not isinstance(evidence, list):
        errors.append(f"{where}.evidence: expected a list")
        return
    if level == 0:
        if evidence:
            errors.append(f"{where}.evidence: level 0 must not claim positive evidence")
        return
    if not evidence:
        errors.append(f"{where}.evidence: positive coverage level requires evidence")
        return

    for index, item in enumerate(evidence):
        location = f"{where}.evidence[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{location}: expected mapping")
            continue
        if dimension == "experiment":
            anchor = item.get("anchor")
            if not isinstance(anchor, str) or not ANCHOR.fullmatch(anchor):
                errors.append(f"{location}.anchor: expected a stable kebab-case anchor")
                continue
            if set(item) != {"document", "anchor", "status"}:
                errors.append(
                    f"{location}: experiment evidence requires document, anchor, and status"
                )
                continue
            document = _document_source(root, item.get("document"), location, errors)
            status = item.get("status")
            if not isinstance(status, str) or status not in ("proposed", "implemented", "executed"):
                errors.append(f"{location}.status: expected proposed, implemented, or executed")
            if level == 1 and status != "proposed":
                errors.append(f"{location}.status: level 1 requires proposed evidence")
            if level == 2 and status not in ("proposed", "implemented"):
                errors.append(f"{location}.status: level 2 requires a designed protocol")
            if level == 3 and status != "executed":
                errors.append(f"{location}.status: level 3 requires executed evidence")
            if document is not None and anchor not in _anchors(document):
                errors.append(
                    f"{location}.anchor: {anchor!r} is absent from {item.get('document')!r}"
                )
            continue

        expected_fields = (
            {"page_id", "anchors"}
            if dimension == "explanation"
            else {"page_id", "anchor", "question"}
        )
        if set(item) != expected_fields:
            errors.append(f"{location}: expected fields {sorted(expected_fields)}")
            continue
        page_id = item.get("page_id")
        if not isinstance(page_id, str) or page_id not in published_pages:
            errors.append(f"{location}.page_id: unknown or unpublished page {page_id!r}")
            continue
        page_language = page_id.split("/", maxsplit=1)[0]
        if page_language != language:
            errors.append(
                f"{location}.page_id: evidence page language does not match coverage language"
            )
        source = published_pages[page_id]
        activity_anchor: str | None = None
        if dimension == "explanation":
            anchors = item.get("anchors")
        else:
            anchor = item.get("anchor")
            if not isinstance(anchor, str) or not ANCHOR.fullmatch(anchor):
                errors.append(f"{location}.anchor: expected a stable kebab-case anchor")
                continue
            activity_anchor = anchor
            anchors = [anchor]
        if (
            not isinstance(anchors, list)
            or not anchors
            or not all(isinstance(value, str) and ANCHOR.fullmatch(value) for value in anchors)
        ):
            errors.append(f"{location}.anchors: expected one or more stable anchors")
            continue
        available = _anchors(source)
        for value in anchors:
            if value not in available:
                errors.append(f"{location}.anchor: {value!r} is absent from page {page_id!r}")
        if dimension == "activity":
            question = item.get("question")
            if type(question) is not int or question < 1:
                errors.append(f"{location}.question: expected a positive integer")
            if (
                level == 3
                and activity_anchor is not None
                and not _has_local_success_criterion(source, activity_anchor)
            ):
                errors.append(
                    f"{location}: level 3 activity requires a local explicit success criterion"
                )


def validate_registry(
    data: Any,
    published_pages: dict[str, str],
    concept_ids: set[str],
    source_item_refs: set[tuple[str, str]],
    root: Path,
) -> list[str]:
    """Return schema, bilingual, evidence, and referential-integrity errors."""
    errors: list[str] = []
    if (
        not isinstance(data, dict)
        or type(data.get("schema_version")) is not int
        or data.get("schema_version") != 1
        or set(data) != {"schema_version", "misconceptions"}
    ):
        return ["misconceptions: expected mapping with schema_version: 1 and misconceptions"]

    entries = data.get("misconceptions")
    if not isinstance(entries, list) or not entries:
        return ["misconceptions: expected a non-empty list"]
    identifiers: set[str] = set()

    for index, entry in enumerate(entries):
        where = f"misconceptions[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{where}: expected mapping")
            continue
        unknown = set(entry) - ITEM_FIELDS
        missing = ITEM_FIELDS - set(entry)
        if unknown:
            errors.append(f"{where}: unsupported field(s) {sorted(unknown)}")
        if missing:
            errors.append(f"{where}: missing field(s) {sorted(missing)}")

        identifier = entry.get("id")
        if not isinstance(identifier, str) or not IDENTIFIER.fullmatch(identifier):
            errors.append(f"{where}.id: expected stable kebab-case identifier")
        elif identifier in identifiers:
            errors.append(f"{where}.id: duplicate identifier {identifier!r}")
        else:
            identifiers.add(identifier)

        for field in BILINGUAL_FIELDS:
            values = entry.get(field)
            if not isinstance(values, dict) or set(values) != {"fr", "en"}:
                errors.append(f"{where}.{field}: expected exactly fr and en")
            elif not all(isinstance(value, str) and value.strip() for value in values.values()):
                errors.append(f"{where}.{field}: values must be non-empty strings")

        concepts = entry.get("concepts")
        if not isinstance(concepts, list) or not concepts:
            errors.append(f"{where}.concepts: expected a non-empty list")
        elif not all(isinstance(value, str) for value in concepts):
            errors.append(f"{where}.concepts: values must be strings")
        else:
            if len(concepts) != len(set(concepts)):
                errors.append(f"{where}.concepts: duplicate concept IDs")
            for concept_id in concepts:
                if concept_id not in concept_ids:
                    errors.append(f"{where}.concepts: unknown concept {concept_id!r}")

        source_items = entry.get("source_items")
        if not isinstance(source_items, list):
            errors.append(f"{where}.source_items: expected a list")
        else:
            seen_sources: set[tuple[str, str]] = set()
            for source_index, source_item in enumerate(source_items):
                source_where = f"{where}.source_items[{source_index}]"
                if not isinstance(source_item, dict) or set(source_item) != {
                    "source_id",
                    "item_id",
                }:
                    errors.append(f"{source_where}: expected source_id and item_id")
                    continue
                source_id = source_item.get("source_id")
                item_id = source_item.get("item_id")
                if not isinstance(source_id, str) or not isinstance(item_id, str):
                    errors.append(f"{source_where}: source_id and item_id must be strings")
                    continue
                pair = (source_id, item_id)
                if pair in seen_sources:
                    errors.append(f"{source_where}: duplicate source/item pair")
                else:
                    seen_sources.add(pair)
                    if pair not in source_item_refs:
                        errors.append(f"{source_where}: unknown source/item pair {pair!r}")

        coverage = entry.get("coverage")
        if not isinstance(coverage, dict) or set(coverage) != {"fr", "en"}:
            errors.append(f"{where}.coverage: expected exactly fr and en")
            continue
        for language in ("fr", "en"):
            language_coverage = coverage.get(language)
            language_where = f"{where}.coverage.{language}"
            if not isinstance(language_coverage, dict) or set(language_coverage) != set(DIMENSIONS):
                errors.append(f"{language_where}: expected exactly {list(DIMENSIONS)}")
                continue
            for dimension in DIMENSIONS:
                dimension_where = f"{language_where}.{dimension}"
                item = language_coverage.get(dimension)
                if not isinstance(item, dict) or set(item) != {"level", "rationale", "evidence"}:
                    errors.append(f"{dimension_where}: expected level, rationale, and evidence")
                    continue
                level = item.get("level")
                rationale = item.get("rationale")
                if not isinstance(rationale, str) or not rationale.strip():
                    errors.append(f"{dimension_where}.rationale: expected a non-empty explanation")
                if level == "not_audited":
                    if item.get("evidence") != []:
                        errors.append(
                            f"{dimension_where}.evidence: not_audited must not claim evidence"
                        )
                    continue
                if type(level) is not int or level not in {0, 1, 2, 3}:
                    errors.append(f"{dimension_where}.level: expected integer 0-3 or not_audited")
                    continue
                _validate_evidence(
                    item.get("evidence"),
                    dimension,
                    language,
                    level,
                    language_where,
                    published_pages,
                    root,
                    errors,
                )
    return errors


def render_summary(data: dict[str, Any]) -> str:
    """Render a compact bilingual coverage table for the CI job summary."""
    rows = [
        "| Misconception | Explication FR/EN | Activité FR/EN | Expérience FR/EN |",
        "|---|---:|---:|---:|",
    ]
    for entry in data["misconceptions"]:
        coverage = entry["coverage"]
        levels = {
            dimension: (
                f"{coverage['fr'][dimension]['level']} / {coverage['en'][dimension]['level']}"
            )
            for dimension in DIMENSIONS
        }
        rows.append(
            f"| {entry['id']} | {levels['explanation']} | "
            f"{levels['activity']} | {levels['experiment']} |"
        )
    return "\n".join(rows)


def main() -> int:
    """Validate the checked-in misconception registry and print its coverage."""
    try:
        data = load_yaml(REGISTRY)
        concept_ids = _concept_ids(ROOT)
        source_item_refs = _source_item_refs(ROOT)
        pages = load_published_pages(ROOT / "site")
        published_pages = {page.page_id: page.source for page in pages}
    except (OSError, ValueError, yaml.YAMLError) as exc:
        sys.stderr.write(f"Cannot load misconception validation inputs: {exc}\n")
        return 1
    errors = validate_registry(data, published_pages, concept_ids, source_item_refs, ROOT)
    if errors:
        sys.stderr.write("Misconception registry validation failed:\n")
        for error in errors:
            sys.stderr.write(f"- {error}\n")
        return 1
    sys.stdout.write(
        f"Validated {len(data['misconceptions'])} bilingual misconception records "
        f"against {len(published_pages)} published pages, {len(concept_ids)} concepts, "
        f"and {len(source_item_refs)} source items.\n\n"
    )
    sys.stdout.write(render_summary(data) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
