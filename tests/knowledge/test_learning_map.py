"""Unit tests for extracting and serializing the bilingual learning map."""

from __future__ import annotations

import json
import runpy
from pathlib import Path
from typing import Any

import pytest
import yaml

MODULE_PATH = Path(__file__).resolve().parents[2] / "site" / "tools" / "build_learning_map.py"
MODULE: dict[str, Any] = runpy.run_path(str(MODULE_PATH), run_name="learning_map_test")

page_href = MODULE["page_href"]
clean_heading = MODULE["clean_heading"]
assign_route_rank = MODULE["assign_route_rank"]

RENDERERS_PATH = MODULE_PATH.parent / "learning_map_renderers.py"
RENDERERS: dict[str, Any] = runpy.run_path(
    str(RENDERERS_PATH), run_name="learning_map_renderer_test"
)


def _write_page(
    site: Path,
    *,
    page_id: str,
    language: str,
    title: str,
    destination: str = "understand",
    topic: str = "attention",
    next_page: str | None = None,
    previous_page: str | None = None,
    children: list[str] | None = None,
    parents: list[str] | None = None,
    related: list[str] | None = None,
    domain: str | None = None,
    summary: str | None = None,
    headings: tuple[str, ...] = ("## Core idea", "### Query, Key, Value"),
) -> None:
    """Create a minimal Quarto page carrying the repository page-map contract."""
    prefix, slug = page_id.split("/", maxsplit=1)
    path = site / (f"{slug}.qmd" if prefix == "reference" else f"{prefix}/{slug}.qmd")
    path.parent.mkdir(parents=True, exist_ok=True)
    tags = [
        "type:concept-lesson",
        f"destination:{destination}",
        f"topic:{topic}",
        "level:core",
        f"language:{language}",
        "status:published",
    ]
    front = {"title": title, "keywords": tags}
    metadata = {
        "id": page_id,
        "scope": "A concise scope.",
        "purpose": "A concise pedagogical purpose.",
        "suggested_route": {"previous": previous_page, "next": next_page},
        "hierarchy": {"parents": parents or [], "children": children or []},
        "related": related or [],
        "tags": tags,
    }
    if domain is not None:
        metadata["domain"] = domain
    if summary is not None:
        metadata["summary"] = summary
    front_yaml = yaml.safe_dump(front, allow_unicode=True, sort_keys=False).strip()
    metadata_yaml = yaml.safe_dump(metadata, allow_unicode=True, sort_keys=False).strip()
    body = "\n".join(headings)
    page_content = "\n".join(
        [
            "---",
            front_yaml,
            "---",
            "",
            "<!--",
            "LLM-LAB-PAGE-MAP v1",
            metadata_yaml,
            "-->",
            "",
            body,
            "",
        ]
    )
    path.write_text(page_content, encoding="utf-8")


def _write_concept_registry(root: Path) -> None:
    """Write a minimal bilingual concept registry for generator tests."""
    data = {
        "schema_version": 2,
        "concepts": [
            {
                "id": "attention",
                "importance": "core",
                "labels": {"fr": "Attention", "en": "Attention"},
                "definitions": {"fr": "Mécanisme.", "en": "Mechanism."},
                "domains": ["architectures-mechanisms"],
                "resources": ["fr/attention", "en/attention"],
            },
            {
                "id": "query",
                "importance": "supporting",
                "labels": {"fr": "Requête", "en": "Query"},
                "definitions": {"fr": "Projection.", "en": "Projection."},
                "domains": [],
                "resources": ["fr/attention", "en/attention"],
            },
        ],
        "relation_types": {
            "part-of": {
                "direction": "directed",
                "family": "structural",
                "transitive": True,
                "acyclic": True,
                "learning_dependency": False,
                "inverse": None,
                "labels": {"fr": "fait partie de", "en": "is part of"},
                "descriptions": {
                    "fr": "La source est une partie de la cible.",
                    "en": "The source is part of the target.",
                },
            }
        },
        "relations": [
            {
                "from": "query",
                "type": "part-of",
                "to": "attention",
                "rationale": {
                    "fr": "La projection de requête est un composant du mécanisme d'attention.",
                    "en": "The query projection is a component of the attention mechanism.",
                },
            }
        ],
    }
    registry = root / "data" / "concepts.yml"
    registry.parent.mkdir(parents=True, exist_ok=True)
    registry.write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")


def _write_domain_registry(root: Path) -> None:
    """Write a minimal bilingual domain registry for generator tests."""
    data = {
        "schema_version": 1,
        "domains": [
            {
                "id": "architectures-mechanisms",
                "labels": {
                    "fr": "Architectures et mécanismes",
                    "en": "Architectures and mechanisms",
                },
            }
        ],
    }
    registry = root / "data" / "domains.yml"
    registry.parent.mkdir(parents=True, exist_ok=True)
    registry.write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")


def _write_guided_route(
    root: Path,
    *,
    fr_core: list[str] | None = None,
    en_core: list[str] | None = None,
    fr_optional: list[str] | None = None,
    en_optional: list[str] | None = None,
) -> None:
    """Write a minimal versioned bilingual route source for generator tests."""
    source = {
        "schema_version": 1,
        "stages": [
            {
                "id": "orientation",
                "title": {"fr": "Situer le système", "en": "Orient yourself"},
                "objective": {"fr": "Observer le système.", "en": "Observe the system."},
                "pages": {
                    "fr": fr_core or ["fr/attention"],
                    "en": en_core or ["en/attention"],
                },
                "optional_pages": {
                    "fr": fr_optional or [],
                    "en": en_optional or [],
                },
            }
        ],
    }
    route = root / "data" / "guided-route.yml"
    route.parent.mkdir(parents=True, exist_ok=True)
    route.write_text(yaml.safe_dump(source, allow_unicode=True, sort_keys=False), encoding="utf-8")


def _write_sidebar(site: Path) -> None:
    """Write minimal Quarto sidebars so build() can derive the navigation areas."""
    config = {
        "website": {
            "sidebar": [
                {
                    "id": "fr",
                    "contents": [
                        {
                            "section": "Comprendre",
                            "contents": [
                                {
                                    "section": "Sous-rubrique",
                                    "contents": ["fr/attention.qmd", "fr/unpublished.qmd"],
                                }
                            ],
                        }
                    ],
                },
                {
                    "id": "en",
                    "contents": [{"section": "Understand", "contents": ["en/attention.qmd"]}],
                },
            ]
        }
    }
    config_path = site / "_quarto.yml"
    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(
        yaml.safe_dump(config, allow_unicode=True, sort_keys=False), encoding="utf-8"
    )


