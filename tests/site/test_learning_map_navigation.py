"""Regression tests for Quarto sidebar-to-resource-map navigation projection."""

import html

import pytest
from build_learning_map import (
    SITE,
    build_suggested_route_contexts,
    final_core_page_id,
    load_guided_route,
    load_navigation,
    load_pages,
    load_sidebar_page_neighbors,
    prepare_build,
    prepare_suggested_route_fragments,
    render_suggested_route_markdown,
)


@pytest.mark.parametrize("language", ["fr", "en"])
def test_flat_sidebar_entries_are_projected_once(language: str) -> None:
    """The architecture comparison belongs to Deepen, not core Understand navigation."""
    pages = load_pages()
    navigation = load_navigation(language, pages)
    understand_title = "Comprendre les LLM" if language == "fr" else "Understand LLMs"
    deepen_title = "Approfondir" if language == "fr" else "Deepen your understanding"
    understand = next(area for area in navigation if area["title"] == understand_title)
    deepen = next(area for area in navigation if area["title"] == deepen_title)

    expected_pages = [
        f"{language}/embedding-space",
        f"{language}/positional-encoding",
        f"{language}/contextualized-representations",
    ]
    assert all(page_id in understand["pages"] for page_id in expected_pages)
    assert all(understand["pages"].count(page_id) == 1 for page_id in expected_pages)
    assert understand["sections"] == []

    def section_pages(section: dict) -> list[str]:
        return [
            *section.get("pages", []),
            *(page for child in section.get("sections", []) for page in section_pages(child)),
        ]

    deepen_pages = [*deepen["pages"]]
    for section in deepen["sections"]:
        deepen_pages.extend(section_pages(section))
    assert f"{language}/transformer-architectures" in deepen_pages


@pytest.mark.parametrize("language", ["fr", "en"])
def test_sidebar_neighbors_match_quarto_order_independently_of_route_metadata(
    language: str,
) -> None:
    """A native sidebar transition must not be mistaken for a suggested route."""
    pages = load_pages()
    page_by_id = {page["id"]: page for page in pages}
    neighbors = load_sidebar_page_neighbors(language)

    text_data = f"{language}/text-data"
    gradients = f"{language}/gradients"
    assert neighbors[text_data]["next"] == f"{language}/embedding-space"
    assert page_by_id[text_data]["route"]["next"] == f"{language}/embedding-space"
    assert gradients in neighbors
    assert page_by_id[gradients]["route"]["next"] == f"{language}/training-loop"


def test_suggested_route_omits_only_directions_already_in_sidebar() -> None:
    """Matching destinations disappear; pedagogical-only destinations remain."""
    page = {
        "id": "fr/example",
        "route": {"previous": "fr/shared-previous", "next": "fr/sidebar-next"},
    }
    page_by_id = {
        "fr/shared-previous": {"title": "Shared previous", "href": "shared-previous.html"},
        "fr/sidebar-next": {"title": "Sidebar next", "href": "sidebar-next.html"},
    }

    rendered = render_suggested_route_markdown(
        page,
        page_by_id,
        "fr",
        sidebar_neighbors={"next": "fr/sidebar-next"},
    )

    assert "Shared previous" in rendered
    assert "Sidebar next" not in rendered
    assert "Étape précédente" in rendered
    assert "Étape suivante" not in rendered


def test_suggested_route_is_empty_when_both_directions_duplicate_sidebar() -> None:
    """Do not render an empty route-card wrapper after removing duplicate links."""
    page = {
        "id": "fr/example",
        "route": {"previous": "fr/previous", "next": "fr/next"},
    }
    page_by_id = {
        "fr/previous": {"title": "Previous", "href": "previous.html"},
        "fr/next": {"title": "Next", "href": "next.html"},
    }

    rendered = render_suggested_route_markdown(
        page,
        page_by_id,
        "fr",
        sidebar_neighbors={"previous": "fr/previous", "next": "fr/next"},
    )

    assert rendered == ""


