"""Validate the learner-facing projection of canonical concepts and compute objects."""

import re
from html import escape

import pytest
from build_learning_map import (
    ROOT,
    SITE,
    load_concept_graph,
    load_guided_route,
    load_pages,
    prepare_build,
    resolve_conceptual_visits,
)
from strict_yaml import load_yaml


@pytest.mark.parametrize(
    ("language", "preview", "revisit"),
    [("fr", "aperçu", "reprise"), ("en", "preview", "revisit")],
)
def test_conceptual_route_follows_core_visits_and_links_to_lessons_and_graph(
    language: str, preview: str, revisit: str
) -> None:
    path = SITE / "includes" / f"generated-conceptual-route-{language}.qmd"
    artifacts = prepare_build(language)
    projection = artifacts[path]

    overview = projection.split('<section class="conceptual-route-spine"', 1)[0]
    assert sum(line.startswith("- **") for line in overview.splitlines()) == 3
    assert (
        "](#guided-stage-inference) ·" in overview
        and "](#guided-stage-context-use) ·" in overview
        and "](#guided-stage-scoring) ·" in overview
    )

    spine = projection.split('<section class="conceptual-route-spine"', 1)[1].split(
        "</section>", 1
    )[0]
    stage_ids = re.findall(r'data-stage-id="([a-z-]+)"', spine)
    assert stage_ids == [
        "orientation",
        "text-input",
        "representations",
        "computation",
        "prediction",
        "inference",
        "context-use",
        "scoring",
        "training",
    ]
    assert spine.count("**Question.**") == 9
    result_label = "**Résultat.**" if language == "fr" else "**Result.**"
    assert spine.count(result_label) == 9
    concepts_label = (
        "**Éléments mobilisés et étudiés.**"
        if language == "fr"
        else "**Mobilized and studied elements.**"
    )
    assert spine.count(concepts_label) == 9
    assert spine.count("**Signature.**") == 9
    assert "learning-map.html#mode=concepts&concept=token" in spine
    assert "learning-map.html#mode=concepts&concept=token-embedding" in spine
    criterion_label = "**Critère de lecture.**" if language == "fr" else "**Reading criterion.**"
    assert spine.count(criterion_label) == 9
    assert '<details class="conceptual-route-concepts">' in spine
    if language == "fr":
        assert "Identifiant entier d'une entrée du vocabulaire" in spine
        assert "est prérequis pour" in spine
        assert "**Concepts :**" in spine
        assert "**Opérations :**" in spine
        assert "**Objets, états et paramètres :**" in spine
        assert "**Résultat d'apprentissage :**" in spine
    else:
        assert "Integer identifier for a vocabulary entry" in spine
        assert "is a prerequisite for" in spine
        assert "**Concepts:**" in spine
        assert "**Operations:**" in spine
        assert "**Data, states and parameters:**" in spine
        assert "**Learning outcome:**" in spine
    assert "revision-language-representation.html" in spine
    embedding_label = (
        "Plongement initial du token" if language == "fr" else "Initial token embedding"
    )
    embedding_entries = re.findall(
        rf"- \*\*\[{re.escape(embedding_label)}\].*?(?=\n- \*\*\[|\n</details>)",
        spine,
        re.S,
    )
    assert embedding_entries
    assert any("revision-embedding-space.html" in entry for entry in embedding_entries)
    assert all(
        "revision-positional-encoding.html" not in entry
        and "revision-contextualized-representations.html" not in entry
        for entry in embedding_entries
    )

    concept_details = re.findall(
        r'<details class="conceptual-route-concepts">(.*?)</details>',
        projection,
        re.S,
    )
    assert any("revision-entropy.html" in detail for detail in concept_details)

    input_note = projection.split('<aside class="conceptual-route-input"', 1)[1].split(
        "</aside>", 1
    )[0]
    input_label = (
        "Entrée applicative en amont" if language == "fr" else "Upstream application input"
    )
    assert input_label in input_note
    causal_note = (
        "ordre de lecture est pédagogique"
        if language == "fr"
        else "position after generation in the reading order is pedagogical"
    )
    assert causal_note in input_note

    branches = projection.split('<section class="conceptual-route-branches"', 1)[1].split(
        "</section>", 1
    )[0]
    transition_ids = re.findall(r'data-transition-id="([^"]+)"', branches)
    assert transition_ids == [
        "predictive-distribution-to-generation",
        "predictive-distribution-to-observed-scoring",
        "observed-target-to-training-objective",
    ]
    # The shared predictive-distribution node must visibly branch into generation
    # and observed scoring; the latter then connects to the training objective.
    assert branches.index("guided-stage-prediction") < branches.index(
        "predictive-distribution-to-generation"
    )
    scoring_branch = branches.split(
        'data-transition-id="predictive-distribution-to-observed-scoring"', 1
    )[1].split("</li>", 1)[0]
    assert "observed-target-to-training-objective" in scoring_branch
    assert " → " in branches and " ↔ " in branches
    assert ("pas un prérequis" if language == "fr" else "not a prerequisite") in branches
    purpose_markers = (
        ("réinjection", "cible observée", "ajuster les paramètres")
        if language == "fr"
        else ("feedback", "observed target", "update parameters")
    )
    assert all(marker in branches for marker in purpose_markers)
    branch_hrefs = (
        ("generation.html", "vraisemblance.html", "cross-entropy.html")
        if language == "fr"
        else ("generation.html", "likelihood.html", "cross-entropy.html")
    )
    assert all(f'href="{href}"' in branches for href in branch_hrefs)

    bridges = projection.split('<section class="conceptual-route-bridges"', 1)[1].split(
        "</section>", 1
    )[0]
    bridge_label = "contribue à" if language == "fr" else "contributes to"
    assert bridge_label in bridges
    assert "conditional-distribution" in bridges
    assert "sequence-likelihood" in bridges
    assert ("ne signifient pas tous" if language == "fr" else "do not all mean") in bridges

    uses = projection.split('<details class="conceptual-route-uses">', 1)[1].split("</details>", 1)[
        0
    ]
    details = projection.split('<details class="conceptual-route-lessons">', 1)[1].split(
        "</details>", 1
    )[0]
    rows = re.findall(
        r"^\| \[[^\n]+\]\(#guided-stage-([a-z-]+)\) \| .+? \| (.+?) \| \*\*(.+?)\*\*",
        uses,
        re.M,
    )
    fixed, updated = ("Fixés", "Mis à jour") if language == "fr" else ("Fixed", "Updated")
    entry, output, training = (
        ("Entrée", "Sortie", "Entraînement")
        if language == "fr"
        else ("Input", "Output", "Training")
    )
    assert rows == [
        ("inference", fixed, output),
        ("context-use", fixed, entry),
        ("scoring", fixed, output),
        ("training", updated, training),
    ]
    anchor = "compare-prediction-uses"
    plan = artifacts[SITE / "includes" / f"generated-lesson-contracts-{language}.qmd"]
    comparison = plan.split(f"{{#{anchor} .unlisted}}", 1)[1].split("\n## ", 1)[0].strip()
    map_table = uses.split("</summary>", 1)[1].split("</details>", 1)[0].strip()
    assert comparison == map_table.replace("](#guided-stage-", "](#")
    for stage_id, _, _ in rows:
        assert f"{{#{stage_id}}}" in plan

    overview_page = (SITE / language / "llm-overview.qmd").read_text(encoding="utf-8")
    choosing = overview_page.split("{#choosing-an-approach}", 1)[1].split("\n## ", 1)[0]
    assert f"](review-path.qmd#{anchor})" in choosing

    start = details.index(f" ({preview}) ·")
    end = details.index(f" ({revisit}) ·")
    assert start < details.index("](text-data.html)") < end
    assert end < details.index("](context-engineering.html)")
    assert details.count("](generation.html)") == 1
    assert details.count("](llm-overview.html)") == 1
    assert "learning-map.html#mode=concepts&concept=autoregressive-generation" in projection
    assert "learning-map.html#mode=concepts&concept=prefill" in projection
    assert "learning-map.html#mode=concepts&concept=kv-cache" not in projection
    map_shell = artifacts[SITE / "includes" / f"generated-map-territories-{language}.qmd"]
    for fragment in re.findall(
        r"learning-map\.html#(mode=concepts&concept=[a-z0-9-]+)", projection
    ):
        assert f'id="{escape(fragment, quote=True)}"' in map_shell
    rows = re.findall(
        r"^- (.+) · \[([^\n]+)\]\(([^/\n]+)\.html\) · \[[^\n]+\]\(([^/\n]+\.html)\)$",
        details,
        re.MULTILINE,
    )
    assert len(rows) == 21
    assert len({page_slug for _, _, page_slug, _ in rows}) == 21
    lesson_order = [page_slug for _, _, page_slug, _ in rows]
    assert lesson_order.index("language-representation") < lesson_order.index("text-data")
    assert next(sheet for _, _, lesson, sheet in rows if lesson == "entropy") == (
        "revision-entropy.html"
    )
    for chain, outcome, page_slug, synthesis in rows:
        fragment = SITE / "includes" / f"generated-guided-context-{language}-{page_slug}.qmd"
        local = artifacts[fragment]
        assert "(learning-map.html#conceptual-route)" in local
        assert f"{chain} · {outcome}" in local
        assert f"]({synthesis})" in local
    panorama = SITE / "includes" / f"generated-guided-context-{language}-llm-overview.qmd"
    generation = SITE / "includes" / f"generated-guided-context-{language}-generation.qmd"
    assert f" ({preview}) ·" in artifacts[panorama]
    assert f" ({revisit}) ·" in artifacts[generation]
    source = (SITE / language / "learning-map.qmd").read_text(encoding="utf-8")
    assert f"{{{{< include ../includes/{path.name} >}}}}" in source