def test_page_href_is_relative_to_language_map() -> None:
    assert page_href("fr/index", "fr") == "../index.html"
    assert page_href("fr/text-data", "fr") == "text-data.html"
    assert page_href("en/text-data", "fr") == "../text-data.html"
    assert page_href("reference/references", "en") == "../references.html"


def test_clean_heading_removes_lightweight_markdown() -> None:
    assert clean_heading("**Query**, _Key_ and `Value`") == "Query, Key and `Value`"
    assert clean_heading("  Attention mechanisms:  ") == "Attention mechanisms"
    assert (
        clean_heading("What the model predicts {#what-model-predicts}") == "What the model predicts"
    )


def test_load_pages_extracts_published_pages_and_section_headings(
    tmp_path: Path, monkeypatch
) -> None:
    site = tmp_path / "site"
    _write_page(
        site,
        page_id="fr/attention",
        language="fr",
        title="Attention",
        summary="A concise reader-facing description.",
        headings=(
            "## Intuition {#intuition}",
            "### **Query**, Key and Value",
            "## Objectifs d'apprentissage",
            "## Calcul des scores",
            "## Normalisation",
            "## Agrégation",
            "## Masqué",
            "## Additional heading is beyond the limit",
        ),
    )
    _write_page(
        site,
        page_id="en/attention",
        language="en",
        title="Attention",
        headings=("## Intuition", "## Query, Key and Value"),
    )

    monkeypatch.setitem(MODULE["load_pages"].__globals__, "SITE", site)
    pages = MODULE["load_pages"]()

    assert [page["id"] for page in pages] == ["en/attention", "fr/attention"]
    french = next(page for page in pages if page["language"] == "fr")
    assert french["title"] == "Attention"
    assert french["href"] == "attention.html"
    assert french["scope"] == "A concise scope."
    assert french["summary"] == "A concise reader-facing description."
    assert french["purpose"] == "A concise pedagogical purpose."
    assert french["destination"] == "understand"
    assert french["level"] == "core"
    assert french["type"] == "concept-lesson"
    assert french["topic"] == "attention"
    assert french["section_headings"] == [
        "Intuition",
        "Query, Key and Value",
        "Calcul des scores",
        "Normalisation",
        "Agrégation",
        "Masqué",
    ]


def test_assign_route_rank_follows_suggested_route_and_hierarchy() -> None:
    pages = [
        {
            "id": "fr/index",
            "route": {"next": "fr/text-data"},
            "children": ["fr/overview"],
        },
        {"id": "fr/text-data", "route": {"next": "fr/tokenization"}, "children": []},
        {"id": "fr/tokenization", "route": {"next": None}, "children": []},
        {"id": "fr/overview", "route": {"next": None}, "children": []},
        {"id": "fr/unlinked", "route": {"next": None}, "children": []},
    ]

    assign_route_rank(pages, "fr")

    ranks = {page["id"]: page["rank"] for page in pages}
    assert ranks == {
        "fr/index": 0,
        "fr/text-data": 1,
        "fr/overview": 2,
        "fr/tokenization": 3,
        "fr/unlinked": 4,
    }


def test_load_navigation_derives_areas_from_sidebar(tmp_path: Path, monkeypatch) -> None:
    site = tmp_path / "site"
    _write_page(site, page_id="fr/attention", language="fr", title="Attention")
    _write_sidebar(site)
    monkeypatch.setitem(MODULE["load_pages"].__globals__, "SITE", site)
    pages = MODULE["load_pages"]()
    monkeypatch.setitem(MODULE["load_navigation"].__globals__, "SITE", site)

    navigation = MODULE["load_navigation"]("fr", pages)

    assert navigation == [
        {
            "id": "comprendre",
            "title": "Comprendre",
            "pages": [],
            "sections": [{"title": "Sous-rubrique", "pages": ["fr/attention"]}],
        }
    ]


def test_load_navigation_preserves_nested_sidebar_sections(tmp_path: Path, monkeypatch) -> None:
    site = tmp_path / "site"
    _write_page(site, page_id="fr/attention", language="fr", title="Attention")
    _write_sidebar(site)
    config_path = site / "_quarto.yml"
    config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    config["website"]["sidebar"][0]["contents"][0]["contents"][0]["contents"] = [
        {
            "section": "Niveau trois",
            "contents": ["fr/attention.qmd"],
        }
    ]
    config_path.write_text(yaml.safe_dump(config, allow_unicode=True), encoding="utf-8")
    monkeypatch.setitem(MODULE["load_pages"].__globals__, "SITE", site)
    pages = MODULE["load_pages"]()
    monkeypatch.setitem(MODULE["load_navigation"].__globals__, "SITE", site)

    navigation = MODULE["load_navigation"]("fr", pages)

    assert navigation[0]["sections"][0]["sections"] == [
        {"title": "Niveau trois", "pages": ["fr/attention"]}
    ]


def test_load_navigation_accepts_sidebar_items_with_custom_text(
    tmp_path: Path, monkeypatch
) -> None:
    """A ``{text, href}`` item relabels a page in Quarto's sidebar and breadcrumbs only."""
    site = tmp_path / "site"
    _write_page(site, page_id="fr/attention", language="fr", title="Attention")
    _write_sidebar(site)
    config_path = site / "_quarto.yml"
    config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    config["website"]["sidebar"][0]["contents"][0]["contents"][0]["contents"] = [
        {"text": "Vue d'ensemble", "href": "fr/attention.qmd"}
    ]
    config_path.write_text(yaml.safe_dump(config, allow_unicode=True), encoding="utf-8")
    monkeypatch.setitem(MODULE["load_pages"].__globals__, "SITE", site)
    pages = MODULE["load_pages"]()
    monkeypatch.setitem(MODULE["load_navigation"].__globals__, "SITE", site)

    navigation = MODULE["load_navigation"]("fr", pages)

    assert navigation[0]["sections"] == [{"title": "Sous-rubrique", "pages": ["fr/attention"]}]


def test_load_navigation_requires_matching_sidebar(tmp_path: Path, monkeypatch) -> None:
    site = tmp_path / "site"
    _write_sidebar(site)
    monkeypatch.setitem(MODULE["load_navigation"].__globals__, "SITE", site)

    with pytest.raises(ValueError, match="missing Quarto sidebar"):
        MODULE["load_navigation"]("de", [])


def test_representation_registry_covers_territory_and_list_forms() -> None:
    representations = MODULE["REPRESENTATIONS"]

    assert set(representations) == {"territories", "list"}
    assert representations["territories"].interactive is True
    assert representations["list"].interactive is False
    assert len({representation.artifact for representation in representations.values()}) == 2