@pytest.mark.parametrize("language", ["fr", "en"])
def test_guided_route_cards_remain_visible_when_quarto_has_same_destination(
    language: str,
) -> None:
    """Understand's pedagogical cards coexist with identical native Quarto links."""
    page = {
        "id": f"{language}/example",
        "route": {
            "previous": f"{language}/previous",
            "next": f"{language}/next",
        },
    }
    page_by_id = {
        f"{language}/previous": {"title": "Previous lesson", "href": "previous.html"},
        f"{language}/next": {"title": "Next lesson", "href": "next.html"},
    }
    rendered = render_suggested_route_markdown(
        page,
        page_by_id,
        language,
        sidebar_neighbors={"previous": f"{language}/previous", "next": f"{language}/next"},
        preserve_pedagogical_cards=True,
    )

    assert "Previous lesson" in rendered
    assert "Next lesson" in rendered
    previous_label = "← Étape précédente" if language == "fr" else "← Previous step"
    next_label = "Étape suivante →" if language == "fr" else "Next step →"
    assert previous_label in rendered
    assert next_label in rendered


@pytest.mark.parametrize("language", ["fr", "en"])
def test_every_core_guided_route_page_keeps_contextual_navigation_cards(language: str) -> None:
    """Every core page exposes the neighbors derived from each canonical stage."""
    pages = load_pages()
    stages = load_guided_route(language, pages)
    fragments = prepare_suggested_route_fragments(language, pages, stages)
    contexts_by_page = build_suggested_route_contexts(stages)
    core_page_ids = {page.id for stage in stages for page in stage.pages}
    final_page_id = final_core_page_id(stages)

    assert core_page_ids
    for page_id in sorted(core_page_ids):
        fragment_path = (
            SITE / "includes" / (f"generated-suggested-route-{page_id.replace('/', '-')}.qmd")
        )
        rendered = fragments[fragment_path]
        contexts = contexts_by_page[page_id]
        for context in contexts:
            if context["previous"] is not None:
                stage_title = context["previous_stage_title"]
                label = (
                    f"← Étape précédente · {stage_title}"
                    if language == "fr"
                    else f"← Previous · {stage_title}"
                )
                target = context["previous"]
                assert html.escape(label) in rendered, page_id
                assert target.href.removesuffix(".html") + ".qmd" in rendered, page_id
            if context["next"] is not None:
                stage_title = context["next_stage_title"]
                label = (
                    f"Continuer {stage_title} →"
                    if language == "fr"
                    else f"Continue {stage_title} →"
                )
                target = context["next"]
                assert html.escape(label) in rendered, page_id
                assert html.escape(target.title) in rendered, page_id
                assert target.href.removesuffix(".html") + ".qmd" in rendered, page_id
        if page_id == final_page_id:
            continuation_label = (
                "Parcours terminé · voie complémentaire : construire un GPT →"
                if language == "fr"
                else "Path complete · optional companion path: build a GPT →"
            )
            assert continuation_label in rendered, page_id


@pytest.mark.parametrize("language", ["fr", "en"])
def test_predictive_distribution_has_three_sibling_uses(language: str) -> None:
    """Generation, scoring, and training branch from prediction without nesting convergence."""
    artifacts = prepare_build(language)
    route_path = SITE / "includes" / f"generated-conceptual-route-{language}.qmd"
    rendered = artifacts[route_path]
    branch = rendered.split(
        '<section class="conceptual-route-branches"', maxsplit=1
    )[1].split("</section>", maxsplit=1)[0]

    expected_edges = [
        "predictive-distribution-to-generation",
        "predictive-distribution-to-observed-scoring",
        "predictive-distribution-to-training",
        "observed-target-to-training-objective",
    ]
    positions = [branch.index(f'data-transition-id="{edge}"') for edge in expected_edges]
    assert positions == sorted(positions)
    assert branch.count("<ul>") == 1
    assert 'href="#guided-stage-inference"' in branch
    assert 'href="#guided-stage-scoring"' in branch
    assert 'href="#guided-stage-training"' in branch