@pytest.mark.parametrize(
    ("reference", "message"),
    [
        ("node:missing-object", "unknown conceptual object"),
        ("concept:token", "does not list 'fr/llm-overview' as a resource"),
    ],
)
def test_conceptual_route_checks_the_reference_and_its_supporting_page(
    reference: str, message: str
) -> None:
    pages = load_pages()
    stages = load_guided_route("fr", pages)
    concepts = load_concept_graph("fr", pages)["concepts"]
    nodes = load_yaml(ROOT / "data" / "computational-graph.yml")["nodes"]
    stages[0].conceptual_focus["llm-overview"].objects = [reference]
    with pytest.raises(ValueError, match=message):
        resolve_conceptual_visits(stages, pages, concepts, nodes, "fr")


def test_conceptual_route_skeleton_has_responsive_and_accessible_visual_hierarchy() -> None:
    styles = (ROOT / "site" / "styles.scss").read_text(encoding="utf-8")

    assert ".conceptual-route-spine > ol" in styles
    assert "grid-template-columns: repeat(3, minmax(0, 1fr));" in styles
    assert "grid-template-columns: repeat(2, minmax(0, 1fr));" in styles
    assert "grid-template-columns: 1fr;" in styles
    assert "counter-reset: conceptual-stage" in styles
    assert "counter-increment: conceptual-stage" in styles
    assert ".conceptual-route-stage > summary:focus-visible" in styles
    assert re.search(
        r"\.conceptual-route-stage > summary\s*\{[^}]*\bdisplay:\s*block\s*;",
        styles,
        re.DOTALL,
    )
    assert ".conceptual-route-input" in styles
    assert ".conceptual-route-branches > ul" in styles
    assert ".conceptual-route-branches ul ul" in styles
    assert "@media (max-width: 900px)" in styles
    assert "@media (max-width: 600px)" in styles
    assert "grid-template-columns: repeat(auto-fit, minmax(min(100%, 19rem), 1fr));" in styles
    assert "overflow-wrap: normal;" in styles
    assert "word-break: normal;" in styles
    assert "@media print" in styles
    assert ".conceptual-route-spine details:not([open]) > :not(summary)" in styles
    assert "display: block !important;" in styles