def test_render_map_script_bakes_bilingual_copy() -> None:
    script = MODULE["render_map_script"]()

    assert script.count("<script>") == 1
    assert "Tous les territoires" in script
    assert "All territories" in script
    assert "__LEARNING_MAP_COPY__" not in script
    assert "sectionHeadingList.appendChild(item)" in script
    assert "page.summary" in script
    assert "map-detail-summary" in script


def test_render_territory_map_localizes_the_shell_markup() -> None:
    render = RENDERERS["render_territory_map"]

    french = render("fr", [], {})
    english = render("en", [], {})

    assert 'data-language="fr"' in french
    assert 'data-source="../learning-map-data-fr.json"' in french
    assert "Carte des territoires" in french
    assert "Notions canoniques" in french
    assert "map-selection-hint" in french
    assert "Un clic sélectionne" in french
    assert 'data-language="en"' in english
    assert 'data-source="../learning-map-data-en.json"' in english
    assert "Territory map" in english
    assert "Clicking selects" in english


def test_render_territory_map_rejects_unknown_language() -> None:
    with pytest.raises(ValueError, match="unsupported learning-map language"):
        RENDERERS["render_territory_map"]("de", [], {})


def test_render_resource_list_nests_areas_sections_and_pages() -> None:
    navigation = [
        {
            "id": "comprendre",
            "title": "Comprendre",
            "pages": ["fr/overview"],
            "sections": [{"title": "Sous-rubrique", "pages": ["fr/attention", "fr/missing"]}],
        }
    ]
    page_by_id = {
        "fr/overview": {"id": "fr/overview", "title": "Panorama", "href": "overview.html"},
        "fr/attention": {
            "id": "fr/attention",
            "title": "Attention *elle*",
            "href": "attention.html",
        },
    }

    listing = RENDERERS["render_resource_list"]("fr", navigation, page_by_id)

    assert listing.splitlines() == [
        "<!-- Generated by site/tools/build_learning_map.py; do not edit by hand. -->",
        "- **Comprendre**",
        "  - Sous-rubrique",
        "    - [Attention \\*elle\\*](attention.html)",
        "  - [Panorama](overview.html)",
    ]

    nested = RENDERERS["render_resource_list"](
        "fr",
        [
            {
                "title": "Comprendre",
                "pages": [],
                "sections": [
                    {
                        "title": "Noyau partagé",
                        "pages": [],
                        "sections": [{"title": "Représentations", "pages": ["fr/attention"]}],
                    }
                ],
            }
        ],
        page_by_id,
    )
    assert "    - Représentations" in nested
    assert "      - [Attention \\*elle\\*](attention.html)" in nested


def test_load_guided_route_resolves_language_specific_page_links(
    tmp_path: Path, monkeypatch
) -> None:
    route = tmp_path / "data" / "guided-route.yml"
    route.parent.mkdir(parents=True)
    route.write_text(
        """schema_version: 1
stages:
  - id: orientation
    title: {fr: "Situer le système", en: "Orient yourself"}
    objective: {fr: "Observer le système.", en: "Observe the system."}
    pages:
      fr: [fr/overview, fr/generation]
      en: [en/overview, en/generation]
    optional_pages:
      fr: [fr/tensors]
      en: [en/tensors]
""",
        encoding="utf-8",
    )
    monkeypatch.setitem(MODULE["load_guided_route"].__globals__, "ROOT", tmp_path)
    pages = [
        {"id": "fr/overview", "title": "Panorama", "href": "overview.html"},
        {"id": "fr/generation", "title": "Génération", "href": "generation.html"},
        {"id": "fr/tensors", "title": "Tenseurs", "href": "tensors.html"},
    ]
    french = MODULE["load_guided_route"]("fr", pages)
    english = MODULE["load_guided_route"](
        "en",
        [
            {"id": "en/overview", "title": "Overview", "href": "overview.html"},
            {"id": "en/generation", "title": "Generation", "href": "generation.html"},
            {"id": "en/tensors", "title": "Tensors", "href": "tensors.html"},
        ],
    )

    assert french[0].id == "orientation"
    assert french[0].title == "Situer le système"
    assert [page.href for page in french[0].pages] == ["overview.html", "generation.html"]
    assert french[0].optional_pages[0].title == "Tenseurs"
    assert english[0].title == "Orient yourself"
    assert english[0].pages[0].href == "overview.html"
    assert english[0].optional_pages[0].title == "Tensors"


def test_load_guided_route_rejects_missing_published_page(tmp_path: Path, monkeypatch) -> None:
    _write_guided_route(
        tmp_path,
        fr_core=["fr/not-published"],
        en_core=["en/not-published"],
    )
    monkeypatch.setitem(MODULE["load_guided_route"].__globals__, "ROOT", tmp_path)

    with pytest.raises(ValueError, match="unpublished or missing core page"):
        MODULE["load_guided_route"]("fr", [])


def test_guided_route_schema_rejects_duplicate_or_unknown_fields() -> None:
    model = MODULE["GuidedRouteDocument"]
    valid_stage = {
        "id": "orientation",
        "title": {"fr": "Situer", "en": "Orient"},
        "objective": {"fr": "Observer.", "en": "Observe."},
        "pages": {"fr": ["fr/a"], "en": ["en/a"]},
    }
    with pytest.raises(ValueError, match="identifiers must be unique"):
        model.model_validate({"schema_version": 1, "stages": [valid_stage, valid_stage]})
    with pytest.raises(ValueError):
        model.model_validate({"schema_version": 1, "stages": [valid_stage], "unexpected": True})


def test_render_guided_route_markdown_uses_native_quarto_blocks() -> None:
    stage_model = MODULE["ResolvedGuidedRouteStage"]
    page_model = MODULE["ResolvedPage"]
    stage = stage_model(
        id="orientation",
        title="Situer le système",
        objective="Observer une génération.",
        pages=[page_model(id="fr/overview", title="Panorama", href="overview.html")],
        optional_pages=[page_model(id="fr/tensors", title="Tenseurs", href="tensors.html")],
    )

    markdown = MODULE["render_guided_route_markdown"]([stage], "fr")

    assert ":::: {.guided-route-grid}" in markdown
    assert "::: {.guided-route-stage #guided-stage-orientation}" in markdown
    assert "[Panorama](overview.html)" in markdown
    assert "**Ressources facultatives**" in markdown
    english = MODULE["render_guided_route_markdown"]([stage], "en")
    assert "**Optional resources**" in english
    assert "<ol" not in markdown
    assert "<a " not in markdown


def test_render_guided_route_marks_repeated_pages_as_recap() -> None:
    """A page repeated across stages carries a recap marker on later stages (LM-23)."""
    stage_model = MODULE["ResolvedGuidedRouteStage"]
    page_model = MODULE["ResolvedPage"]
    shared = page_model(id="fr/generation", title="Générer du texte", href="generation.html")
    stages = [
        stage_model(
            id="orientation",
            title="Situer le système",
            objective="Observer une génération.",
            pages=[shared],
        ),
        stage_model(
            id="inference",
            title="Exécuter l'inférence",
            objective="Décoder pas à pas.",
            pages=[shared],
        ),
    ]

    markdown = MODULE["render_guided_route_markdown"](stages, "fr")

    assert markdown.splitlines().count("- [Générer du texte](generation.html)") == 1
    assert "- [Générer du texte](generation.html) *(rappel)*" in markdown
    english = MODULE["render_guided_route_markdown"](stages, "en")
    assert "- [Générer du texte](generation.html) *(recap)*" in english


def test_repository_guided_route_resolves_against_published_pages(monkeypatch) -> None:
    repository_root = MODULE_PATH.parents[2]
    monkeypatch.setitem(MODULE["load_pages"].__globals__, "SITE", repository_root / "site")
    monkeypatch.setitem(MODULE["load_guided_route"].__globals__, "ROOT", repository_root)
    published_pages = MODULE["load_pages"]()
    published_ids = {page["id"] for page in published_pages}

    for language in ("fr", "en"):
        stages = MODULE["load_guided_route"](language, published_pages)
        assert stages
        assert len({stage.id for stage in stages}) == len(stages)
        for stage in stages:
            assert stage.title and stage.objective
            assert all(page.id in published_ids for page in stage.pages)
            assert all(page.id in published_ids for page in stage.optional_pages)


def test_build_writes_language_specific_json(tmp_path: Path, monkeypatch) -> None:
    site = tmp_path / "site"
    _write_page(site, page_id="fr/index", language="fr", title="Accueil", topic="overview")
    _write_page(site, page_id="fr/attention", language="fr", title="Attention")
    _write_page(site, page_id="en/index", language="en", title="Home", topic="overview")
    _write_page(site, page_id="en/attention", language="en", title="Attention")
    _write_guided_route(tmp_path)
    _write_sidebar(site)

    monkeypatch.setitem(MODULE["build"].__globals__, "SITE", site)
    monkeypatch.setitem(MODULE["build"].__globals__, "ROOT", tmp_path)
    _write_concept_registry(tmp_path)
    _write_domain_registry(tmp_path)
    output = MODULE["build"]("fr")
    payload = json.loads(output.read_text(encoding="utf-8"))

    assert output.name == "learning-map-data-fr.json"
    assert payload["language"] == "fr"
    assert payload["source"] == "LLM-LAB-PAGE-MAP v1 + data/guided-route.yml + data/concepts.yml"
    assert "guided_route" not in payload
    assert {page["id"] for page in payload["pages"]} == {"fr/index", "fr/attention"}
    assert all(page["href"] for page in payload["pages"])
    assert all(isinstance(page["section_headings"], list) for page in payload["pages"])
    assert payload["navigation"] == [
        {
            "id": "comprendre",
            "title": "Comprendre",
            "pages": [],
            "sections": [{"title": "Sous-rubrique", "pages": ["fr/attention"]}],
        }
    ]
    fragment = site / "includes" / "generated-guided-route-fr.qmd"
    assert fragment.exists()
    assert "[Attention](attention.html)" in fragment.read_text(encoding="utf-8")
    script_include = site / "includes" / "learning-map.html"
    script_source = script_include.read_text(encoding="utf-8")
    assert script_source.count("<script>") == 1
    assert "__LEARNING_MAP_COPY__" not in script_source
    assert "Tous les territoires" in script_source
    shell = site / "includes" / "generated-map-territories-fr.qmd"
    shell_source = shell.read_text(encoding="utf-8")
    assert 'data-language="fr"' in shell_source
    assert 'data-source="../learning-map-data-fr.json"' in shell_source
    assert "Carte des territoires" in shell_source
    listing = site / "includes" / "generated-map-list-fr.qmd"
    listing_source = listing.read_text(encoding="utf-8")
    assert "**Comprendre**" in listing_source
    assert "[Attention](attention.html)" in listing_source
    assert payload["concepts"] == [
        {
            "id": "attention",
            "label": "Attention",
            "definition": "Mécanisme.",
            "importance": "core",
            "domains": ["architectures-mechanisms"],
            "resources": [{"id": "fr/attention", "title": "Attention", "href": "attention.html"}],
            "code_resources": [],
        },
        {
            "id": "query",
            "label": "Requête",
            "definition": "Projection.",
            "importance": "supporting",
            "domains": [],
            "resources": [{"id": "fr/attention", "title": "Attention", "href": "attention.html"}],
            "code_resources": [],
        },
    ]
    assert payload["concept_domains"] == [
        {"id": "architectures-mechanisms", "label": "Architectures et mécanismes"}
    ]
    assert payload["concept_relations"] == [
        {
            "from": "query",
            "type": "part-of",
            "to": "attention",
            "rationale": "La projection de requête est un composant du mécanisme d'attention.",
        }
    ]


def test_load_pages_preserves_primary_deepen_domain(tmp_path: Path, monkeypatch) -> None:
    site = tmp_path / "site"
    _write_page(
        site,
        page_id="fr/rope",
        language="fr",
        title="RoPE",
        destination="deepen",
        topic="rope",
        domain="architectures-mechanisms",
    )
    monkeypatch.setitem(MODULE["load_pages"].__globals__, "SITE", site)

    pages = MODULE["load_pages"]()

    assert len(pages) == 1
    assert pages[0]["domain"] == "architectures-mechanisms"


def test_build_serializes_deepen_domain(tmp_path: Path, monkeypatch) -> None:
    site = tmp_path / "site"
    _write_page(
        site,
        page_id="fr/index",
        language="fr",
        title="Accueil",
        topic="overview",
    )
    _write_page(
        site,
        page_id="fr/rope",
        language="fr",
        title="RoPE",
        destination="deepen",
        topic="rope",
        domain="architectures-mechanisms",
    )
    _write_page(site, page_id="en/index", language="en", title="Home", topic="overview")
    _write_guided_route(tmp_path, fr_core=["fr/rope"], en_core=["en/index"])
    _write_sidebar(site)
    monkeypatch.setitem(MODULE["build"].__globals__, "SITE", site)
    monkeypatch.setitem(MODULE["build"].__globals__, "ROOT", tmp_path)
    _write_concept_registry(tmp_path)

    output = MODULE["build"]("fr")
    payload = json.loads(output.read_text(encoding="utf-8"))
    rope = next(page for page in payload["pages"] if page["id"] == "fr/rope")

    assert rope["domain"] == "architectures-mechanisms"


def test_learning_map_browser_script_has_valid_javascript_and_fallback_target() -> None:
    """Catch syntax errors that would prevent the browser map from initializing."""
    import shutil
    import subprocess

    import pytest

    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is required for the inline browser-script syntax check.")

    script_path = MODULE_PATH.parents[2] / "site" / "includes" / "learning-map.html"
    source = script_path.read_text(encoding="utf-8")
    assert source.count("<script>") == 1
    script = source.split("<script>", maxsplit=1)[1].split("</script>", maxsplit=1)[0]
    result = subprocess.run(
        [node, "--check", "-"], input=script, text=True, capture_output=True, check=False
    )
    assert result.returncode == 0, result.stderr
    assert "conceptList.appendChild" not in script
    assert "sectionHeadingList.appendChild(item)" in script


def test_learning_map_node_selection_is_separate_from_navigation() -> None:
    """Chips and search cards select in place; navigation uses the open-page link."""
    script_path = MODULE_PATH.parents[2] / "site" / "includes" / "learning-map.html"
    source = script_path.read_text(encoding="utf-8")
    script = source.split("<script>", maxsplit=1)[1].split("</script>", maxsplit=1)[0]

    assert script.count("showPageDetails(page.id") == 2
    assert "showConceptDetails(concept.id);" in script
    assert "event.preventDefault();" in script
    assert "chip.href = page.href;" in script
    assert 'el("a", "map-open-page", copy.openPage)' in script


def test_learning_map_keyboard_activation_uses_node_selection() -> None:
    """Buttons give native keyboard activation; Escape drills back up one level."""
    script_path = MODULE_PATH.parents[2] / "site" / "includes" / "learning-map.html"
    source = script_path.read_text(encoding="utf-8")
    script = source.split("<script>", maxsplit=1)[1].split("</script>", maxsplit=1)[0]

    assert 'el("button", "map-area-card")' in script
    assert 'el("button", "map-concept-item")' in script
    assert 'if (event.key !== "Escape" || !data) {' in script


def test_load_concept_graph_serializes_localized_relation_semantics(
    tmp_path: Path, monkeypatch
) -> None:
    _write_concept_registry(tmp_path)
    monkeypatch.setitem(MODULE["load_concept_graph"].__globals__, "ROOT", tmp_path)
    pages = [
        {"id": "fr/attention", "title": "Attention", "href": "attention.html"},
        {"id": "fr/queries", "title": "Requêtes", "href": "queries.html"},
    ]

    french = MODULE["load_concept_graph"]("fr", pages)
    english = MODULE["load_concept_graph"](
        "en",
        [
            {"id": "en/attention", "title": "Attention", "href": "attention.html"},
            {"id": "en/queries", "title": "Queries", "href": "queries.html"},
        ],
    )

    assert french["concept_relation_types"]["part-of"] == {
        "direction": "directed",
        "family": "structural",
        "transitive": True,
        "acyclic": True,
        "learning_dependency": False,
        "inverse": None,
        "label": "fait partie de",
        "description": "La source est une partie de la cible.",
    }
    assert english["concept_relation_types"]["part-of"] == {
        "direction": "directed",
        "family": "structural",
        "transitive": True,
        "acyclic": True,
        "learning_dependency": False,
        "inverse": None,
        "label": "is part of",
        "description": "The source is part of the target.",
    }
    assert french["concept_relations"] == [
        {
            "from": "query",
            "type": "part-of",
            "to": "attention",
            "rationale": "La projection de requête est un composant du mécanisme d'attention.",
        }
    ]
    assert english["concept_relations"] == [
        {
            "from": "query",
            "type": "part-of",
            "to": "attention",
            "rationale": "The query projection is a component of the attention mechanism.",
        }
    ]


def test_concept_graph_script_exposes_direction_and_relation_legend() -> None:
    script_path = MODULE_PATH.parents[2] / "site" / "includes" / "learning-map.html"
    source = script_path.read_text(encoding="utf-8")
    assert "Relationship meaning (source → target)" in source
    assert "Sens des relations (source → cible)" in source
    assert 'conceptLegend.hidden = state.mode !== "concepts";' in source
    assert "renderConceptLegend();" in source
    assert "var label = type ? type.label : relation.type;" in source
    assert 'relation.direction === "symmetric" ? "↔ " : "→ "' in source


def test_relation_family_identity_is_visible_in_legend_and_details() -> None:
    script = MODULE["render_map_script"]()
    assert 'copy.relationFamilies[relation.family] || ""' in script
    assert '"map-relation-family map-relation-family--" + relation.family' in script
    assert '" map-detail-relation--" + family' in script
    assert '"map-relation-family map-relation-family--" + family' in script

    styles_path = MODULE_PATH.parents[2] / "site" / "styles.scss"
    styles = styles_path.read_text(encoding="utf-8")
    for family in (
        "representational",
        "pedagogical",
        "structural",
        "constraint",
        "functional",
        "associative",
        "evaluative",
    ):
        assert f".map-relation-family--{family}" in styles
        assert f'[data-bs-theme="dark"] .map-relation-family--{family}' in styles


def test_load_concept_graph_exports_localized_domains(tmp_path: Path, monkeypatch) -> None:
    _write_concept_registry(tmp_path)
    _write_domain_registry(tmp_path)
    monkeypatch.setitem(MODULE["load_concept_graph"].__globals__, "ROOT", tmp_path)
    pages = [{"id": "fr/attention", "title": "Attention", "href": "attention.html"}]

    french = MODULE["load_concept_graph"]("fr", pages)
    english = MODULE["load_concept_graph"]("en", pages)

    assert french["concept_domains"] == [
        {"id": "architectures-mechanisms", "label": "Architectures et mécanismes"}
    ]
    assert english["concept_domains"] == [
        {"id": "architectures-mechanisms", "label": "Architectures and mechanisms"}
    ]
    assert french["concepts"][0]["importance"] == "core"
    assert french["concepts"][1]["importance"] == "supporting"
    assert french["concepts"][0]["domains"] == ["architectures-mechanisms"]
    assert french["concepts"][1]["domains"] == []


def test_load_concept_graph_projects_published_code_resources_separately(
    tmp_path: Path, monkeypatch
) -> None:
    _write_concept_registry(tmp_path)
    resources = {
        "schema_version": 1,
        "resources": [
            {
                "id": "transformer-block-module",
                "kind": "implementation",
                "labels": {
                    "fr": "Bloc Transformer de référence",
                    "en": "Reference Transformer block",
                },
                "descriptions": {
                    "fr": "Implémentation du bloc Transformer.",
                    "en": "Implementation of the Transformer block.",
                },
                "language": "en",
                "programming_language": "Python",
                "status": "published",
                "location": {
                    "type": "local",
                    "path": "src/llm_lab/foundations/transformer_block.py",
                },
                "referenced_by": ["fr/attention", "en/attention"],
                "concepts": ["attention"],
            },
            {
                "id": "unassociated-module",
                "kind": "implementation",
                "labels": {"fr": "Module sans notion", "en": "Unassociated module"},
                "descriptions": {"fr": "Description.", "en": "Description."},
                "language": "en",
                "status": "published",
                "location": {"type": "external", "url": "https://example.org/module"},
                "referenced_by": ["fr/attention", "en/attention"],
                "concepts": [],
            },
            {
                "id": "draft-module",
                "kind": "implementation",
                "labels": {"fr": "Brouillon", "en": "Draft"},
                "descriptions": {"fr": "Brouillon.", "en": "Draft."},
                "language": "en",
                "status": "draft",
                "location": {"type": "external", "url": "https://example.org/draft"},
                "referenced_by": [],
                "concepts": ["attention"],
            },
        ],
    }
    resource_path = tmp_path / "data" / "resources.yml"
    resource_path.write_text(yaml.safe_dump(resources, allow_unicode=True), encoding="utf-8")
    monkeypatch.setitem(MODULE["load_concept_graph"].__globals__, "ROOT", tmp_path)

    french = MODULE["load_concept_graph"](
        "fr", [{"id": "fr/attention", "title": "Attention", "href": "attention.html"}]
    )
    english = MODULE["load_concept_graph"](
        "en", [{"id": "en/attention", "title": "Attention", "href": "attention.html"}]
    )

    assert french["concepts"][0]["code_resources"] == [
        {
            "id": "transformer-block-module",
            "label": "Bloc Transformer de référence",
            "description": "Implémentation du bloc Transformer.",
            "href": (
                "https://github.com/JM-Brun/llm-lab/blob/main/"
                "src/llm_lab/foundations/transformer_block.py"
            ),
            "programming_language": "Python",
        }
    ]
    assert english["concepts"][0]["code_resources"][0]["label"] == "Reference Transformer block"
    assert french["concepts"][1]["code_resources"] == []


def test_concept_details_render_code_resources_as_a_separate_section() -> None:
    script = MODULE["render_map_script"]()
    assert "copy.conceptCodeResources" in script
    assert "var codeResources = concept.code_resources || [];" in script
    assert 'el("ul", "map-code-resources")' in script
    assert 'el("a", "map-code-resource-link", resource.label)' in script
    assert "link.href = resource.href;" in script
    assert "Modules de code associés" in script
    assert "Associated code modules" in script


def test_load_concept_graph_falls_back_when_domain_registry_is_missing(
    tmp_path: Path, monkeypatch
) -> None:
    _write_concept_registry(tmp_path)
    monkeypatch.setitem(MODULE["load_concept_graph"].__globals__, "ROOT", tmp_path)
    pages = [{"id": "fr/attention", "title": "Attention", "href": "attention.html"}]

    graph = MODULE["load_concept_graph"]("fr", pages)

    assert graph["concept_domains"] == [
        {"id": "architectures-mechanisms", "label": "architectures-mechanisms"}
    ]


def test_learning_map_script_groups_concepts_and_filters_relations() -> None:
    """The concepts view groups by domain, filters relations, and chains details."""
    script_path = MODULE_PATH.parents[2] / "site" / "includes" / "learning-map.html"
    source = script_path.read_text(encoding="utf-8")
    script = source.split("<script>", maxsplit=1)[1].split("</script>", maxsplit=1)[0]

    assert 'querySelector("[data-map-relation-type]")' in script
    assert 'querySelector("[data-map-reset]")' in script
    assert 'el("h3", "map-concept-domain-title"' in script
    assert "conceptMatchesFilters" in script
    assert "conceptNeighbors" in script
    assert 'setAttribute("aria-pressed", "true")' in script
    assert "map-concept-dimmed" in script
    assert 'copy.hiddenRelations.replace("{count}", String(hiddenCount))' in script
    assert 'showConceptDetails(other.id, "details")' in script
    assert "loadedSummary()" in script
    assert '"Tous les types"' in script
    assert '"All types"' in script


def test_render_territory_map_exposes_relation_filter_and_reset() -> None:
    render = RENDERERS["render_territory_map"]

    french = render("fr", [], {})
    english = render("en", [], {})

    assert "data-map-relation-type" in french
    assert "data-map-reset" in french
    assert "Type de relation" in french
    assert "Réinitialiser la vue" in french
    assert "Échap remonte d&#x27;un niveau à la fois" in french
    assert "data-map-relation-type" in english
    assert "data-map-reset" in english
    assert "Relation type" in english
    assert "Reset view" in english
    assert "Escape steps back one level at a time" in english


def test_learning_map_reset_and_escape_clear_filters_progressively() -> None:
    """Reset clears everything; Escape steps back one level at a time."""
    script_path = MODULE_PATH.parents[2] / "site" / "includes" / "learning-map.html"
    source = script_path.read_text(encoding="utf-8")
    script = source.split("<script>", maxsplit=1)[1].split("</script>", maxsplit=1)[0]

    escape_step = script.index('if (event.key !== "Escape" || !data) {')
    query_step = script.index("if (state.query) {", escape_step)
    selection_step = script.index('state.mode === "concepts" && state.conceptId', escape_step)
    filter_step = script.index('state.mode === "concepts" && state.relationType', escape_step)
    area_step = script.index('state.mode === "pages" && state.areaId', escape_step)
    assert query_step < selection_step < filter_step < area_step
    assert "renderPlaceholder();" in script
    assert 'state.relationType = "";' in script
    assert "state.conceptId = null;" in script


def test_concept_importance_is_localized_in_cards_and_details() -> None:
    script = MODULE["render_map_script"]()
    assert "copy.importanceLabels[concept.importance]" in script
    assert "map-concept-importance" in script
    assert "Essentielle" in script
    assert "Complémentaire" in script
    assert "Spécialisée" in script
    assert "Core" in script
    assert "Supporting" in script
    assert "Specialized" in script


def test_committed_include_matches_render_map_script() -> None:
    """Lock the committed include to the renderer output, byte for byte."""
    include_path = MODULE_PATH.parents[2] / "site" / "includes" / "learning-map.html"
    expected = MODULE["render_map_script"]()
    actual = include_path.read_text(encoding="utf-8")
    if actual == expected:
        return
    expected_lines = expected.splitlines()
    actual_lines = actual.splitlines()
    for index, (actual_line, expected_line) in enumerate(
        zip(actual_lines, expected_lines, strict=False)
    ):
        if actual_line != expected_line:
            pytest.fail(
                f"{include_path} is stale: differs from render_map_script() at line"
                f" {index + 1}:\n- {actual_line}\n+ {expected_line}\n"
                "Regenerate with: uv run --no-project --with-requirements"
                " docs/requirements-history-validation.txt --python 3.12"
                " python site/tools/build_learning_map.py"
            )
    pytest.fail(
        f"{include_path} is stale: render_map_script() produces {len(expected_lines)}"
        f" lines against {len(actual_lines)}. Regenerate with:"
        " uv run --no-project --with-requirements docs/requirements-history-validation.txt"
        " --python 3.12 python site/tools/build_learning_map.py"
    )


def test_selected_page_chip_exposes_aria_current() -> None:
    """The selected page keeps an aria-current chip across rerenders."""
    script = MODULE["render_map_script"]()
    assert 'chip.setAttribute("data-page-id", page.id);' in script
    assert 'chip.setAttribute("aria-current", "true");' in script
    assert "function markCurrentChip()" in script
    assert "state.pageId = pageId;" in script
    assert "state.pageId = null;" in script


def test_selected_page_round_trips_through_the_url_hash() -> None:
    """A selected page is shareable like a selected concept (LM-15)."""
    script = MODULE["render_map_script"]()
    assert 'key === "page"' in script
    assert 'params.push("page=" + encodeURIComponent(state.pageId))' in script
    assert "if (state.pageId && !pageById[state.pageId]) {" in script
    assert "showPageDetails(state.pageId);" in script
    assert 'else if (state.mode === "pages" && state.pageId) {' in script
    assert script.count("syncStateToHash(false);") == 2


def test_concept_buttons_expose_explicit_aria_pressed_state() -> None:
    """Unselected concept buttons declare aria-pressed false, not a missing state (LM-17)."""
    script = MODULE["render_map_script"]()
    assert 'setAttribute("aria-pressed", "false")' in script
    assert 'setAttribute("aria-pressed", "true")' in script


def test_details_panel_keeps_focus_when_selecting_related_chips() -> None:
    """Selecting a related page from the details panel restores focus there (LM-18)."""
    script = MODULE["render_map_script"]()
    assert "function showPageDetails(pageId, focusTarget) {" in script
    assert "showPageDetails(page.id, detailPanel.contains(event.currentTarget));" in script
    assert 'if (focusTarget === "details") {' in script


def test_map_status_counts_use_localized_singular_and_plural_units() -> None:
    """Status counts avoid pluralizing a single item in either language (LM-19)."""
    script = MODULE["render_map_script"]()
    assert "copy.pagesUnitPlural : copy.pagesUnit" in script
    assert "copy.notionsUnit : copy.notionsUnitSingular" in script


def test_relation_filter_groups_kinds_by_localized_family() -> None:
    """Relation kinds are grouped under localized family optgroups."""
    script = MODULE["render_map_script"]()
    assert "Object.keys(copy.relationFamilies)" in script
    assert 'el("optgroup", null)' in script
    assert "appendRelationOption(group, kind);" in script
    assert "appendRelationOption(relationFilter, kind);" in script
    for label in ("Représentation", "Fonctionnement", "Évaluation"):
        assert label in script
    for label in ("Representation", "Functioning", "Evaluation"):
        assert label in script


def test_render_territory_map_exposes_copy_link_and_single_live_region() -> None:
    """The map shell ships a copy-link button and keeps a single live region."""
    for language in ("fr", "en"):
        shell = RENDERERS["render_territory_map"](language, [], {})
        assert "data-map-copy" in shell
        assert "learning-map-actions" in shell
        assert shell.count('aria-live="polite"') == 1
        assert 'aria-atomic="true"' not in shell
    script = MODULE["render_map_script"]()
    assert 'querySelector("[data-map-copy]")' in script
    assert "navigator.clipboard.writeText(url)" in script


def test_render_inline_map_data_embeds_escaped_payload() -> None:
    """The inline payload block embeds JSON without breaking out of the script."""
    payload = {
        "language": "fr",
        "pages": [{"id": "fr/attention", "title": "Attention, suite et fin"}],
        "navigation": [{"id": "understand", "label": "Comprendre"}],
    }
    block = RENDERERS["render_inline_map_data"](payload)
    assert block.startswith("<!-- Generated by")
    assert '<script type="application/json" data-map-data>' in block
    raw = block.split("data-map-data>", 1)[1].split("</script>", 1)[0]
    assert "</" not in raw
    assert json.loads(raw) == payload


def test_learning_map_script_hydrates_inline_data_and_history_state() -> None:
    """Inline data hydrates without a request and navigation pushes history state."""
    script = MODULE["render_map_script"]()
    assert "document.querySelector('script[data-map-data]')" in script
    assert "function hydrate(payload)" in script
    assert "fetchMapData()" in script
    assert "window.history.pushState(" in script
    assert 'window.addEventListener("popstate"' in script
    assert "window.clearTimeout(searchTimer)" in script
    assert 'key === "rel"' in script
    assert 'params.push("rel=" + state.relationType)' in script


def test_search_placeholder_follows_the_active_view() -> None:
    """The search placeholder names only what the active view filters (LM-20)."""
    script = MODULE["render_map_script"]()
    assert "Filtrer les pages…" in script
    assert "Filtrer les notions…" in script
    assert "Filter pages…" in script
    assert "Filter concepts…" in script
    assert "function updateSearchPlaceholder()" in script
    assert "copy.searchPlaceholderConcepts : copy.searchPlaceholderPages" in script
    assert '"map-cross-view-hint"' in script
    assert 'copy.conceptMatchesHint.replace("{count}"' in script
    assert '"searchPlaceholder":' not in script


def test_search_results_highlight_matches_with_marks() -> None:
    """Matching text is wrapped in mark elements for faster scanning (LM-21)."""
    script = MODULE["render_map_script"]()
    assert "function appendMarkedText(node, text, query)" in script
    assert 'el("mark", "map-mark"' in script
    assert "appendMarkedText(pageTitle, page.title, query);" in script
    assert "appendMarkedText(pageSummary, page.summary || page.purpose, query);" in script
    assert "appendMarkedText(label, concept.label, query);" in script
    assert "appendMarkedText(definition, concept.definition, query);" in script
    assert script.count("grid.appendChild(conceptItemFor(concept, neighbors, query));") == 2
    assert script.count("conceptItemFor(concept, neighbors)") == 0


def test_page_details_expose_previous_and_next_steps() -> None:
    """Details also suggest the previous step when the route provides one (LM-22)."""
    script = MODULE["render_map_script"]()
    assert "copy.suggestedPrevious" in script
    assert "var previous = (page.route || {}).previous;" in script
    assert 'var previousChips = el("div", "map-chips");' in script
    assert '"suggestedPrevious": "Étape précédente suggérée",' in script
    assert '"suggestedPrevious": "Suggested previous step",' in script


def _run_sync_state_to_hash(initial_hash: str, state: dict[str, Any]) -> dict[str, Any]:
    """Execute the generated ``syncStateToHash`` in Node against a fake ``window``."""
    import shutil
    import subprocess

    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is required to execute the browser-script URL sync.")

    script = MODULE["render_map_script"]()
    start = script.index("function syncStateToHash(commit) {")
    end = script.index("function load() {", start)
    harness = f"""
    var calls = [];
    var window = {{
      location: {{
        hash: {json.dumps(initial_hash)},
        pathname: "/en/learning-map.html",
        search: ""
      }},
      history: {{
        pushState: function (a, b, url) {{ calls.push(["push", url]); }},
        replaceState: function (a, b, url) {{ calls.push(["replace", url]); }}
      }}
    }};
    var state = {json.dumps(state)};
    {script[start:end]}
    syncStateToHash(false);
    console.log(JSON.stringify(calls));
    """
    result = subprocess.run([node, "-"], input=harness, text=True, capture_output=True, check=False)
    assert result.returncode == 0, result.stderr
    calls: list[list[str]] = json.loads(result.stdout)
    return {"calls": calls}


_EMPTY_MAP_STATE: dict[str, Any] = {
    "mode": "pages",
    "query": "",
    "areaId": None,
    "pageId": None,
    "relationType": "",
    "conceptId": None,
}


@pytest.mark.parametrize("anchor", ["#guided-stage-training", "#explore-the-resources"])
def test_map_url_sync_preserves_in_page_anchors(anchor: str) -> None:
    """Stage badges deep-link to ``learning-map.html#guided-stage-…``.

    With no map state to record, the URL sync must leave that fragment alone:
    removing it before the browser scrolls drops the reader at the top of the page.
    """
    assert _run_sync_state_to_hash(anchor, _EMPTY_MAP_STATE)["calls"] == []


def test_map_url_sync_still_clears_stale_map_state() -> None:
    """A fragment that holds map state is removed once that state is reset."""
    calls = _run_sync_state_to_hash("#area=understand", _EMPTY_MAP_STATE)["calls"]
    assert calls == [["replace", "/en/learning-map.html"]]


def test_map_url_sync_replaces_an_anchor_when_state_is_selected() -> None:
    """Selecting something on the map takes over the fragment, anchor or not."""
    state = {**_EMPTY_MAP_STATE, "areaId": "understand"}
    calls = _run_sync_state_to_hash("#guided-stage-training", state)["calls"]
    assert calls == [["replace", "#area=understand"]]


def test_foundations_destination_is_localized_and_appended_after_existing_destinations() -> None:
    copy = RENDERERS["COPY"]
    assert copy["fr"]["destinations"]["foundations"] == "Fondements"
    assert copy["en"]["destinations"]["foundations"] == "Foundations"
    script = RENDERERS["PROGRESSIVE_MAP_TEMPLATE"]
    destination_order = (
        "var DESTINATIONS = [\n"
        '    "orient", "understand", "review", "build",\n'
        '    "deepen", "practice", "reference", "foundations"\n'
        "  ];"
    )
    assert destination_order in script
    assert MODULE["COLUMN_ORDER"]["foundations"] == 7


def test_review_destination_is_localized_and_separate_from_practice() -> None:
    copy = RENDERERS["COPY"]
    assert copy["fr"]["destinations"]["review"] == "Réviser"
    assert copy["en"]["destinations"]["review"] == "Review"
    script = RENDERERS["PROGRESSIVE_MAP_TEMPLATE"]
    destination_order = (
        "var DESTINATIONS = [\n"
        '    "orient", "understand", "review", "build",\n'
        '    "deepen", "practice", "reference", "foundations"\n'
        "  ];"
    )
    assert destination_order in script


def test_published_revision_role_pages_are_review_resources_in_both_languages() -> None:
    page_index = runpy.run_path(
        str(MODULE_PATH.with_name("page_index.py")),
        run_name="review_destination_page_index_test",
    )
    repository_root = MODULE_PATH.parents[2]
    pages = page_index["load_published_pages"](repository_root / "site")
    revision_pages = [page for page in pages if page.metadata.get("revision_role")]
    assert revision_pages
    assert all(page.tags.get("destination") == "review" for page in revision_pages)
    by_language = {
        language: {page.tags["topic"] for page in revision_pages if page.language == language}
        for language in ("fr", "en")
    }
    assert by_language["fr"] == by_language["en"]
    hubs = {
        page.page_id: page for page in pages if page.page_id in {"fr/review-path", "en/review-path"}
    }
    assert set(hubs) == {"fr/review-path", "en/review-path"}
    assert all(page.tags["destination"] == "review" for page in hubs.values())


def test_review_use_comparison_is_a_focusable_bilingual_scroll_region() -> None:
    from types import SimpleNamespace

    localized = SimpleNamespace(
        fr="Le contexte fourni est assemblé avant l'appel.",
        en="The supplied context is assembled before the call.",
    )
    action = SimpleNamespace(
        fr="Calculer la distribution puis sélectionner un token.",
        en="Compute the distribution, then select a token.",
    )
    use = SimpleNamespace(context=localized, action=action, parameters="fixed", phase="output")
    stage = SimpleNamespace(
        id="generate",
        title="Générer",
        compact_title="Générer",
        prediction_use=use,
    )
    render = MODULE["render_prediction_use_comparison"]
    french = render([stage], "fr")
    english = render([stage], "en")

    assert '.table-responsive .review-use-comparison tabindex="0" role="region"' in french
    assert 'aria-label="Comparer les usages de la distribution"' in french
    assert "Faites défiler le tableau horizontalement" in french
    assert '.table-responsive .review-use-comparison tabindex="0" role="region"' in english
    assert 'aria-label="Compare uses of the distribution"' in english
    assert "scroll the table horizontally" in english

    styles = (MODULE_PATH.parents[1] / "styles.scss").read_text(encoding="utf-8")
    assert "main.content .review-use-comparison[tabindex=\"0\"] > table" in styles
    assert "min-width: 44rem;" in styles
